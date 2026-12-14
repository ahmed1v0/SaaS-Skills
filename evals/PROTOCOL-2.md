# Evaluation protocol 2 (candidate)

Historical outputs are immutable. Nine errors remain unresolved until new authenticated trials run; old raw responses cannot be recovered. The schema changes the evaluation protocol, so replay results must not be substituted for historical records. Compare arms within protocol 2.

## Offline validation

Run `python -m unittest discover -s evals -p "test*.py"`. New protocol checks cover schema neutrality, invalid answers, marker interpretation and exact replay selection. Four new tests passed in a local Python environment; the repository runner passed an isolated smoke test with a fake Codex executable for all three arms. These are harness tests, not agent benchmarks.

## Live trials

Use an authenticated Codex CLI in a dedicated environment with no globally installed copy of the evaluated skill, no extra repository instructions, and matching model, effort, permissions and budgets. Python 3.10+ for decision evaluations; Python 3.12+ for repository snapshots. Keep diagnostics under ignored `.local/`; review before sharing, since raw traces may contain sensitive content.

```text
python evals/run-evals.py --retry-unresolved evals/results/dev.jsonl evals/results/holdout.jsonl evals/results/repeat.jsonl --out .local/retry-v2.jsonl
python evals/run-evals.py --arms A auto --probe --repeat 3 --out .local/activation-v2.jsonl
python evals/run-evals.py --arms A C auto --repeat 3 --out .local/matched-v2.jsonl
python evals/report.py .local/matched-v2.jsonl
```

Retry selects exactly the failed trial identities. By default, B and C both refer to the current candidate skill; to reproduce a specific historical version, prepare its checkout and pass `--skill-dir` with the exact skill directory. Do not compare B and C unless their recorded skill hashes differ as intended. The original prompt hashes remain comparable; the schema and protocol are new. Report valid accuracy and attempted accuracy, metering coverage, token totals and wall-clock time, including failed attempts.

The activation probe adds a random marker to a disposable copy of the skill body, not the discovery description. A and auto see the same task prompt and schema, and only auto can access the marker through the instrumented body. The marker provides positive evidence that the body was accessed; missing markers are inconclusive, and unexpected markers or positive control leakage invalidate the run. This is an instrumented behavior probe, not native activation telemetry or proof of unmodified skill activation. Keep it separate from accuracy/cost benchmarks. The old shell-read proxy remains diagnostic only.

## Repository tasks and hidden grading

The starter manifest contains two real defects found in this public repository at commit `75392ebe68bf0b40f307dd35a037a92b6cc60f79`. These are engineering tasks, not synthetic answer choices. Add broader authorized repositories and tasks selected independently of skill tuning.

```text
python evals/repository-evals.py run --source . --tasks evals/repository-tasks.json --out .local/patches-v2 --repeat 3
```

The runner uses git archive to create a pinned snapshot without original history, then starts fresh workspace-write Codex sessions in randomized order. The evaluated skill is present only in skill arms; patches exclude its installation directory. It stores raw traces, model, effort, prompt hash, skill hash, token usage, time and patch per attempt. Never use a source snapshot that contains a globally discoverable copy of the evaluated skill. The starter repository contains a skill source directory outside the discovery directory; for stronger baseline isolation use unrelated source repositories.

Transfer the patch artifacts to a separate disposable grader machine or container with no credentials or network. Do not make the hidden tests, expected patches, grader or grader source accessible to the agent. The private grader must be maintained independently and return zero only when all required and regression checks pass. It receives task ID and absolute path to a freshly patched snapshot. Review patches before executing generated code, and enforce filesystem/process isolation outside this harness.

```text
python evals/repository-evals.py grade --source . --out .local/patches-v2 --report .local/graded-v2.jsonl --grader python /private/grade.py
```

Hidden tests are intentionally not in this repository; provide a private grader and run it in isolation. No authenticated repository trials or private grading results are claimed in this candidate. Report passed/attempted and unresolved counts for each arm, and input/output tokens and mean agent time. Use repeated paired trials, compare the old and candidate skill on identical tasks, report critical safety failures separately, and retain held-out tasks independently. A real repository benchmark cannot be replaced by a fake-CLI smoke test.
