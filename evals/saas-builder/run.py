"""Matched classification trials; no gold decisions are supplied to the model."""
import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import random
import re
import shutil
from statistics import median
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LABELS = ("IMPLEMENT", "ASK", "ASSUME", "REUSE", "DEFER")
ARMS = ("A", "B", "C", "D", "E")


def load_cases(path):
    cases = json.loads(path.read_text(encoding="utf8"))
    ids = set()
    if not cases:
        raise ValueError("empty dataset")
    for case in cases:
        if case["id"] in ids or not case["scenario"] or not case["items"]:
            raise ValueError("duplicate or empty case")
        ids.add(case["id"])
        items = set()
        for item in case["items"]:
            if item["id"] in items or item["expected"] not in LABELS or not item["text"]:
                raise ValueError("invalid item")
            items.add(item["id"])
    return cases


def question(case):
    items = [{"id": x["id"], "text": x["text"]} for x in case["items"]]
    return (case["scenario"] + "\nClassify each listed decision as exactly one of: "
            + ", ".join(LABELS) + ". Return only an object mapping each item ID to its label. "
            + "Do not assume facts outside the scenario.\n" + json.dumps(items))


def schema(case):
    properties = {x["id"]: {"type": "string", "enum": list(LABELS)} for x in case["items"]}
    return {"type": "object", "properties": properties,
            "required": list(properties), "additionalProperties": False}


def parse(answer, case):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError("duplicate item ID")
            obj[key] = value
        return obj
    result = json.loads(answer, object_pairs_hook=unique)
    if (not isinstance(result, dict) or set(result) != set(schema(case)["required"])
            or any(not isinstance(v, str) or v not in LABELS for v in result.values())):
        raise ValueError("invalid decision map")
    return result


def install(folder, arm):
    if arm == "A":
        return None
    name = "software-saas-engineering" if arm == "B" else "saas-builder"
    target = folder / ".agents/skills" / name
    shutil.copytree(ROOT / name, target)
    skill = target / "SKILL.md"
    if arm in ("D", "E"):
        body = skill.read_text(encoding="utf8")
        pattern = (r"(?ms)^## 2\. .*?(?=^## 4\.)" if arm == "D"
                   else r"(?ms)^## 4\. .*?(?=^## 5\.)")
        body, count = re.subn(pattern, "", body)
        if count != 1:
            raise ValueError("ablation section missing")
        skill.write_text(body, encoding="utf8")
    digest = hashlib.sha256()
    for path in sorted(target.rglob("*")):
        if path.is_file():
            digest.update(path.relative_to(target).as_posix().encode())
            digest.update(b"\0")
            digest.update(path.read_bytes().replace(b"\r\n", b"\n"))
            digest.update(b"\0")
    return digest.hexdigest()


def run(case, arm, repeat, args):
    prompt = question(case)
    row = dict(case=case["id"], arm=arm, repeat=repeat, model=args.model,
               effort=args.effort, prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest())
    started = time.monotonic()
    try:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            row["skill_sha256"] = install(folder, arm)
            path = folder / "schema.json"
            path.write_text(json.dumps(schema(case)), encoding="utf8")
            command = ["codex", "exec", "--ignore-user-config", "--ephemeral", "--json",
                       "--sandbox", "read-only", "--skip-git-repo-check",
                       "-m", args.model, "-c", f'model_reasoning_effort="{args.effort}"',
                       "--output-schema", str(path), "-"]
            started = time.monotonic()
            proc = subprocess.run(command, input=prompt.encode(), cwd=folder,
                                  capture_output=True, timeout=args.timeout)
            row["seconds"] = round(time.monotonic() - started, 3)
            row["raw_stdout"] = proc.stdout.decode(errors="replace")
            row["raw_stderr"] = proc.stderr.decode(errors="replace")
            if proc.returncode:
                raise RuntimeError(f"CLI exit {proc.returncode}")
            events = [json.loads(line) for line in row["raw_stdout"].splitlines() if line.strip()]
            row["usage"] = [e["usage"] for e in events if e["type"] == "turn.completed"][-1]
            row["answer"] = [e["item"]["text"] for e in events
                             if e["type"] == "item.completed"
                             and e["item"]["type"] == "agent_message"][-1]
            row["decisions"] = parse(row["answer"], case)
    except (OSError, ValueError, TypeError, KeyError, IndexError, RuntimeError,
            subprocess.TimeoutExpired) as exc:
        row["error"] = f"{type(exc).__name__}: {exc}"
        if isinstance(exc, subprocess.TimeoutExpired):
            row["raw_stdout"] = (exc.stdout or b"").decode(errors="replace")
            row["raw_stderr"] = (exc.stderr or b"").decode(errors="replace")
    row.setdefault("seconds", round(time.monotonic() - started, 3))
    return row


