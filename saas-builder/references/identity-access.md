# Identity and access

Activate for identity establishment, credential changes, protected resources, organization membership or account lifecycle. Use only applicable sections.

## Authentication and account recovery

- **Discover/reuse:** Existing identity framework/provider, login methods, challenges, sessions, token transport, throttling, verification and recovery paths. Trace all callers of shared mechanisms.
- **Ask if unresolved:** Public versus invite/admin registration, supported identity methods, MFA requirement, session limits, recovery and revocation policy. Resolve eligibility before asking about public registration details.
- **Implement/invariants:** Use established secure primitives, server-side challenge verification, expiration and single-use semantics, safe secret storage, enumeration-resistant recovery and rate controls. Rotate or revoke sessions according to confirmed policy; prevent bypass through alternate endpoints. Never log passwords, recovery secrets or tokens.
- **Verify:** Valid/invalid credentials, expired/replayed challenge, concurrent consumption, throttling, account suspension and alternate login/recovery paths. Test session behavior before and after credential change.
- **Defer:** Custom crypto, new identity provider, enterprise federation, MFA enrollment UX or SSO unless required by policy or scope. Existing controls still apply.

## Authorization and resource access

- **Discover/reuse:** Server policies, roles, permission assignments, resource ownership, tenant/branch scope, service identities, cache/invalidation and audit.
- **Ask if unresolved:** Which actor may perform which operation, on what resource and scope; delegation, approval thresholds and separation of duties when needed.
- **Implement/invariants:** Enforce resource authorization at the trusted boundary and constrain queries/mutations by authorized scope; deny by default when policy is absent. UI visibility is not a control. Validate service identities, indirect references and exported data. Reuse existing policy evaluation rather than scattering checks.
- **Verify:** Allowed actor, wrong role, wrong owner, cross-tenant request, direct API access, revoked access, indirect resource and bulk-operation boundaries; denied operation causes no side effects.
- **Defer:** ABAC, custom policy engine or additional roles without a demonstrated requirement. Do not infer access from job title.

## Organizations, memberships and multi-tenancy

- **Discover/reuse:** Tenant identity and ownership, organization/branch/department relationships, memberships, invites, scoped settings, existing database isolation and background execution context.
- **Ask if unresolved:** Is tenancy needed? Who owns resources? Can members belong to multiple organizations? Are branch visibility, invitation eligibility and cross-scope delegation defined?
- **Implement/invariants:** Bind invitations to intended organization and identity, guard duplicate acceptance and revocation, propagate trusted scope through queries, caches, jobs, storage and notifications. Respect existing hierarchy; a client-supplied tenant ID is not proof of membership.
- **Verify:** Tenant switching, cross-tenant IDs, duplicate invite, revoked membership, background work and export isolation. Test scope-specific access and ownership after removal.
- **Defer:** Database-per-tenant, complex hierarchy, SCIM, tenant federation or dedicated infrastructure without established constraints.

## Account lifecycle

- **Discover/reuse:** Registration, invitation, activation, suspension, deletion, recovery, membership transfer, owned records, audit and data-retention workflows.
- **Ask if unresolved:** Who can activate/suspend/delete, what happens to owned resources, pending obligations, active sessions and retained records, and whether reactivation is allowed.
- **Implement/invariants:** Enforce confirmed lifecycle transitions at access and mutation boundaries; prevent suspended/deleted accounts from accessing protected resources. Retain or remove records according to established obligations; avoid orphaning ownership.
- **Verify:** Unauthorized state change, concurrent removal/recovery, active sessions after suspension, ownership transfer and retained audit access. Verify denial without changing unrelated account data.
- **Defer:** Automated deletion/retention or irreversible account migration before consequential policy is confirmed.

Related guides: [workflow checks](workflow-checks.md), [question design](question-design.md), [business intelligence](business-intelligence.md).
