# Universal builder evaluation (v0.5 candidate)

Preserves the previous 12-case/76-decision suite and historical results. No live accuracy, token, latency, activation or human-rework improvement has been measured for this candidate.

## Open-ended discovery and questions

Ten synthetic development briefs cover ERP receiving, account recovery, inventory transfers, CRM, refunds, reporting, approvals, AI, MVP launch and UI-only scope. No answer choices or expected requirements are exposed in the prompt. These public cases are not untouched holdouts. Author and freeze independent private gold for real release tests.

Run from the repository root with an authenticated Codex CLI and isolated skills configuration. Remove global copies of the evaluated skills. Output files are private; raw traces may contain sensitive information.

```bash
python evals/saas-builder/discovery.py run --model YOUR_MODEL --arms A B C --repeat 3 --out .local/discovery.json
python evals/saas-builder/discovery.py blind --results .local/discovery.json --out .local/blind.json
python evals/saas-builder/discovery.py score --results .local/discovery.json --gold /private/gold.json --annotations /private/annotations.json
```

Create .local first. Arm A has no skill, B the legacy engineering skill, C the current builder. D/E remove core sections for exploratory ablations; references can still contain related guidance. The host must activate the skill; no activation is inferred from installation. See the independent [rubric](open-ended-rubric.md). This runner uses inline briefs, not real repository access. For real repository discovery use independently pinned snapshots and the same blinded rubric.

Gold format: a JSON object keyed by brief ID; each value contains arrays of stable concept IDs named requirements and questions. Store semantic definitions in separate private reviewer notes. Blinded reviewers receive only the brief and answer, never the arm labels or raw traces; response text may still reveal treatment. Each annotation is keyed by trial ID with requirements_matched and questions_matched (distinct gold IDs), requirements_proposed and questions_proposed (all atomic proposals/questions), critical, invented, unjustified and redundant (nonnegative counts). Keep original notes and adjudication. Do not count an unsupported assumption as a matched question. Record unresolved attempts as zero recall contribution; precision is undefined when no proposals exist.

## Private business workflow grading

Three deliberately defective synthetic fixtures exercise inventory conservation/replay, scoped approval transitions and account-recovery challenge replay/expiry. They are sequential in-memory functions, not production systems or concurrency tests. The grader is supplied privately outside GitHub; keep it inaccessible to the implementation agent. It detects the original defects and passes manually corrected reference behavior (local grader checks, not model results).

```bash
python evals/saas-builder/prepare-workflows.py --out .local/workflow-source
python evals/repository-evals.py run --source .local/workflow-source --tasks .local/workflow-source-tasks.json --skill-name saas-builder --skill-dir saas-builder --arms A auto --out .local/workflow-patches --repeat 3 --model YOUR_MODEL
python evals/repository-evals.py grade --source .local/workflow-source --out .local/workflow-patches --report .local/workflow-graded.jsonl --grader python /private/grade_workflows.py
```

Use Python 3.12+ for the repository runner. Run grading only in a disposable no-network, no-secret environment with filesystem isolation. The grader must not be copied into the source repository or visible to the coding agent. Review patches before executing generated code. For authentic hidden holdouts replace the public fixtures with independently selected, authorized business repositories and private integration tests.

## Human rework and interaction measurement

Record real sessions under equivalent task scope, budget and user-answer policy. Use one JSON row per task/arm/repeat with completed (boolean), user_turns, agent_turns, clarification_questions, redundant_questions, correction_turns, rework_minutes and elapsed_minutes (nonnegative integer counts/minutes). Count one correction turn for a user instruction correcting a mistaken implementation/assumption, not for an answer to a necessary clarification. Time rework actually spent; do not estimate from agent text. Completed means externally verified acceptance, not an agent claim. Retain incomplete sessions. Run:

```bash
python evals/saas-builder/rework.py /private/sessions.json
python -m unittest discover -s evals/saas-builder -p "test_*.py"
```

Compare completion rates and total turns/rework across attempted sessions; also report medians for completed sessions separately to avoid survivorship bias. Pair identical tasks, use repeated trials, freeze grading before evaluation and report uncertainty. Lower question counts alone are not success if critical decisions are omitted.
