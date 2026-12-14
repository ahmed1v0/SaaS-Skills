# ERP and business operations

Activate when the requested workflow changes resources, commercial orders, approval states or shared operational configuration. Do not assume accounting, procurement, or sales modules must exist together.

## Inventory and resource reservations

- **Discover/reuse:** Stock source of truth, units, location/lot/serial models where used, stock movements, allocations and concurrency mechanisms.
- **Ask if unresolved:** Negative stock, reservation expiry and priority, in-transit ownership, partial fulfillment, lot selection or valuation when required.
- **Implement/invariants:** Enforce quantity/unit validity, authorized source/destination, availability and conservation. Reserve, release or transfer atomically at the actual boundary or use recoverable coordination. Exact replay cannot allocate again; conflicting replay is rejected.
- **Verify:** Insufficient stock, simultaneous claims, duplicate transfer/receipt, partial failure, cancellation and unchanged unrelated location/tenant quantities. Check conservation across on-hand/reserved/in-transit quantities under confirmed definitions.
- **Defer:** Barcode/serial tracking, costing methods, demand forecasting and multi-warehouse support unless required.

## Procurement and sales

- **Discover/reuse:** Suppliers/customers, purchase/sales order state, approved price/quantity, receipt/fulfillment, stock movement, invoices and existing return handling.
- **Ask if unresolved:** Approval thresholds, partial receipts/shipments, over-delivery, price overrides, cancellation/return rules and when invoicing occurs.
- **Implement/invariants:** Match lines to the authorized order and current state; prevent quantities or financial effects beyond confirmed policy; reconcile received/fulfilled amounts with stock and order totals. Preserve source documents and traceable corrections.
- **Verify:** Invalid order/line, unauthorized branch, duplicate receipt, partial fulfillment, competing requests, return/reversal and existing order visibility.
- **Defer:** Supplier portals, automatic purchase generation, shipping integrations and general ledger changes when not needed for the requested outcome.

## Approvals, assignments and workflow transitions

- **Discover/reuse:** Current states, transition guards, actor authority, organization scope, assignment and existing notifications/audit.
- **Ask if unresolved:** Required approvers, thresholds, delegation, separation of duties, resubmission, escalation and what approval triggers.
- **Implement/invariants:** Enforce allowed transition on persisted current state and scoped actor. Prevent competing decisions from producing two terminal outcomes. Emit effects only after the decision is valid and durable; track recovery if external delivery fails.
- **Verify:** Wrong actor, wrong scope, invalid state, duplicate and competing transitions, rejected attempt leaves state/effects unchanged, downstream effect on success.
- **Defer:** Generic workflow engines or configurable multi-level approval designers unless actual variation justifies them.

## Master data and organizational configuration

- **Discover/reuse:** Existing units, currencies, tax/reference codes, warehouses, branches, item identifiers, scoped settings and effective dates.
- **Ask if unresolved:** Ownership and uniqueness scope, who maintains values, deactivation/history behavior, effective-date rules and mandatory units/currency.
- **Implement/invariants:** Validate references and uniqueness at the authoritative boundary; preserve historical transactions when master data changes. Distinguish disabling from destructive deletion; use existing configuration resolution.
- **Verify:** Duplicate identifier, invalid reference, disabled code on new operation, historical data remains interpretable, unauthorized configuration change and scope leakage.
- **Defer:** Global master-data platform, dynamic configuration DSL or full localization redesign without need.

Related guides: [identity and access](identity-access.md), [business intelligence](business-intelligence.md), [workflow checks](workflow-checks.md).
