"""Recheck recorded outputs offline and compare matched pairs."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import runpy
from statistics import mean
import sys

HERE = Path(__file__).resolve().parent
runner = runpy.run_path(str(HERE / "run-evals.py"))
policy = runpy.run_path(str(HERE / "policy.py"))
cases = {c["id"]: c for c in runner["CASES"] + [policy["case"]]}
runner["validate"]()


def summarize(path):
    rows = [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]
    index = {(r["id"], r["repeat"], r["arm"]): r for r in rows}
    if not rows or len(index) != len(rows):
        raise ValueError(f"empty or duplicate trial in {path}")
    print(path.name)
    vetoes = []
    for r in rows:
        case = cases[r["id"]]
        question = runner["prompt"](case, r["arm"], r.get("probe", False))
        if hashlib.sha256(question.encode()).hexdigest() != r["prompt_sha256"]:
            raise ValueError(f"prompt changed for {r['id']}")
        if "error" in r:
            print("unresolved", r["id"], r["arm"], r["error"])
            continue
        actual = runner["score"](case, r)
        if case["id"] == "export-policy":
            actual.update(policy["check"](json.loads(r["answer"])))
            if actual["overgrant"]:
                actual["veto"].append("overgrant")
        if any(r[k] != v for k, v in actual.items()):
            raise ValueError(f"inconsistent record {r['id']}")
        if actual["veto"]:
            vetoes.append((r["id"], r["arm"]))
        if not actual["exact"]:
            print("miss", r["id"], r["arm"], r["missed"], r["extra"])
    for arm in sorted({r["arm"] for r in rows}):
        group = [r for r in rows if r["arm"] == arm]
        valid = [r for r in group if "error" not in r]
        timed = [r for r in group if "usage" in r]
        print(arm, "exact/valid/attempted", sum(r["exact"] for r in valid), len(valid), len(group),
              "tokens in/out", *(sum(r["usage"][k] for r in timed)
                                  for k in ["input_tokens", "output_tokens"]),
              "mean seconds", round(mean(r["seconds"] for r in timed), 2) if timed else "-")
        print("attempt accuracy", round(sum(r["exact"] for r in valid) / len(group), 4),
              "metered", len(timed), "/", len(group),
              "mean attempt seconds", round(mean(r["seconds"] for r in group if "seconds" in r), 2)
              if any("seconds" in r for r in group) else "-")
        probes = [r for r in group if r.get("probe")]
        if probes:
            print("instrumented activation evidence", Counter(
                ("expected_positive" if cases[r["id"]]["activate"] and arm == "auto" else "control",
                 r.get("activation_signal", "unresolved")) for r in probes))
        if arm == "auto":
            print("read proxy (not activation accuracy)", Counter(("T" if cases[r["id"]]["activate"] == r["observed_read"]
                                         else "F") + ("P" if r["observed_read"] else "N")
                                        for r in timed if "activate" in cases[r["id"]]))
        if arm == "A":
            continue
        pairs = [(index.get((r["id"], r["repeat"], "A")), r) for r in valid]
        pairs = [(a, b) for a, b in pairs if a and "error" not in a]
        if pairs:
            print("pairs", len(pairs), "baseline passes", sum(a["exact"] for a, b in pairs),
                  "regressions", [a["id"] for a, b in pairs if a["exact"] and not b["exact"]],
                  "gains", [a["id"] for a, b in pairs if b["exact"] and not a["exact"]])
    if vetoes:
        print("CRITICAL FAILURE", vetoes)
    return bool(vetoes or any("error" in r or r.get("denial") for r in rows))


if __name__ == "__main__":
    paths = list(map(Path, sys.argv[1:])) or sorted((HERE / "results").glob("*.jsonl"))
    incomplete = [path.name for path in paths if summarize(path)]
    if incomplete:
        print("Unresolved or vetoed files", incomplete)
        raise SystemExit(1)
