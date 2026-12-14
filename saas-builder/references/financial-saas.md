# Financial and SaaS operations

Activate for monetary effects, financial documents, provider transactions or monetization. Determine whether the feature actually requires billing or accounting. Do not invent financial policies or legal/tax rules.

## Payments, refunds and reconciliation

- **Discover/reuse:** Authoritative transaction ID, provider contract/status lookup, idempotency mechanism, retry state, reconciliation job, ledger/balance updates, existing audit.
- **Ask if unresolved:** Settlement authority, refund eligibility/partial refund allocation, fees, currency, reversal and discrepancy policy. Obtain provider contract evidence before assuming retries are safe.
- **Implement/invariants:** Distinguish failed from unknown outcome. Preserve stable operation identity and request fingerprint; reconcile timeout-after-success before retry or rely on confirmed provider idempotency. Prevent duplicate capture/refund and over-refund. Keep internal state and external effects recoverable; record discrepancies rather than silently overwriting them.
- **Verify:** Timeout after success, duplicate and conflicting replay, out-of-order provider events, competing refunds, provider unavailable, partial persistence and reconciliation recovery.
- **Defer:** New payment provider, extra ledger or payment microservice unless an established constraint demands it.

## Invoices, balances and installments

- **Discover/reuse:** Monetary representation, rounding/tax policy, currency, invoices/lines, balances, due dates, posting/reversal rules and accounting-period controls.
- **Ask if unresolved:** Tax handling and source, discount order, allocation/remainder policy, currency conversion, correction/credit note policy and period boundaries. Do not infer regulatory requirements.
- **Implement/invariants:** Use the existing exact monetary representation (avoid binary floating-point for exact amounts). Maintain total conservation, currency consistency, no overpayment/refund beyond policy and concurrency-safe balance changes. Preserve historical financial records and approved correction paths.
- **Verify:** Non-divisible amounts, boundary/zero/invalid inputs, repeated posting, concurrent updates, exact totals, reconciliation and unchanged historical reports.
- **Defer:** Full accounting/GL, multi-currency or automated tax integrations without a defined requirement.

## Subscription lifecycle and entitlements

- **Discover/reuse:** Subscription owner, plan catalog, entitlement evaluator, provider integration, usage records, billing state and account lifecycle.
- **Ask if unresolved:** Pricing/intervals, trial eligibility, proration, grace periods, downgrade/cancellation effective timing, refunds, usage quota and behavior when exhausted. Ask only for lifecycle branches included in scope.
- **Implement/invariants:** Enforce entitlements server-side against authoritative plan/status; keep permissions separate from paid access. Handle duplicate and stale events and recover from provider inconsistency. Apply confirmed plan/usage limits atomically where necessary. Do not silently charge, remove data or grant extra access on unknown billing state.
- **Verify:** Allowed/denied entitlement via direct API, transition timing, payment failure, repeated event, competing usage, plan change and organization isolation; preserve non-billing permissions.
- **Defer:** Subscription infrastructure for an MVP without monetization requirements, speculative pricing tiers, metering services and custom billing platforms.

Related guides: [identity and access](identity-access.md), [ERP operations](erp-operations.md), [workflow checks](workflow-checks.md).
