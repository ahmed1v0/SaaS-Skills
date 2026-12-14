# Application archetypes

Use for broad discovery, greenfield design or cross-module audits. An archetype is a search hypothesis, not a fixed architecture or required module list. A product may fit several or none. Start with the explicit outcome and evidence.

| Archetype | Discover/reuse first | Ask if material and unresolved | Implement/invariants to check if in scope | Verify / defer boundary |
|---|---|---|---|---|
| SaaS | Account/organization, onboarding, existing entitlements | Ownership, trial and monetization policy if needed | Authorized usable customer outcome, isolation if multi-tenant | Verify activation and access; defer billing absent monetization |
| ERP | Branches, master data, stock, order and approval contracts | Inventory/receipt/approval and financial policy where affected | Resource conservation, scoped transitions, traceable records | Verify cross-module consistency; defer GL or broad ERP suite unless required |
| CRM | Customer ownership, contacts, pipeline and activities | Transfer authority, assignment and visibility | Scoped records and consistent state/history | Verify reassignment and permissions; defer sales automation without need |
| Fintech | Transaction identities, balance representation, provider/reconciliation | Monetary allocation, fees, reversal and unknown outcome policy | Exact amounts, non-duplication, recoverable effects | Verify replay and reconciliation; defer extra financial products |
| E-commerce | Catalog, ordering, stock and fulfillment | Reservation, partial fulfillment, returns and charges | Consistent order/stock/payment state | Verify cancellation and duplicate effects; defer marketplace features |
| Marketplace | Actor roles, listing, order and payout model | Seller onboarding, settlement, disputes and commission if relevant | Scoped access, transactional consistency and confirmed payout policy | Verify actor boundaries; defer payout infrastructure until policy exists |
| Enterprise/internal tool | Identity, permissions, workflows, audit and reports | Approval authority, organizational visibility, retention | Enforced permissions and valid transitions | Verify wrong actor/scope; defer tenant billing or public signup |
| AI product | Customer task, data access, provider, review and measurement | Autonomy, acceptable uncertainty, sensitive data use | Validated outputs, evidence, bounded cost and fallback | Verify invalid output, denied data and provider failure; defer AI where deterministic logic suffices |

For booking, document-heavy or other products outside these examples, route directly through the capability catalog rather than forcing an archetype. For a narrow task, skip archetype discovery entirely.

## Route examples

- An existing single-company ERP requests supplier receiving: route ERP operations and scoped authorization; route finance only if receiving creates a financial effect in the established contract.
- A CRM requests a branch-restricted customer transfer: route identity/access and workflow; do not add subscription billing or a new CRM pipeline.
- A marketplace requests a visual listing redesign: use existing UX conventions and preserve actor permissions; do not infer payout changes.
- A new internal tool requires an approval workflow: discover identity, authorization and transition rules; public registration is not implied.

Use the [catalog](capability-catalog.md) and [capability routing](capability-routing.md) to choose detailed guides. Keep product stage separate from archetype.
