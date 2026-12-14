# Workflow contracts

Activate for configurable or published definitions, long-running multi-actor processes, external participant links, asynchronous work or multiple surfaces that expose the same business action. Apply only the sections triggered by the requested outcome. Use the five core decision labels; do not assume every workflow needs versioning, guest access, a work queue or a separate worker.

## Definitions, instances and historical versions

- **Discover/reuse:** Identify the stable resource, its contextual workflow instance, configuration/template ownership, version history and consumers. Find where new instances obtain configuration and which active or historical records refer to it.
- **Ask if unresolved:** Who may publish, when a change becomes effective, whether in-flight instances retain their definition or explicitly migrate, how corrections affect completed history, and which lifecycle steps are optional or mandatory.
- **Implement/invariants:** Separate reusable definition from execution state when their lifecycles differ. If in-flight work depends on a published definition, bind it to the applicable version; editing a draft must not silently change a published contract. Preserve historical references when replacing or retiring data. Use additive compatibility where required. Do not move contextual state onto a shared master record just because the UI shows both together.
- **Verify:** New instance uses the intended publication, existing instance follows confirmed version policy, draft changes are invisible to active work, retired versions remain interpretable, failed publish is atomic and one resource's instance cannot mutate another.
- **Defer:** Generic workflow engines, event sourcing or version tables for configuration that has no historical/active-instance contract.

## Authoritative actions and cross-workflow handoffs

- **Discover/reuse:** Trace all entry points, including list/detail actions, public routes, bulk operations, jobs and downstream creation APIs. Identify the source of truth for current state, prerequisites, scope and available actions.
- **Ask if unresolved:** Actor authority, hold/resume versus terminal closure, allowed exceptions/waivers, manual versus automatic progression, and whether an optional prerequisite can be bypassed.
- **Implement/invariants:** Derive action eligibility and meaningful blocker codes from shared authoritative facts where multiple surfaces need them. Revalidate permissions, ownership, current revision and prerequisites at every mutation, not just the UI projection. Reuse the existing downstream operation when handing off; do not update its state directly around its guards. Distinguish temporary pause, cancellation, completion and reversal according to policy.
- **Verify:** Same eligibility across surfaces, direct API denial, stale projected actions rejected, bulk and alternate routes obey guards, competing decisions allow one authoritative result, hold/resume preserves applicable history, automatic progression retries without duplicate effects.
- **Defer:** Global policy engine or automatic progression when only a simple manual workflow is requested.

## External participant access, drafts and time bounds

- **Discover/reuse:** Existing invitation/session mechanisms, identity binding, revision control, server clock, save/submit contracts, expiry, withdrawal and revocation paths.
- **Ask if unresolved:** Who can access, whether an account is necessary, deadline/extension, resume and multiple attempts, late submission or partial completion policy.
- **Implement/invariants:** Scope external credentials to the intended actor/resource/action and enforce expiry/revocation on each protected operation. Protect secrets at rest and in logs. Use server-authoritative time and revision checks; a stale draft cannot silently overwrite a newer one. Preserve saved content after a failed save or cutoff; report the actual server state and support explicit retry. Finalization and withdrawal must enforce valid transitions and revoke access when policy requires it.
- **Verify:** Wrong identity, replay, expired or revoked access, reload/resume, two clients racing, deadline boundary, duplicate submission, dropped response and terminal access. Test authorized external and internal actors independently.
- **Defer:** New public portal, recording/media capture, realtime synchronization or alternate access modes unless required.

## Durable asynchronous operations and versioned results

- **Discover/reuse:** Persisted operation record, input/version identity, existing queue or scheduler, transaction boundary, cancellation, output history and recovery.
- **Ask if unresolved:** When to regenerate versus reuse, whether old results remain visible, manual recovery authority, retry/expiry limits and review obligations when inputs change.
- **Implement/invariants:** Define queued/running/terminal states as needed, durable operation identity and result revision. Bind output and human review to the exact authorized inputs. Reuse the same transaction or durable delivery intent for required side effects; reconcile dispatch gaps. Prevent stale workers, duplicate messages or late failure notifications from overwriting newer terminal success. If progress is not measurable, expose state and timestamps rather than invented percentages.
- **Verify:** Duplicate enqueue, crash between persistence and dispatch, retry after success, stale worker completion/failure, abandoned operation recovery, input changes during processing, historical result access and version-specific review.
- **Defer:** Additional broker, cache, real-time transport or separate service unless a demonstrated durability, workload or latency requirement calls for it.

Related: [business intelligence](business-intelligence.md), [identity and access](identity-access.md), [integrations and automation](integrations-automation.md), [specialized intelligence](specialized-intelligence.md), [delivery intelligence](delivery-intelligence.md).
