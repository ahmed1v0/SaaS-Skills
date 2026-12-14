# Engineering and product delivery

Use for material architecture or delivery choices, broad feature plans and readiness decisions. Preserve the core scope and existing repository conventions. Refer to linked guidance only when needed.

## Architecture, API and data design

- **Discover/reuse:** Existing modules, contracts, storage, consistency boundaries, deployment topology and nearest working implementation. Identify the requirement that the current design cannot satisfy.
- **Ask if unresolved:** Material interoperability, consistency, data ownership, compliance or availability requirements. Routine framework, naming and local design choices follow established conventions.
- **Implement/invariants:** Prefer a local coherent change. Compare valid alternatives by correctness, existing constraints, maintenance, cost and reversibility; document why a structural change is necessary. Preserve API/data compatibility and transaction boundaries. Use safe migrations; avoid storing duplicate sources of truth without reconciliation.
- **Verify:** A representative use case, boundary access, failure/rollback, contract compatibility and measured performance where claimed. See [delivery intelligence](delivery-intelligence.md).
- **Defer:** Microservices, generic repositories, event sourcing, new storage or infrastructure absent a demonstrated need.

## Testing and release evidence

- **Discover/reuse:** Existing test conventions, acceptance IDs, baseline failures, test environment and affected contracts.
- **Ask if unresolved:** Only consequential acceptance thresholds or operational commitments; choose routine test mechanics independently.
- **Implement/invariants:** Translate requirements into observable checks. Reproduce the defect, exercise the happy path, highest-risk counterexample and adjacent contract. Prefer integration checks for cross-component invariants; use focused unit tests for isolated logic. Preserve meaningful assertions.
- **Verify:** Record exact checks, outcomes, unexecuted coverage and known failures. A mock or successful build alone does not establish a completed workflow.
- **Defer:** Exhaustive unrelated test rewrites, brittle snapshots and invented coverage targets.

## User experience and frontend

- **Discover/reuse:** Existing tokens, components, interactions, permissions, localization and affected screens.
- **Ask if unresolved:** Only changes to workflow, roles, information disclosure or meaningful customer behavior; infer reversible visual details from established design conventions.
- **Implement/invariants:** Preserve business rules for visual/UX-only scope. Keep actions discoverable and use loading/error/empty/success feedback and accessibility appropriate to the requested flow.
- **Verify:** Existing payloads, validation, action availability, role visibility, responsive layouts and relevant navigation. See [specialized intelligence](specialized-intelligence.md).
- **Defer:** Full design-system rebuild, unrelated feature additions or changed policies during visual work.

## Production readiness and cost

- **Discover/reuse:** Actual workload, deployment, secrets/configuration, health checks, provider usage, recovery, budget and operational ownership.
- **Ask if unresolved:** Availability/recovery objectives, budget ceilings, service/data obligations and launch audience if material.
- **Implement/invariants:** Protect access, backups, migrations and rollback; measure operational costs with explicit assumptions. Bound retries/usage, choose minimum viable topology and identify observable alarms. Separate configuration from demonstrated runtime evidence.
- **Verify:** Applicable deployability, migration compatibility, restore/recovery, provider failures and cost measurements; label production-only checks unknown until executed.
- **Defer:** Speculative scale, expensive dedicated infrastructure, premium integrations or SLA claims without evidence.

## MVP and product readiness

- **Discover/reuse:** Target customer, desired outcome, existing features, customer feedback, adoption signals and constraints.
- **Ask if unresolved:** Decisions changing the core outcome, market, commercial commitment or irreversible customer data behavior.
- **Implement/invariants:** One complete usable slice with necessary safeguards. Separate evidence-backed needs from assumptions; recommend a reversible demand experiment for speculative work. Use [product intelligence](product-intelligence.md) for prioritization and readiness.
- **Verify:** Customer can complete the workflow, support/recovery is available at the actual stage and success criteria are observable. Distinguish feature, beta, production and market readiness.
- **Defer:** Enterprise features, billing, advanced analytics or new infrastructure until a customer or operational need is established.
