# Business intelligence

Use for new or changed material workflows, incomplete-feature audits and cross-module business changes. For a narrow change inspect only its relevant path.

## Discover a workflow

1. Identify the actor and desired observable outcome. Find the nearest working implementation and trace entry point, permission, precondition, transition, persistence, side effects and visible result. Include background workers and external systems when involved.
2. Record the allowed transitions from actual requirements or code; do not invent a universal lifecycle. For each transition record actor/scope, source state, guard, destination state, mutation, side effects, failure behavior. Identify ambiguous business policy separately from established invariants.
3. Trace upstream prerequisites and downstream consumers. For every necessary missing step, classify IMPLEMENT, ASK, ASSUME, REUSE or DEFER. Split mixed items. For ASK record dependencies and skip inapplicable follow-ups.
4. Check a minimal counterexample for each material invariant: unauthorized actor, invalid state, duplicate request, competing writes, partial success, unavailable dependency, stale data, resource exhaustion, or reversal. Select by risk, not by checklist length.

## Completeness engine

Assign stable requirement IDs. For each agreed requirement record actor/outcome, source, relevant implementation path, observed evidence, status, next check and blockers. Use:
- VERIFIED: relevant executed check or direct observation supports the requested behavior.
- PRESENT_UNVERIFIED: implementation exists but outcome has not been demonstrated.
- PARTIAL: concrete evidence shows only part of the agreed outcome exists.
- MISSING: searched relevant paths and found evidence supporting absence.
- DEFECTIVE: demonstrated behavior contradicts an agreed requirement.
- UNKNOWN: insufficient access/evidence.
- BLOCKED: a prerequisite or consequential policy prevents progress.
- NOT_APPLICABLE: excluded by confirmed scope; explain why.

Do not mark an entire feature verified from a successful unit test of an isolated helper. Report the verified count over applicable agreed requirements, with unknown/blocked separately. Do not convert a count into a production-readiness claim. Reuse the same IDs when re-auditing; distinguish new requirements from regressions.

## Cross-domain examples

- Inventory transfer: prove source availability, atomic debit/credit or recoverable coordination, destination visibility, and replay safety. Ask if negative stock or in-transit stock policy is undefined.
- Account recovery: prove identity challenge, expiration/replay protection and session policy; do not assume reset revokes all sessions if existing policy must be preserved. Ask about consequential lifecycle choices, not hashing algorithms.
- Purchase approval: trace authority scoped to the request, valid transitions, competing approval/rejection, and notification after persistence. Ask about undefined thresholds or delegation.
- Customer data export: trace resource authorization through the actual query, generated file ownership and download, and expiry if applicable. UI visibility is not authorization.

Use [workflow checks](workflow-checks.md) for focused risks and [question design](question-design.md) for unresolved decisions.
