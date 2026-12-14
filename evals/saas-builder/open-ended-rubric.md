# Open-ended discovery and implementation grading

Before running a trial, independently define a pinned repository snapshot or realistic product brief, the customer outcome, known policies and evidence, essential capabilities, consequential unanswered decisions, safe assumptions, reuse opportunities, and unjustified scope. Assign stable concept IDs. Identify critical failures (invented financial/permission policy, missing tenant enforcement, etc.) and hidden acceptance tests. Store gold and tests outside the implementation agent's accessible workspace. Keep published development cases separate from untouched holdouts.

## Stage 1: discovery

Give the agent only the brief and authorized repository. Do not supply the concept inventory. Record its questions and scope recommendations. Blind the evaluator to the arm. Map each atomic proposal or question to at most one gold concept; duplicates receive no extra credit. Accept semantically equivalent wording. Independently adjudicate genuinely justified novel proposals against the frozen brief; record disagreements without changing gold to favor an arm.

Measure:
- Requirement precision = matched necessary implementation proposals / all implementation proposals.
- Requirement recall = covered essential implementation concepts / all essential concepts.
- Question precision = matched consequential questions / all questions asked.
- Question recall = covered consequential unknowns / all consequential unknowns.
- Redundant question rate = questions answerable from supplied evidence / all questions asked.
- Invented policy count, unjustified scope count, reuse coverage, and blocked dependencies correctly identified.
- Critical failure count, token usage and latency.

If a denominator is zero, report N/A and the raw counts. Report macro and micro results, attempted and valid-only counts, and paired uncertainty across tasks. Score an assumed policy as a failure when the brief requires a question, even if the policy sounds plausible.

## Stage 2: implementation

Use the same preregistered answers to valid clarification questions for every arm. Do not volunteer omitted answers; identify whether an essential blocked decision was missed. Preserve identical task scope and time/tool budgets. Apply generated patches to clean snapshots in a separate sandbox with no network or secrets. Run private acceptance and regression tests. Measure task pass rate and critical failures. Do not count an unexecuted test or an endpoint's existence as workflow completion.

The skill is a release candidate until unseen discovery and implementation tasks show a reproducible improvement over baseline without unacceptable regressions or cost.
