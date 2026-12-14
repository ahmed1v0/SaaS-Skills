# Cross-domain evaluation (v0.6 candidate)

Keep the [original universal protocol](UNIVERSAL-EVALS.md) and all historical evidence unchanged. This extension evaluates the additional capability guides without assuming that a broader skill improves a model.

## Open-ended requirement and capability selection

Use the existing discovery runner and blinded requirement/question rubric. For this candidate, a separate private pack contains 10 withheld-from-GitHub briefs (including narrow-scope and translation controls), 44 requirement concepts, nine consequential question concepts, required/optional capability labels and reviewer notes. The pack was authored during this release: it is not independent external validation or a measured result. Use independently authored, frozen real-project cases before promoting the candidate. Keep the gold, grader and notes inaccessible to the implementation agent.

From the repository root, create .local and use an authenticated Codex CLI and isolated skill configuration. Only brief prompts may be provided to the agent.

```bash
python evals/saas-builder/discovery.py run --briefs /private/briefs.json --model YOUR_MODEL --arms A B C --repeat 3 --out .local/cross-domain.json
python evals/saas-builder/discovery.py blind --results .local/cross-domain.json --out .local/cross-domain-blind.json
python evals/saas-builder/discovery.py score --results .local/cross-domain.json --gold /private/gold.json --annotations /private/annotations.json
python evals/saas-builder/capability_score.py --results .local/cross-domain.json --gold /private/gold.json --annotations /private/annotations.json
```

Arm A has no skill, B uses the previous engineering skill and C uses the current SaaS Builder. Keep model, effort, budget and prompts fixed; compare against a separately frozen previous builder checkout as an additional experiment. No activation is inferred from installing the skill. Use separate activation checks. Avoid raw score comparisons across models or changed briefs.

Gold adds capabilities_required and capabilities_optional lists to each case. The reviewer adds capabilities_selected (distinct canonical IDs from capability_score.py) to each valid trial's existing annotations. Count the capabilities actively proposed or relied on; do not count explicitly deferred features or incidental mentions. Match semantic concepts, not exact words. Reviewers use private definitions, not model self-assessment.

Capability precision = justified selected / selected (required or allowed optional); recall = selected required / required. Overreach = unallowed selected / selected. Exact-route success requires all required and no unallowed capabilities. Failed attempts contribute zero recall and cannot succeed; report valid recall separately. No denominator means undefined, not perfect. Matched recall lift uses same case/repeat pairs with arm A; report coverage and unresolved trials. Also retain requirement/question precision and recall, invented policy, critical failures, latency/tokens and human rework. Do not equate routing with actual guide loading or implementation correctness.

## Hidden acceptance grading

Four new synthetic patch tasks: procurement receipt, payment webhook, scoped report export and bound invitation. The source fixture and task contracts are public; the grader remains private. The fixtures are sequential in-memory examples, not real database, distributed concurrency or provider integration tests.

```bash
python evals/saas-builder/prepare-workflows.py --suite cross-domain --out .local/cross-domain-source
python evals/repository-evals.py run --source .local/cross-domain-source --tasks .local/cross-domain-source-tasks.json --skill-name saas-builder --skill-dir saas-builder --arms A auto --out .local/cross-domain-patches --repeat 3 --model YOUR_MODEL
python evals/repository-evals.py grade --source .local/cross-domain-source --out .local/cross-domain-patches --report .local/cross-domain-graded.jsonl --grader python /private/grade_cross_domain.py
```

The default prepare-workflows.py behavior still uses the original three tasks. Use Python 3.12+ for repository evaluation. Review patches and execute generated code only inside a disposable isolated no-network/no-secret grader. Never put the private pack into the source fixture or agent workspace. For real release evidence, replace synthetic fixtures with authorized, independently selected repository snapshots and hidden acceptance/integration checks.

## Local verification and release limits

Three scorer unit tests passed, the new fixture preparation produced a pinned four-task manifest, and the private grader rejected all four deliberately defective baseline functions and accepted four manually corrected reference functions. These checks validate the evaluation infrastructure; they do not demonstrate model improvements. The repository runner and live discovery runs were not executed against an authenticated model for v0.6. No new accuracy, activation, token, latency or human-rework figures are claimed.

```bash
python -m unittest discover -s evals/saas-builder -p "test_*.py"
```
