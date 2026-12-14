# Integrations and automation

Activate when state or side effects cross a process, provider, scheduler or delivery boundary. Reuse existing abstractions and verify the actual provider contract rather than assuming exactly-once execution.

## External APIs and provider operations

- **Discover/reuse:** Client/provider contracts, authentication, timeout semantics, operation identity, status lookup, limits, existing adapters and monitoring.
- **Ask if unresolved:** Source of truth, business outcome for unavailable/unknown provider responses, permissible fallback, required recovery and external obligations.
- **Implement/invariants:** Bound requests, validate inputs/responses, preserve correlation and secrets, classify transient/permanent/unknown failures. Retry only under a compatible contract; reconcile unknown irreversible outcomes. Keep local state recoverable after external success.
- **Verify:** Timeout before/after success, invalid response, rate limit, permanent error, partial persistence, duplicate replay and unchanged authorized scope.
- **Defer:** Provider switching abstraction, service mesh or new integration infrastructure unless real variation or limits justify it.

## Webhooks and asynchronous events

- **Discover/reuse:** Provider event IDs, signature verification, timestamp/replay contract, event-to-resource mapping, delivery order and existing event persistence.
- **Ask if unresolved:** Which events are authoritative, conflict resolution, terminal state semantics, late events and reconciliation ownership.
- **Implement/invariants:** Verify authenticity before effects; bind event to actual resource and scope. Deduplicate at durable boundary and reject conflicting reuse of identity. Handle reordered events according to established state rules; acknowledge only when safely persisted or queued.
- **Verify:** Invalid signature, duplicate event, ID collision, out-of-order state, unrelated resource, failure before acknowledgment and replay after durable processing.
- **Defer:** Event sourcing or dedicated broker merely because webhooks exist.

## Jobs, scheduling, retries and recovery

- **Discover/reuse:** Scheduler, worker concurrency, job state, retry policy, leases, idempotency key, transaction boundary, existing manual recovery.
- **Ask if unresolved:** Timing/timezone semantics, eligibility, job concurrency scope, cancellation and operational recovery policy; do not ask about framework conventions.
- **Implement/invariants:** Enforce valid transitions and prevent competing workers from repeating irreversible effects. Use bounded retry/backoff for compatible transient failures; preserve stable identity and attempt history. Recover abandoned work via established lease/reconciliation or explicit operator path; avoid infinite retries. For schedules use the application's authoritative clock conventions and define missed-run behavior when relevant.
- **Verify:** Repeated/overlapping execution, crash after persistence before acknowledgment, stale processing state, transient/permanent failure, cancellation and independent scopes where applicable.
- **Defer:** Distributed scheduler, custom queue, outbox or saga without a concrete consistency or recovery requirement.

## Idempotency contract

- **Discover/reuse:** Existing operation identifiers, request fingerprint, scope, result store and uniqueness/concurrency guarantee.
- **Ask if unresolved:** Semantic identity of the business action and whether different requests using the same identifier should be rejected under current contracts.
- **Implement/invariants:** Same identity and equivalent request cannot repeat the durable effect; conflicting request is rejected, not treated as successful replay. Scope identity appropriately. Persist outcome/dedup state atomically with local mutation or recover using provider-supported identity. Do not claim exactly-once delivery.
- **Verify:** Identical replay, conflicting replay, concurrent duplicate, cross-scope collision and failure/retry at the consistency boundary.
- **Defer:** Global idempotency framework for read-only or naturally idempotent operations.

Related guides: [financial and SaaS operations](financial-saas.md), [ERP operations](erp-operations.md), [delivery intelligence](delivery-intelligence.md).
