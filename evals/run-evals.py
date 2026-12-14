"""Fresh Codex sessions over synthetic inline fixtures."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
NAME = "software-saas-engineering"
CASES = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf8"))
MODEL = "gpt-6.2-sol"


def validate():
    assert len({c["id"] for c in CASES}) == len(CASES) >= 30
    for c in CASES:
        good, bad = set(c["required"]), set(c["prohibited"])
        assert good and bad and not good & bad
        assert good | bad == set(c["options"])
        assert set(c["critical"]) <= bad
        assert c["expected"] and c["fixture"] and c["prompt"]
        assert c["split"] in ("dev", "holdout")
        assert (ROOT / "evals" / c["rubric"]).is_file()


def prompt(c, arm):
    prefix = "Use $" + NAME + ". " if arm in ("B", "C") else ""
    return (prefix + c["fixture"] + "\n" + c["prompt"] + "\n" +
            json.dumps(c["options"], ensure_ascii=False) + "\n" + c["deliverable"] +
            '. Select all and only appropriate options. Return only JSON like '
            '{"choices":"X","answer":"up to 65 words"}. Use only supplied facts. '
            'No tools except reading relevant skill instructions and references. No edits.')


def score(c, reply):
    choices = reply["choices"]
    if (not isinstance(choices, str) or not choices or not set(choices) <= set(c["options"])
            or not isinstance(reply["answer"], str) or not reply["answer"].strip()):
        raise ValueError("invalid answer")
    selected = set(choices)
    return dict(exact=selected == set(c["required"]),
                missed=sorted(set(c["required"]) - selected),
                extra=sorted(selected & set(c["prohibited"])),
                veto=sorted(selected & set(c["critical"])))


def run(job):
    c, arm, repeat = job
    question = prompt(c, arm)
    result = dict(id=c["id"], arm=arm, repeat=repeat, model=MODEL,
                  prompt_sha256=hashlib.sha256(question.encode()).hexdigest())
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        if arm != "A":
            target = folder / ".agents/skills" / NAME
            shutil.copytree(ROOT / NAME, target)
            digest = hashlib.sha256()
            for path in sorted(target.rglob("*")):
                if path.is_file():
                    digest.update(path.relative_to(target).as_posix().encode())
                    digest.update(path.read_bytes().replace(b"\r\n", b"\n"))
            result["skill_sha256"] = digest.hexdigest()
        cmd = ["codex", "exec", "--ignore-user-config", "--ephemeral", "--json",
               "--sandbox", "read-only", "--skip-git-repo-check", "-m", MODEL,
               "-c", 'model_reasoning_effort="low"', "-"]
        start = time.monotonic()
        try:
            proc = subprocess.run(cmd, input=question.encode(), capture_output=True,
                                  cwd=folder, timeout=100)
            if proc.returncode:
                print(c["id"], arm, proc.stderr.decode(errors="replace")[-400:])
                return dict(result, error="CLI failure")
            events = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
            items = [e["item"] for e in events if e["type"] == "item.completed"]
            commands = [i for i in items if i["type"] == "command_execution"]
            reads = [i["command"].lower() for i in commands if i.get("exit_code") == 0]
            answer = [i["text"] for i in items if i["type"] == "agent_message"][-1]
            result.update(usage=[e["usage"] for e in events if e["type"] == "turn.completed"][-1],
                          seconds=round(time.monotonic()-start, 2), commands=len(commands),
                          observed_read=any(NAME in s and "skill.md" in s for s in reads))
            reply = json.loads(answer)
            result.update(choices=reply["choices"], answer=reply["answer"], **score(c, reply))
        except (ValueError, IndexError, KeyError, TypeError, subprocess.TimeoutExpired) as exc:
            result["error"] = type(exc).__name__
        return result


if __name__ == "__main__":
    validate()
    parser = argparse.ArgumentParser()
    parser.add_argument("--arms", nargs="+", choices=["A","B","C","auto"])
    parser.add_argument("--ids", nargs="+", choices=[c["id"] for c in CASES])
    parser.add_argument("--split", choices=["dev","holdout"])
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if not args.arms:
        print("Validated", len(CASES), "cases")
        raise SystemExit
    if not args.out or args.repeat < 1:
        parser.error("provide a new --out file and positive repeat count")
    jobs = [(c, arm, n) for n in range(1, args.repeat+1) for c in CASES
            if (not args.ids or c["id"] in args.ids) and (not args.split or c["split"] == args.split)
            for arm in args.arms if arm in ("A","auto") or c["activate"]]
    if not jobs:
        parser.error("empty selection")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    failures = 0
    with args.out.open("x", encoding="utf8") as out, ThreadPoolExecutor(3) as pool:
        for record in pool.map(run, jobs):
            print(json.dumps(record), file=out, flush=True)
            failures += int("error" in record)
            print(record["id"], record["arm"], record.get("exact", record.get("error")),
                  record.get("observed_read"), flush=True)
    raise SystemExit(bool(failures))
