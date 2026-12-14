# Implementation intelligence

Use for cross-module changes, refactors, complex features and follow-up implementation. Skip formal matrices for narrow edits.

## Impact analysis before editing

Start with the affected entry point and nearest working path. Trace callers and consumers of changed contracts, data, permissions, configuration, jobs, external integrations and user-facing actions. Include migrations and older clients/deployed versions when relevant. Search for equivalent paths that share the behavior (for example, login, resend and recovery may share a challenge service). Identify direct dependencies, indirect effects, contracts to preserve, and unknown areas. Record evidence, not speculative repository-wide risk.

For each material impact record: component, source location, intended change, protected contract, failure risk, verification method. Treat incompatible data/API changes and new permissions as explicit decisions when policy is unclear. Do not widen the task to fix unrelated defects; report separately.

## Acceptance tracker

Reuse existing agreed requirements and acceptance IDs. Express checks as observable Given/When/Then or equivalent. Bind each requirement to implementation locations and test evidence. Track status using [business intelligence](business-intelligence.md); a planned test is not executed evidence. Preserve prior status history and distinguish a newly discovered requirement from regression. Mark acceptance verified only when a relevant check actually passes and no known contradiction remains.

## Generate phases

Build dependency order from the customer outcome, prerequisites, unresolved decisions and compatibility. Choose the smallest independently useful vertical slice. Each phase has a goal, included/excluded requirements, reuse, affected components, dependencies, acceptance checks and exit evidence. Block only the dependent slice; continue independent authorized work. Avoid arbitrary layer-by-layer phases and committing unverified work as complete.

For migrations use compatible expansion/backfill/contract sequencing when mixed versions require it; do not automatically add elaborate deployment machinery. Follow the repository's actual conventions. Do not commit, push, merge or deploy without scope authorization.

## Regression verification

1. Record baseline behavior and existing failures where possible; reproduce the reported defect before changing it.
2. Identify a positive acceptance case, the highest-risk negative case, and at least one adjacent unchanged contract for material changes.
3. Run focused checks after the change; inspect the diff for unrelated changes and accidental changes to assertions.
4. Run broader tests proportional to the impact. If a test fails, distinguish pre-existing failure, regression and environment issue using evidence. Fix in-scope regressions; don't relax assertions merely to pass.
5. Recheck acceptance IDs against executed tests and report remaining unknowns, commands, outcomes and production limitations.

Examples: OTP storage change → preserve expiration, resend, concurrent verification and replay contracts; pagination change → stable sort ties and existing filters; refund fix → unchanged capture and reconciliation plus duplicate-refund denial.

## Delivery evidence ladder for multi-component work

When behavior spans a client, API, durable store, worker or provider, explicitly distinguish evidence levels: contract/unit checks, real-store integration checks, browser or client journeys with local services, external provider checks, and deployed-environment acceptance. Map each required outcome to the lowest level that actually proves it. An in-memory concurrency test does not prove database transaction behavior; a mocked email/calendar/payment/model response does not prove the real provider works. Verify realistic storage, migrations from supported previous versions, and competing writes when the invariant depends on them. For a local full-stack journey exercise real sign-in, user actions, state persistence, queued side effects and resulting UI through supported entry points. Use deterministic provider substitutes where necessary and label them.

Maintain a current acceptance record distinct from historical reports. Keep specification, decisions, delivery phases, verified evidence and remaining gates traceable; reconcile after a branch baseline changes. Do not mark unrelated checked items complete just because a later phase passed. For production releases, identify actual artifact versions, migration ordering, readiness prerequisites, rollback/recovery evidence and explicit deployment authorization. Prefer reviewed immutable artifacts and a separate migration step when deployment topology requires it; do not make a distributed deployment architecture mandatory.
