"""Open-ended discovery trials and blinded human scoring. No gold in agent prompts."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import random
from statistics import median
import subprocess
import tempfile
import time
import uuid

HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads(Path(path).read_text(encoding='utf8'))


def write(path, data):
    with Path(path).open('x', encoding='utf8') as stream:
        json.dump(data, stream, indent=2)


def load_briefs(path):
    rows = read(path)
    if not rows or len({r['id'] for r in rows}) != len(rows):
        raise ValueError('empty or duplicate brief')
    if any(set(r) != {'id', 'prompt'} or not r['prompt'].strip() for r in rows):
        raise ValueError('brief must contain only id and prompt')
    return rows


def run(args):
    from run import install
    briefs = load_briefs(args.briefs)
    jobs = [(b, a, n) for b in briefs for a in args.arms for n in range(1, args.repeat + 1)]
    random.Random(args.seed).shuffle(jobs)
    rows = []
    for b, arm, repeat in jobs:
        row = dict(trial=uuid.uuid4().hex, case=b['id'], arm=arm, repeat=repeat,
                   model=args.model, effort=args.effort, prompt=b['prompt'],
                   prompt_sha256=hashlib.sha256(b['prompt'].encode()).hexdigest())
        start = time.monotonic()
        try:
            with tempfile.TemporaryDirectory() as temp:
                folder = Path(temp)
                row['skill_sha256'] = install(folder, arm)
                cmd = ['codex', 'exec', '--ignore-user-config', '--ephemeral', '--json',
                       '--sandbox', 'read-only', '--skip-git-repo-check', '-m', args.model,
                       '-c', f'model_reasoning_effort="{args.effort}"', '-']
                start = time.monotonic()
                proc = subprocess.run(cmd, cwd=folder, input=b['prompt'].encode(),
                                      capture_output=True, timeout=args.timeout)
                row['stdout'] = proc.stdout.decode(errors='replace')
                row['stderr'] = proc.stderr.decode(errors='replace')
                if proc.returncode:
                    raise RuntimeError(f'CLI exit {proc.returncode}')
                events = [json.loads(line) for line in row['stdout'].splitlines() if line.strip()]
                row['usage'] = [e['usage'] for e in events if e['type'] == 'turn.completed'][-1]
                row['answer'] = [e['item']['text'] for e in events if e['type'] == 'item.completed'
                                 and e['item']['type'] == 'agent_message'][-1]
                if not row['answer'].strip():
                    raise ValueError('empty answer')
        except (OSError, ValueError, KeyError, IndexError, TypeError, RuntimeError,
                subprocess.TimeoutExpired) as exc:
            row['error'] = f'{type(exc).__name__}: {exc}'
            if isinstance(exc, subprocess.TimeoutExpired):
                row['stdout'] = (exc.stdout or b'').decode(errors='replace')
                row['stderr'] = (exc.stderr or b'').decode(errors='replace')
        row['seconds'] = round(time.monotonic() - start, 3)
        rows.append(row)
        print(b['id'], arm, repeat, row.get('error', 'completed'), flush=True)
    write(args.out, rows)
    return int(any('error' in r for r in rows))


def blind(rows, seed):
    pack = [{k: r[k] for k in ('trial', 'case', 'prompt', 'answer')} for r in rows if 'error' not in r]
    random.Random(seed).shuffle(pack)
    return pack


def ratio(n, d):
    return round(n / d, 4) if d else None


def score(rows, gold, annotations):
    """Annotations map atomic proposals to distinct gold IDs; human semantic judgment."""
    trial_ids = [r['trial'] for r in rows]
    if len(set(trial_ids)) != len(trial_ids):
        raise ValueError('duplicate trials')
    if len({(r['case'], r['arm'], r['repeat']) for r in rows}) != len(rows):
        raise ValueError('duplicate case/arm/repeat')
    if len({(r['model'], r['effort']) for r in rows}) != 1:
        raise ValueError('mixed model or effort')
    expected = {r['trial'] for r in rows if 'error' not in r}
    if set(annotations) != expected:
        raise ValueError('annotation keys must match all and only valid trials')
    groups = defaultdict(list)
    for r in rows:
        g = gold[r['case']]
        a = annotations.get(r['trial'], {})
        result = dict(critical=0, invented=0, unjustified=0, redundant=0)
        for kind in ('requirements', 'questions'):
            concepts = set(g[kind])
            matches = a.get(kind + '_matched', [])
            proposed = a.get(kind + '_proposed', 0)
            if 'error' not in r and (kind + '_matched' not in a or kind + '_proposed' not in a):
                raise ValueError('missing required annotation')
            if len(matches) != len(set(matches)) or not set(matches) <= concepts:
                raise ValueError('duplicate or unknown gold concept')
            if type(proposed) is not int or proposed < len(matches):
                raise ValueError('invalid proposal count')
            result.update({kind + '_matched': len(matches), kind + '_proposed': proposed,
                           kind + '_expected': len(concepts)})
        if 'error' not in r:
            for field in ('critical', 'invented', 'unjustified', 'redundant'):
                value = a[field]
                if type(value) is not int or value < 0:
                    raise ValueError('invalid annotation count')
                result[field] = value
            if result['redundant'] > result['questions_proposed']:
                raise ValueError('redundant exceeds asked')
        groups[r['arm']].append((r, result))
    report = {}
    for arm, group in sorted(groups.items()):
        totals = {k: sum(s[k] for _, s in group) for k in group[0][1]}
        valid = [(r, s) for r, s in group if 'error' not in r]
        metered = [r for r, _ in group if 'usage' in r]
        for kind in ('requirements', 'questions'):
            totals[kind + '_precision'] = ratio(totals[kind + '_matched'], totals[kind + '_proposed'])
            totals[kind + '_attempted_recall'] = ratio(totals[kind + '_matched'], totals[kind + '_expected'])
            totals[kind + '_valid_recall'] = ratio(totals[kind + '_matched'], sum(s[kind + '_expected'] for _, s in valid))
        totals.update(trials=len(group), unresolved=len(group) - len(valid),
                      redundant_question_rate=ratio(totals['redundant'], totals['questions_proposed']),
                      metered_trials=len(metered), input_tokens=sum(r['usage']['input_tokens'] for r in metered),
                      output_tokens=sum(r['usage']['output_tokens'] for r in metered),
                      median_seconds=median(r['seconds'] for r, _ in group))
        report[arm] = totals
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    trial = sub.add_parser('run')
    trial.add_argument('--briefs', type=Path, default=HERE / 'open-briefs.json')
    trial.add_argument('--arms', nargs='+', choices=['A', 'B', 'C', 'D', 'E'], default=['A', 'C'])
    trial.add_argument('--model', required=True)
    trial.add_argument('--effort', default='low')
    trial.add_argument('--repeat', type=int, default=1)
    trial.add_argument('--timeout', type=int, default=120)
    trial.add_argument('--seed', type=int, default=42)
    trial.add_argument('--out', type=Path, required=True)
    export = sub.add_parser('blind')
    export.add_argument('--results', type=Path, required=True)
    export.add_argument('--out', type=Path, required=True)
    export.add_argument('--seed', type=int, default=42)
    grade = sub.add_parser('score')
    for field in ('results', 'gold', 'annotations'):
        grade.add_argument('--' + field, type=Path, required=True)
    args = parser.parse_args()
    if args.action == 'run':
        if args.repeat < 1 or args.timeout < 1 or len(set(args.arms)) != len(args.arms) or args.out.exists():
            parser.error('invalid repetition, timeout, arms or existing output')
        return run(args)
    if args.action == 'blind':
        write(args.out, blind(read(args.results), args.seed))
    else:
        print(json.dumps(score(read(args.results), read(args.gold), read(args.annotations)), indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
