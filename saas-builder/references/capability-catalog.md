# Industry-agnostic capability catalog

Use this as a routing index, not a checklist to implement. Select a row only if the requested outcome or established dependencies require it. Inspect existing capabilities before deciding what is missing. Ask about undefined consequential policies; implement established safeguards; defer unrelated expansion.

| Trigger / capability | Discover and reuse | Ask only if undefined | Essential check |
|---|---|---|---|
| Identity, authentication, recovery | Existing identity provider, account lifecycle, sessions, challenge mechanism | Registration eligibility, identity method, session/revocation policy, MFA requirement | Server-side verification, expiration/replay, secure recovery, throttling, no unintended account access |
| Authorization | Resource ownership, roles, permission checks, service identities | Who can perform the action and at what scope | Deny wrong actor/resource/tenant; do not rely on hidden UI |
| Organizations and tenancy | Membership, branches, departments, organization-scoped queries | Ownership hierarchy, cross-scope delegation | Isolation and revocation; do not assume every app is multi-tenant |
| Workflows and approvals | State transitions, rules, assignment, notifications | Authority, thresholds, escalation, rejection/resubmission | Invalid and competing transitions denied; side effects consistent |
| Inventory and resources | Stock movements, allocation, availability, reservations, units | Negative stock, allocation priority, reservation expiry, transfer policy | Conservation, contention, atomicity or recoverable transfer |
| Procurement and sales | Suppliers, orders, receipts, quotations, fulfillment | Partial receipt, price approval, returns and cancellation policy | Order/receipt/stock consistency; duplicate receipt prevention |
| Finance and payments | Monetary representation, ledger or balances, payment references, reconciliation | Currency, tax, rounding, refund and allocation policy | Exact totals, no duplicate charges, unknown outcomes reconciled |
| Subscriptions and entitlements | Plan catalog, subscription owner, provider events, permission evaluator | Prices, trials, grace, downgrade, cancellation | Server-side entitlement checks and event replay safety |
| CRM and customer records | Contacts, accounts, ownership, activities, pipeline | Assignment, visibility, lifecycle, merge policy | Correct resource scope and consistent state/history |
| Documents and files | Storage, access/download, import/export, metadata | Retention, legal hold, sharing and version policy | Ownership, validation, limits, safe deletion and download |
| Reporting and analytics | Data source, aggregation, shared filters, export | Metric definition, timezone/cutoff, report audience | Totals reconcile, no unauthorized data, stable filters |
| Notifications | Existing channels, delivery queue, templates, preferences | Recipients, triggers, opt-outs, urgency | Delivery after valid state change, replay protection |
| Administration and master data | Settings, role checks, recovery actions, units, reference records | Scope, who can change policy, effective dates | Audited permitted changes, safe manual recovery |
| Integrations and jobs | Provider contracts, webhook verification, retry state, schedulers | External promises, supported recovery and source of truth | Duplicate/out-of-order events, partial success, timeout reconciliation |
| Audit, privacy and compliance | Existing audit history, data classification, retention controls | Actual legal/contractual requirements, access and retention | Scoped audit visibility, no unnecessary secrets/PII, traceability |
| AI and automation | Deterministic alternatives, model integrations, cost controls | Decision authority, acceptable uncertainty, sensitive data use | Validated output, human oversight where necessary, bounded costs |
| UI and operations | Shared components, deployment, monitoring, backup/recovery | Material experience or service-level constraints | Accessible outcome, preserved contracts, verified recovery |

## Application archetype hints

- SaaS: identity, membership, onboarding, entitlements when monetization requires them.
- ERP: organization structure, resource movement, procurement/sales, approval, finance, master data.
- CRM: customer ownership, pipeline transitions, activities, reporting.
- Fintech: monetary invariants, authorization, reconciliation, idempotency.
- E-commerce/marketplace: product/listing, ordering, availability, payment, fulfillment and disputes only if in scope.
- Internal tools: scoped access, workflow, reporting, administration.
- Booking: availability, reservation conflicts, cancellation policy.
- Document applications: authorization, version/retention, safe file access.
- AI applications: evidence, uncertainty, evaluation, privacy and bounded usage.

Archetypes can combine. Do not use them as preset architectures or assume a feature is required because its industry commonly has it.

## Dependency discovery

Start with the requested outcome. Follow dependencies only until the invariant can be enforced with existing or minimal new mechanisms. Example: procurement receiving touches order authorization, allowed receipt state, stock movement and possibly reconciliation; an accounting module is not mandatory unless the requested behavior or existing contract requires it. Use [business intelligence](business-intelligence.md) to trace the actual path.

## Detailed guides

Load only the selected guide and relevant sections. Apply the standard decision rules from [capability routing](capability-routing.md).
- [Identity, authentication, authorization, organization hierarchy, tenant isolation and account lifecycle](identity-access.md)
- [Inventory, resource reservations, procurement, sales, approvals and master data](erp-operations.md)
- [Payments, invoices, balances, reconciliation, subscriptions and entitlements](financial-saas.md)
- [Reporting, audit, documents, notifications, administration and localization](enterprise-capabilities.md)
- [External APIs, webhooks, background jobs, retries and idempotency](integrations-automation.md)
- [Application archetypes and cross-domain routing examples](application-archetypes.md)
- [Architecture, testing, UX, production, MVP and cost decisions](engineering-product-delivery.md)
- [Configurable and multi-actor workflows, action contracts, versioning, delegated access and durable operations](workflow-contracts.md)
