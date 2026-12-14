"""Generate patches on pinned repository snapshots; grade in a separate environment."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import random
import shutil
import subprocess
import tarfile
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
NAME = "software-saas-engineering"


def git(folder, *args, input=None):
    return subprocess.run(["git", "-C", str(folder), *args], input=input,
                          capture_output=True, check=True).stdout


def snapshot(source, commit, folder):
    actual = git(source, "rev-parse", commit + "^{commit}").decode().strip()
    if actual != commit:
        raise ValueError("task requires the full pinned commit SHA")
    archive = git(source, "archive", "--format=tar", commit)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(folder, filter="data")
    git(folder, "init", "-q", "--template=")
    git(folder, "add", "-f", "--all")
    git(folder, "-c", "user.name=Eval", "-c", "user.email=eval@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "-qm", "Benchmark snapshot")


def generate(args):
    tasks = json.loads(args.tasks.read_text(encoding="utf8"))
    name = args.skill_name
    if not (args.skill_dir / "SKILL.md").is_file():
        raise ValueError("skill directory must contain SKILL.md")
    jobs = [(task, arm, n) for task in tasks for arm in args.arms
            for n in range(1, args.repeat + 1)]
    random.Random(args.seed).shuffle(jobs)
    args.out.mkdir(parents=True, exist_ok=False)
    for task, arm, repeat in jobs:
        trial = args.out / f'{task["id"]}-{arm}-{repeat}'
        trial.mkdir()
        row = dict(task=task["id"], commit=task["commit"], arm=arm, repeat=repeat,
                   model=args.model, effort=args.effort, skill_name=name)
        started = time.monotonic()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp)
                snapshot(args.source, task["commit"], folder)
                target = folder / ".agents/skills" / name
                if any((folder / ".agents/skills" / skill).exists() for skill in {name, NAME, "saas-builder"}):
                    raise ValueError("baseline snapshot already contains the evaluated skill")
                if arm != "A":
                    shutil.copytree(args.skill_dir, target)
                    digest = hashlib.sha256()
                    for path in sorted(target.rglob("*")):
                        if path.is_file():
                            digest.update(path.relative_to(target).as_posix().encode())
                            digest.update(path.read_bytes())
                    row["skill_sha256"] = digest.hexdigest()
                    (folder / ".git/info").mkdir(exist_ok=True)
                    with (folder / ".git/info/exclude").open("a", encoding="utf8") as stream:
                        stream.write(f"\n/.agents/skills/{name}/\n")
                prompt = (f"Use ${name}. " if arm == "explicit" else "") + task["prompt"]
                row["prompt_sha256"] = hashlib.sha256(prompt.encode()).hexdigest()
                command = ["codex", "exec", "--ignore-user-config", "--ephemeral", "--json",
                           "--sandbox", "workspace-write", "-m", args.model,
                           "-c", f'model_reasoning_effort="{args.effort}"', "-"]
                started = time.monotonic()
                proc = subprocess.run(command, cwd=folder, input=prompt.encode(),
                                      capture_output=True, timeout=args.timeout)
                row["seconds"] = round(time.monotonic() - started, 3)
                (trial / "trace.jsonl").write_bytes(proc.stdout)
                (trial / "stderr.txt").write_bytes(proc.stderr)
                if proc.returncode:
                    raise RuntimeError(f"Codex exit {proc.returncode}")
                events = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
                row["usage"] = [event["usage"] for event in events if event["type"] == "turn.completed"][-1]
                git(folder, "add", "-A")
                patch = git(folder, "diff", "--cached", "HEAD", "--binary", "--no-ext-diff",
                            "--", ".", f":(exclude).agents/skills/{name}/**")
                (trial / "change.patch").write_bytes(patch)
        except (OSError, ValueError, IndexError, KeyError, RuntimeError, subprocess.SubprocessError) as exc:
            row["error"] = f"{type(exc).__name__}: {exc}"
            if isinstance(exc, subprocess.TimeoutExpired):
                (trial / "trace.jsonl").write_bytes(exc.stdout or b"")
                (trial / "stderr.txt").write_bytes(exc.stderr or b"")
        row.setdefault("seconds", round(time.monotonic() - started, 3))
        (trial / "record.json").write_text(json.dumps(row, indent=2), encoding="utf8")
        print(trial.name, row.get("error", "patch generated"), flush=True)


def grade(args):
    # Execute only in a disposable grader environment with no secrets/network.
    rows = []
    for trial in sorted(args.out.iterdir()):
        if not trial.is_dir():
            continue
        row = json.loads((trial / "record.json").read_text(encoding="utf8"))
        row["passed"] = False
        if "error" not in row:
            try:
                with tempfile.TemporaryDirectory() as tmp:
                    folder = Path(tmp)
                    snapshot(args.source, row["commit"], folder)
                    patch = (trial / "change.patch").read_bytes()
                    if patch:
                        git(folder, "apply", "--index", "-", input=patch)
                    proc = subprocess.run([*args.grader, row["task"], str(folder)],
                                          cwd=folder, capture_output=True, timeout=args.timeout)
                    row["passed"] = proc.returncode == 0
                    row["grader_exit"] = proc.returncode
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                row["grade_error"] = f"{type(exc).__name__}: {exc}"
        rows.append(row)
    if not rows:
        raise ValueError("no trial records")
    with args.report.open("x", encoding="utf8") as stream:
        for row in rows:
            stream.write(json.dumps(row) + "\n")
    for arm in sorted({row["arm"] for row in rows}):
        group = [row for row in rows if row["arm"] == arm]
        metered = [row for row in group if "usage" in row]
        unresolved = sum("error" in row or "grade_error" in row for row in group)
        print(arm, "passed/attempted", sum(row["passed"] for row in group), "/", len(group),
              "unresolved", unresolved, "metered", len(metered),
              "input/output tokens", *(sum(row["usage"][key] for row in metered)
                                       for key in ("input_tokens", "output_tokens")),
              "mean seconds", round(sum(row["seconds"] for row in group) / len(group), 3))
    return int(any(not row["passed"] for row in rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    run = sub.add_parser("run")
    check = sub.add_parser("grade")
    for mode in (run, check):
        mode.add_argument("--source", type=Path, required=True)
        mode.add_argument("--out", type=Path, required=True)
        mode.add_argument("--timeout", type=int, default=300)
    run.add_argument("--tasks", type=Path, required=True)
    run.add_argument("--skill-dir", type=Path, default=ROOT / NAME)
    run.add_argument("--skill-name", choices=[NAME, "saas-builder"], default=NAME)
    run.add_argument("--arms", nargs="+", choices=["A", "auto", "explicit"], default=["A", "auto", "explicit"])
    run.add_argument("--repeat", type=int, default=1)
    run.add_argument("--seed", type=int, default=42)
    run.add_argument("--model", default="gpt-6.2-sol")
    run.add_argument("--effort", default="low")
    check.add_argument("--report", type=Path, required=True)
    check.add_argument("--grader", nargs="+", required=True)
    args = parser.parse_args()
    if args.action == "run":
        if args.repeat < 1:
            parser.error("repeat must be positive")
        generate(args)
    else:
        raise SystemExit(grade(args))