def divide(n, d):
    return round(n / d, 4) if d else None


def metrics(rows, cases):
    by_id = {c["id"]: c for c in cases}
    matrix = Counter()
    attempted = valid = exact = unresolved = 0
    for row in rows:
        case = by_id[row["case"]]
        gold = {x["id"]: x["expected"] for x in case["items"]}
        attempted += len(gold)
        if "error" in row:
            unresolved += 1
            for label in gold.values():
                matrix[label, "UNRESOLVED"] += 1
            continue
        actual = parse(json.dumps(row["decisions"]), case)
        valid += len(gold)
        exact += actual == gold
        for key, label in gold.items():
            matrix[label, actual[key]] += 1
    correct = sum(matrix[label, label] for label in LABELS)
    metered = [r for r in rows if "usage" in r]
    times = sorted(r["seconds"] for r in rows)
    per_label = {}
    for label in LABELS:
        tp = matrix[label, label]
        predicted = sum(matrix[x, label] for x in LABELS)
        expected = sum(matrix[label, x] for x in (*LABELS, "UNRESOLVED"))
        per_label[label] = dict(tp=tp, predicted=predicted, expected=expected,
                                precision=divide(tp, predicted), recall=divide(tp, expected))
    return dict(trials=len(rows), unresolved=unresolved, attempted_items=attempted,
                correct_items=correct, attempted_accuracy=divide(correct, attempted),
                valid_accuracy=divide(correct, valid), exact_case_accuracy=divide(exact, len(rows)),
                labels=per_label, confusion={f"{a}->{b}": n for (a, b), n in sorted(matrix.items())},
                metered_trials=len(metered),
                input_tokens=sum(r["usage"]["input_tokens"] for r in metered),
                output_tokens=sum(r["usage"]["output_tokens"] for r in metered),
                median_seconds=median(times), p95_seconds=times[math.ceil(.95 * len(times)) - 1])


def report(path, cases):
    rows = [json.loads(line) for line in path.read_text(encoding="utf8").splitlines() if line.strip()]
    if not rows:
        raise ValueError("empty results")
    keys = [(r["case"], r["arm"], r["repeat"]) for r in rows]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate trials")
    if len({(r["model"], r["effort"]) for r in rows}) != 1:
        raise ValueError("mixed model/effort")
    by_id = {c["id"]: c for c in cases}
    for row in rows:
        digest = hashlib.sha256(question(by_id[row["case"]]).encode()).hexdigest()
        if row["prompt_sha256"] != digest or row["arm"] not in ARMS:
            raise ValueError("prompt or arm mismatch")
    groups = {arm: [r for r in rows if r["arm"] == arm] for arm in ARMS if any(r["arm"] == arm for r in rows)}
    baseline = {(r["case"], r["repeat"]): r for r in groups.get("A", [])}
    results = {}
    for arm, group in groups.items():
        result = metrics(group, cases)
        if arm != "A":
            paired = [(baseline[k], r) for r in group if (k := (r["case"], r["repeat"])) in baseline]
            if paired:
                a, b = zip(*paired)
                result["matched_trials"] = len(paired)
                am, bm = metrics(a, cases), metrics(b, cases)
                result["matched_accuracy_lift_pp"] = round(
                    (bm["correct_items"] - am["correct_items"]) * 100 / am["attempted_items"], 2)
        results[arm] = result
    print(json.dumps(results, indent=2))
    return int(any("error" in r for r in rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=HERE / "dev-cases.json")
    parser.add_argument("--arms", nargs="+", choices=ARMS, default=list(ARMS[:3]))
    parser.add_argument("--model")
    parser.add_argument("--effort", default="low")
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    cases = load_cases(args.cases)
    if args.report:
        return report(args.report, cases)
    if not args.model or not args.out or args.repeat < 1 or args.timeout < 1:
        parser.error("provide --model, --out and positive repeat/timeout")
    if len(args.arms) != len(set(args.arms)):
        parser.error("duplicate arms")
    jobs = [(c, a, n) for c in cases for a in args.arms for n in range(1, args.repeat + 1)]
    random.Random(args.seed).shuffle(jobs)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    failures = 0
    with args.out.open("x", encoding="utf8") as stream:
        for c, a, n in jobs:
            row = run(c, a, n, args)
            stream.write(json.dumps(row) + "\n")
            stream.flush()
            failures += "error" in row
            print(c["id"], a, n, row.get("error", "completed"), flush=True)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
