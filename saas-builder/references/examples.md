# Contrastive examples

## Team invitation

Input: Existing invitations use a signed one-time token and organization membership. The user asks to add invitations to project workspaces; the mapping between workspace roles and organization roles is undefined.

Weak: Build a separate authentication service, invent a default editor role and ask which database to use.

Target: Reuse the existing token mechanism if it supports the workspace binding; ask about role assignment and whether non-members can join. Implement scoped issuance, acceptance, authorization and replay protection consistent with the confirmed policy. Defer a new auth service.

## Usage reporting

Input: A beta customer wants monthly usage export; existing events and CSV exporter are available. No monetization requirement.

Weak: Ask for subscription prices and build a billing engine before the export.

Target: Reuse event data and exporter; implement the requested authorized monthly export. Ask about timezone only if aggregation boundaries are materially undefined and cannot be resolved from conventions. Defer billing.

## Refund recovery

Input: A provider can time out after issuing a refund; existing payment identifiers are stable, but partial refund allocation policy is absent.

Weak: Automatically retry every timeout and assign rounding remainder to the first installment.

Target: Implement known safeguards against duplicate refunds and reconcile unknown outcomes using the established identifiers. Ask about allocation policy only for the affected slice. Do not block independent work or invent financial rules.
