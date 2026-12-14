---
name: software-saas-engineering
description: Use for repository engineering tasks such as implementing features, fixing bugs, reviewing code, refactoring, testing, or choosing SaaS architecture and product tradeoffs. Covers APIs, tenant authorization, payments, concurrent writes, data migrations, AI integration, UI changes, performance and release readiness. Do not use for standalone translation, copywriting or general definitions.
---

# Software and SaaS engineering

Preserve the requested output format. For structured output, follow the supplied schema exactly; check field types, allowed values and uniqueness where required. Do not add prose outside JSON. Keep review and analysis read-only unless changes are requested. For a narrow edit, follow the nearby convention and run a focused check.

For material work, inspect repository rules and baseline, find existing implementations and trace one real path from actor through permission, state change and observable result. Separate working, partial, missing, defective and unknown behavior using file, test or runtime evidence. A visible control or registered handler alone proves little. Reuse the working path.

Define observable acceptance examples including the highest-risk failure. For code changes, verify both the repaired behavior and adjacent unchanged contracts; do not modify tests merely to obtain a pass. For complex changes, plan in independently verifiable slices. Resolve consequential unknowns with evidence or ask before depending on them. State reversible assumptions. Preserve existing contracts and user changes.

Choose the smallest correct option. For consequential decisions compare alternatives on the same constraints, including cost and reversibility. Avoid speculative layers. Consult [decision framework](references/decision-framework.md) for tradeoffs and [profile](references/engineering-profile.md) only for preference questions.

Check the intended branch and diff before authorized Git operations. Keep commits focused. Require authorization for each external or destructive action including push, merge and deployment. Never infer release permission from implementation scope.

## Select by requested outcome

Use the closest mode. Read only the linked material that changes the decision. Combine modes when the outcome crosses a boundary.

- Feature implementation — deliver one usable path including failure recovery. For service changes follow [backend](references/backend-engineering.md).
- Code review — inspect the diff and affected callers. Lead with concrete regressions by severity, location, trigger, impact and missing test. If none, say what remains untested.
- Architecture review — trace dependency and transaction boundaries. Compare a local repair with structural change using the decision framework.
- Business workflow analysis — map actors, states and gaps using [business analysis](references/business-analysis.md), especially for payments.
- Bug investigation — reproduce, inspect logs, trace the failing path, confirm the cause, then fix narrowly and replay the reproducer.
- Refactoring — characterize contracts, move one responsibility and compare behavior.
- Performance optimization — baseline a real workload, isolate the hot path, change one factor and remeasure.
- Security audit — prioritize demonstrated exposure and verify denials using [security](references/security-engineering.md).
- Database design or migration — establish invariants, query evidence and upgrade safety using [data](references/database-engineering.md).
- UI/UX enhancement — preserve workflows and business logic in visual tasks. Follow [frontend](references/frontend-engineering.md).
- SaaS product analysis — decide build, simplify, validate or defer using [product](references/saas-engineering.md).
- AI feature engineering — justify probabilistic work against a deterministic comparator using [AI](references/ai-engineering.md).
- Production readiness audit — report evidence and blocking gates using [release](references/production-readiness.md).
- Technical debt assessment — rank measured harm and propose the smallest safe repair using the decision framework.
- Testing and verification — map acceptance criteria to executed checks using [testing](references/testing-strategy.md).
- Product launch preparation — combine product success signals with release sequencing, support and stop conditions.

## Close against evidence

Inspect the diff against acceptance examples, access and data guarantees, regression coverage, dependencies and documentation. Run applicable builds and checks. Fix in-scope failures and report evidence and gaps. Local results cannot verify production.

When reporting implementation status, use **Implemented and verified** only after relevant checks succeed. Otherwise distinguish **Implemented but not verified**, **Partially implemented**, **Not implemented**, **Blocked** and **Not applicable**. Name any failing checks.
