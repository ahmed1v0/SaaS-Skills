# Application and API changes

Follow one route through binding, authentication, resource lookup, policy, use case, persistence and response. Compare a sibling operation and its clients. Keep transport validation at the boundary, shared invariants in the owning use case or domain and provider details at the edge. Check dependency direction and actual registrations. Preserve status codes, machine-readable errors, nullability and defaults. Exercise old clients when evolving a DTO.

In ASP.NET Core trace middleware order, policy and scoped services. A singleton worker needs a fresh scope per unit. Await I/O, propagate cancellation where safe and avoid sharing a DbContext across parallel work. After a durable commit, client cancellation cannot undo the operation. Give retries a way to recover its result.

For jobs trace the gap between commit, enqueue, external effect and acknowledgement. Reuse durable scheduling. If atomic handoff is essential, persist intent alongside state and dispatch after commit. Handle duplicate delivery, lease expiry, bounded retry with backoff and terminal failures with visible recovery. A local transaction cannot guarantee a remote side effect happens once.
