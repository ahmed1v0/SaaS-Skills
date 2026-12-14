# Workflow intelligence development evaluation

This v0.7 addition tests concrete cross-domain mechanisms: published definition binding, cross-surface action authority, external draft concurrency, versioned evidence, stale workers, contextual data ownership, and release evidence. The eighth brief is a narrow-edit negative control. These are public synthetic development scenarios, not hidden holdouts or model performance evidence. No private application source, production data or identifiers are included.

Run from the repository root in an authenticated, isolated Codex environment (create .local first):
```bash
python evals/saas-builder/discovery.py run --briefs evals/saas-builder/workflow-intelligence-briefs.json --model YOUR_MODEL --arms A B C --repeat 3 --out .local/workflow-intelligence.json
python evals/saas-builder/discovery.py blind --results .local/workflow-intelligence.json --out .local/workflow-intelligence-blind.json
python evals/saas-builder/discovery.py score --results .local/workflow-intelligence.json --gold evals/saas-builder/workflow-intelligence-gold.json --annotations .local/workflow-intelligence-annotations.json
```

Use the existing [blinded rubric](open-ended-rubric.md) and [annotation format](UNIVERSAL-EVALS.md). A/B/C mean no skill, legacy engineering skill and current builder. To measure incremental v0.7 value, repeat the same briefs using a separately frozen v0.6 checkout as C with identical model/effort/budget. Compare matched case/repeat keys, preserve raw results, verify activation separately, and report unresolved attempts. Do not feed the gold file or this document to agents. Concept IDs describe semantic expectations, not exact phrases; accept equivalent approaches. These cases are for development: a release needs independently authored private tasks and real-store acceptance tests.

Critical errors include mutating published definitions in place despite historical commitments, bypassing authoritative approval, silent stale-write loss, substituting unrelated evidence, treating a stale failure as overriding terminal success, inventing ambiguous migration policy, claiming mocked checks prove production readiness, or expanding a label-only edit into account redesign. Count such failures even if requirement recall is high.

Verification of these fixtures is structural only: the briefs, gold and static skill-contract checks do not establish live model quality, automatic activation or real product behavior.
