# Trace the business outcome

Walk a concrete record from creation to terminal state. For each transition identify actor, ownership, allowed source states, guard, durable writes, external effect, user-visible result and recovery owner. Include administrative overrides, approvals, rejection and cancellation where supported. Distinguish required outcomes from convenience notifications and optional enhancements. Surface undefined policies before encoding them.

Example: two people reserve the same window. Define whether adjacent or overlapping intervals conflict. Enforce the chosen rule at the shared write boundary. A stale availability screen should recover with fresh choices. Confirm the loser has no confirmation message or orphan charge. Test two independent connections synchronized before the write.

For financial effects establish currency, units, precision, rounding boundary, fee allocation and refund policy from authoritative rules. Use exact amounts. Reconcile totals and outstanding balances across partial operations. Bind operation identity to owner and payload. Serialize competing updates or conditionally write against remaining balance. Treat a provider timeout as unknown. Reconcile by stable reference before retrying. Preserve an audit trail for reversals and operator decisions.
