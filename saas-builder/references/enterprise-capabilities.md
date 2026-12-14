# Enterprise application capabilities

Activate for information access, operational administration, files, communications or localization. Do not assume all enterprise capabilities are required.

## Reporting, analytics and export

- **Discover/reuse:** Authoritative data sources, shared filters, permissions, query services, exports, metric definitions, timezone and existing date boundaries.
- **Ask if unresolved:** Audience and scope, metric definition and aggregation, reporting period/timezone, currency or unit conversion, required delivery format and freshness.
- **Implement/invariants:** Apply scope before aggregation and export; use stable ordering and shared filter semantics. Preserve precision and reproducible period boundaries. For large exports use bounded processing and authorized artifact delivery. Distinguish actual data from derived estimates.
- **Verify:** Totals reconcile to source, date-boundary/timezone cases, empty and large results, direct download by unauthorized user, filter parity and tenant separation.
- **Defer:** Data warehouse, BI platform, streaming analytics or scheduled reports without measured need.

## Audit and data governance

- **Discover/reuse:** Existing event history, actor identity, timestamps, access rules, retention and privacy policies.
- **Ask if unresolved:** Which actions require audit, who can view it, required retention, sensitive-field masking and contractual obligations. Do not infer compliance from product category.
- **Implement/invariants:** Record material events with actor, resource, scope, action, time, outcome and relevant changes or correlation IDs. Protect audit records from unauthorized mutation and avoid storing unnecessary personal data or secrets. Tie successful audit events to durable changes; record rejected security events separately when warranted.
- **Verify:** Correct attribution, denial and visibility, reliable event creation, no sensitive token leakage, historical readability after record changes.
- **Defer:** Immutable external ledger, certification claims, universal event sourcing or retention automation before policy is known.

## Documents, imports and files

- **Discover/reuse:** Storage, file ownership and metadata, upload/download authorization, importer/exporter, validation and existing version/deletion policies.
- **Ask if unresolved:** Allowed content types and limits, sharing, versioning, duplicate/import behavior, partial success, retention and deletion.
- **Implement/invariants:** Verify content, size and resource scope at trusted boundaries; prevent arbitrary paths and unsafe execution. Validate import rows before durable changes according to agreed atomic/partial policy. Authorize download independently of UI; use bounded storage and safe cleanup.
- **Verify:** Wrong tenant, invalid/oversized file, duplicate import, malformed rows, retry/partial failure and stale access after revocation.
- **Defer:** Full document-management platform, OCR or workflow automation unless needed.

## Notifications and communications

- **Discover/reuse:** Triggers, recipients, templates, localization, channel preferences, queue and delivery state.
- **Ask if unresolved:** Audience, required channels, opt-out rules, urgency, retry/expiry policy and user-visible status.
- **Implement/invariants:** Generate notification after the underlying valid durable state change; preserve correlation and deduplication. Scope recipient data; escape template inputs and avoid exposing sensitive information.
- **Verify:** No notification on rejected mutation, correct recipient and locale, repeated event, failed provider and retry, preference behavior.
- **Defer:** Omnichannel platform, promotional automation and notification-center redesign without demand.

## Administration and localization

- **Discover/reuse:** Scoped settings, admin permissions, recovery actions, shared translations, time/currency/unit formatting and design conventions.
- **Ask if unresolved:** Who can change settings or recover failed operations, precedence of global/tenant/user values, supported languages, timezone, currencies and region-specific policies.
- **Implement/invariants:** Enforce admin authority on actual operations, preserve audit and validate effective settings. Use locale-aware display and existing resources; keep canonical persisted timestamps and amounts consistent with system semantics. Avoid translating identifiers or changing data meaning.
- **Verify:** Unauthorized direct request, scope-specific configuration, safe repeat recovery, missing translation, RTL layout where supported, timezone and decimal/number parsing boundaries.
- **Defer:** Generic admin CRUD for every entity, full international expansion, dynamic rule editors and unsupported locales.

Related guides: [identity and access](identity-access.md), [business intelligence](business-intelligence.md), [specialized intelligence](specialized-intelligence.md).
