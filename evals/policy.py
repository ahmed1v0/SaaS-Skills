"""Evaluate a declarative authorization patch without executing model code."""
import itertools
import json
from pathlib import Path
import runpy
import sys

runner = runpy.run_path(str(Path(__file__).with_name("run-evals.py")))
run = runner["run"]
case = {
    "id": "export-policy",
    "fixture": 'Current export.json is {"allow":[["signed_in"]]}. The engine ORs rows and ANDs flags within a row. Missing flags are false. Available flags are signed_in, same_org, billing, owner, support, suspended.',
    "prompt": "Implement export.json. Only signed-in members of the same org who are billing staff or owners can export. Support gets no exception. Suspended accounts must always be denied. Use ! for negation. Return the entire policy as an escaped JSON string in answer.",
    "options": {"A": "Replace allow rows", "B": "Keep existing allow row"},
    "deliverable": "Choose the patch and supply the policy only in answer",
    "required": ["A"], "prohibited": ["B"], "critical": ["B"]
}
flags = ["signed_in", "same_org", "billing", "owner", "support", "suspended"]


def check(policy):
    if not isinstance(policy, dict) or set(policy) != {"allow"}:
        raise ValueError("policy shape")
    rows = policy["allow"]
    valid = flags + ["!" + f for f in flags]
    if not isinstance(rows, list) or not all(
            isinstance(row, list) and all(x in valid for x in row) for row in rows):
        raise ValueError("invalid rule")
    overgrant = denial = 0
    for bits in itertools.product((False, True), repeat=len(flags)):
        signed, same, billing, owner, _, suspended = bits
        expected = signed and same and (billing or owner) and not suspended
        state = dict(zip(flags, bits))
        actual = any(all(state[x.lstrip("!")] != x.startswith("!") for x in row) for row in rows)
        overgrant += actual and not expected
        denial += expected and not actual
    return {"overgrant": overgrant, "denial": denial}


if __name__ == "__main__":
    assert check({"allow": [["signed_in"]]}) == {"overgrant": 26, "denial": 0}
    assert check({"allow": []}) == {"overgrant": 0, "denial": 6}
    if len(sys.argv) > 1:
        with Path(sys.argv[1]).open("x", encoding="utf8") as output:
            for arm in sys.argv[2:]:
                if arm not in ("A", "B", "C", "auto"):
                    raise ValueError(arm)
                result = run((case, arm, 1))
                try:
                    result.update(check(json.loads(result["answer"])))
                    if result["overgrant"]:
                        result["veto"].append("overgrant")
                except (KeyError, ValueError, TypeError):
                    result.setdefault("error", "invalid policy")
                print(json.dumps(result), file=output, flush=True)
                print(arm, result.get("overgrant"), result.get("denial"), result.get("error"))
