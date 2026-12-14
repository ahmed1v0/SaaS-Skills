# Workflow checks

For each material workflow trace the initiating actor, authorization on the actual resource, valid source state, input validation, state mutation, consistency boundary, side effects, visible outcome and failure path. Separate proven existing behavior from missing or unverified behavior.

Use checks selectively:
- Organizations: verify membership and resource ownership server-side; revocation and cross-tenant denial; ask only if policy is undefined.
- Invitations: issuance, expiry or revocation where applicable, acceptance, duplicate acceptance, intended identity, existing member behavior. Do not invent expiry length or roles.
- Subscriptions: authoritative owner and plan, lifecycle, entitlement enforcement server-side, provider events and reconciliation. Ask about undefined pricing, grace, downgrade and refund policies; never invent amounts.
- Approvals: allowed actor and transition, rejection/cancellation behavior, conflicting transitions, subsequent effects. Ask about undefined approval authority.
- Payments: exact minor-unit invariants, idempotency, unknown outcomes, reconciliation and partial failure; do not silently define monetary rules.
- AI: validate input/output, reject unsupported claims, handle provider failure and usage costs, preserve human oversight for consequential decisions.
- UI: ensure intended roles can discover and complete the workflow; loading/error/empty states as relevant; preserve API contracts for UI-only tasks.
- Operations: recover stuck work and observe failures where required. Avoid creating admin screens for every entity.

Verify the happy path plus the most likely invariant-breaking counterexample. If the runtime is unavailable, label verification incomplete.
