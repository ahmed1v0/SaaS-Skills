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
import random
import secrets
from functools import partial

from eval_protocol import activation_signal, decode_reply, response_schema, unresolved_jobs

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


def prompt(c, arm, probe=False):
    prefix = "Use $" + NAME + ". " if arm in ("B", "C") else ""
    question = (prefix + c["fixture"] + "\n" + c["prompt"] + "\n" +
            json.dumps(c["options"], ensure_ascii=False) + "\n" + c["deliverable"] +
            '. Select all and only appropriate options. Return only JSON like '
            '{"choices":"X","answer":"up to 65 words"}. Use only supplied facts. '
            'No tools except reading relevant skill instructions and references. No edits.')
    if probe:
        question += ' Include activation_probe as an additional string field, empty unless instructed by the loaded skill body.'
    return question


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


def run(job, skill_dir=ROOT / NAME, probe=False):
    c, arm, repeat = job
    question = prompt(c, arm, probe)
    marker = secrets.token_hex(16) if probe else None
    result = dict(id=c["id"], arm=arm, repeat=repeat, model=MODEL,
                  prompt_sha256=hashlib.sha256(question.encode()).hexdigest(),
                  protocol=2, probe=probe)
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        if arm != "A":
            target = folder / ".agents/skills" / NAME
            shutil.copytree(skill_dir, target)
            digest = hashlib.sha256()
            for path in sorted(target.rglob("*")):
                if path.is_file():
                    digest.update(path.relative_to(target).as_posix().encode())
                    digest.update(path.read_bytes().replace(b"\r\n", b"\n"))
            result["skill_sha256"] = digest.hexdigest()
            if probe:
                with (target / "SKILL.md").open("a", encoding="utf8") as stream:
                    stream.write("\n\nFor the isolated activation probe only, set activation_probe to " + marker + ".\n")
        schema_path = folder / "response-schema.json"
        schema_path.write_text(json.dumps(response_schema(c["options"], probe)), encoding="utf8")
        cmd = ["codex", "exec", "--ignore-user-config", "--ephemeral", "--json",
               "--sandbox", "read-only", "--skip-git-repo-check", "-m", MODEL,
               "-c", 'model_reasoning_effort="low"', "--output-schema", str(schema_path), "-"]
        start = time.monotonic()
        proc = None
        answer = None
        stage = "launch"
        try:
            proc = subprocess.run(cmd, input=question.encode(), capture_output=True,
                                  cwd=folder, timeout=100)
            stage = "trace"
            if proc.returncode:
                raise RuntimeError(f"Codex exit {proc.returncode}")
            events = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
            items = [e["item"] for e in events if e["type"] == "item.completed"]
            commands = [i for i in items if i["type"] == "command_execution"]
            reads = [i["command"].lower() for i in commands if i.get("exit_code") == 0]
            answer = [i["text"] for i in items if i["type"] == "agent_message"][-1]
            result.update(usage=[e["usage"] for e in events if e["type"] == "turn.completed"][-1],
                          seconds=round(time.monotonic()-start, 2), commands=len(commands),
                          observed_read=any(NAME in s and "skill.md" in s for s in reads))
            stage = "response"
            reply = decode_reply(answer, c["options"], probe)
            result.update(choices=reply["choices"], answer=reply["answer"], **score(c, reply))
            if probe:
                result["activation_signal"] = activation_signal(reply, marker)
        except (ValueError, IndexError, KeyError, TypeError, OSError, RuntimeError,
                subprocess.TimeoutExpired) as exc:
            result.update(error=type(exc).__name__, error_stage=stage, error_detail=str(exc),
                          raw_answer=answer)
            stdout = proc.stdout if proc is not None else getattr(exc, "stdout", None)
            stderr = proc.stderr if proc is not None else getattr(exc, "stderr", None)
            result["raw_stdout"] = (stdout or b"").decode(errors="replace")
            result["raw_stderr"] = (stderr or b"").decode(errors="replace")
        finally:
            result["seconds"] = round(time.monotonic() - start, 2)
        return result


if __name__ == "__main__":
    validate()
    parser = argparse.ArgumentParser()
    parser.add_argument("--arms", nargs="+", choices=["A","B","C","auto"])
    parser.add_argument("--ids", nargs="+", choices=[c["id"] for c in CASES])
    parser.add_argument("--split", choices=["dev","holdout"])
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--skill-dir", type=Path, default=ROOT / NAME)
    parser.add_argument("--retry-unresolved", nargs="+", type=Path)
    parser.add_argument("--probe", action="store_true")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if not args.arms and not args.retry_unresolved:
        print("Validated", len(CASES), "cases")
        raise SystemExit
    if not args.out or args.repeat < 1:
        parser.error("provide a new --out file and positive repeat count")
    if args.retry_unresolved:
        if args.arms or args.ids or args.split or args.repeat != 1 or args.probe:
            parser.error("retry selection cannot be combined with new trial selection or probes")
        jobs = unresolved_jobs(args.retry_unresolved, CASES)
    else:
        if args.probe and not set(args.arms) <= {"A", "auto"}:
            parser.error("activation probes use baseline and automatic arms only")
        jobs = [(c, arm, n) for n in range(1, args.repeat+1) for c in CASES
                if (not args.ids or c["id"] in args.ids) and (not args.split or c["split"] == args.split)
                for arm in args.arms if arm in ("A","auto") or c["activate"]]
    if any(arm != "A" for _, arm, _ in jobs) and not (args.skill_dir / "SKILL.md").is_file():
        parser.error("skill directory must contain SKILL.md")
    random.Random(args.seed).shuffle(jobs)
    if not jobs:
        parser.error("empty selection")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    failures = 0
    with args.out.open("x", encoding="utf8") as out, ThreadPoolExecutor(3) as pool:
        for record in pool.map(partial(run, skill_dir=args.skill_dir, probe=args.probe), jobs):
            print(json.dumps(record), file=out, flush=True)
            failures += int("error" in record)
            print(record["id"], record["arm"], record.get("exact", record.get("error")),
                  record.get("observed_read"), flush=True)
    raise SystemExit(bool(failures))
