"""Pure helpers for structured outputs and observable activation probes."""
from itertools import combinations
import json


def response_schema(options, probe=False):
    letters = sorted(options)
    choices = ["".join(group) for n in range(1, len(letters) + 1)
               for group in combinations(letters, n)]
    properties = {"choices": {"type": "string", "enum": choices},
                  "answer": {"type": "string"}}
    if probe:
        properties["activation_probe"] = {"type": "string"}
    return {"type": "object", "properties": properties,
            "required": list(properties), "additionalProperties": False}


def decode_reply(answer, options, probe=False):
    reply = json.loads(answer)
    if not isinstance(reply, dict):
        raise ValueError("response is not an object")
    schema = response_schema(options, probe)
    if set(reply) != set(schema["required"]):
        raise ValueError("unexpected response fields")
    if any(not isinstance(value, str) for value in reply.values()):
        raise ValueError("response fields must be strings")
    if reply["choices"] not in schema["properties"]["choices"]["enum"]:
        raise ValueError("choices must be unique, sorted option letters")
    if not reply["answer"].strip():
        raise ValueError("answer is empty")
    return reply


def activation_signal(reply, marker):
    """Positive evidence of access to the instrumented body, not native telemetry."""
    actual = reply.get("activation_probe", "")
    if actual == marker:
        return "observed"
    return "not_observed" if not actual else "unexpected_marker"


def unresolved_jobs(paths, cases):
    by_id = {case["id"]: case for case in cases}
    jobs = []
    seen = set()
    for path in paths:
        for line in path.read_text(encoding="utf8").splitlines():
            row = json.loads(line)
            if "error" not in row:
                continue
            key = (row["id"], row["arm"], row["repeat"])
            if key in seen:
                raise ValueError(f"duplicate unresolved trial: {key}")
            seen.add(key)
            jobs.append((by_id[key[0]], key[1], key[2]))
    return jobs
