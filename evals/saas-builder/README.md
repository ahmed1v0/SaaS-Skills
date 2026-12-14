# SaaS Builder evaluation — candidate protocol

The legacy engineering decision benchmark is preserved. This development set measures whether the agent can classify a supplied inventory of product decisions into IMPLEMENT, ASK, ASSUME, REUSE and DEFER. It does **not** measure spontaneous requirement discovery. The 12 published synthetic scenarios are development cases, not hidden holdouts or evidence of live improvement.

## Run

Python 3.10+ and an authenticated Codex CLI are required for live runs. Remove globally discoverable copies of both evaluated skills. Use a dedicated environment with identical model, effort and permissions. The runner uses fresh temporary workspaces, randomized order, identical prompts, and only the selected local skill for each arm. Both skill arms rely on automatic activation; verify activation independently before interpreting differences.

```bash
python evals/saas-builder/run.py --model YOUR_MODEL --repeat 3 --out .local/saas-builder-dev.jsonl
python evals/saas-builder/run.py --report .local/saas-builder-dev.jsonl
python -m unittest discover -s evals/saas-builder -p "test_*.py"
```

A = no skill; B = previous software-saas-engineering skill; C = saas-builder. D/E are derived candidate copies with the decision-routing/question or workflow-completeness sections removed for exploratory ablations. Explicit invocation and activation instrumentation must be evaluated separately; prompt equality alone cannot prove activation. Do not compare different model settings or task sets.

The classification schema contains item IDs and allowed labels but not expected answers. The agent never receives the gold labels. The public fixture is outside the agent workspace; public cases must not be represented as hidden tests. The runner rejects missing, duplicate, extra and invalid labels; malformed trials count as unresolved, not correct. Inspect raw responses before publication.

Report attempted-item accuracy, exact-case accuracy, valid-only accuracy, ASK/IMPLEMENT precision and recall, decision confusions, failed trials, token totals, median and p95 wall time. Repeated trials of the same scenario are not independent tasks. Use paired comparisons on identical case/repeat keys, and evaluate unseen tasks after freezing the skill.

## Open-ended discovery and hidden implementation

The supplied inventory makes classification easier than real discovery. For the decisive benchmark use independent, privately maintained scenarios and authorized repository snapshots with an incomplete request. Do not give the candidate inventory or expected outcomes to the agent. Use [the grading protocol](open-ended-rubric.md). Run identical prompts against baseline and skill arms, retain raw outputs, and have a blinded evaluator score the proposed requirements and questions against a preregistered gold rubric. Use isolated hidden acceptance tests for the implementation stage, and the repository patch runner with `--skill-name saas-builder --skill-dir saas-builder`. See [universal evaluation protocol](UNIVERSAL-EVALS.md) for open-ended discovery, private workflow grading and human rework measurement.

No live model benchmark or automatic activation result is claimed by this commit.
