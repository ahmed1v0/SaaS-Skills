# Release and recovery

Separate local development success, tested behavior, deployment readiness and observed production results. For each gate identify evidence, owner and blockers. Validate environment-specific configuration and secrets without printing values. Check old and new binaries against schema and queue formats, migration order, backup freshness and a timed restore rehearsal.

Map dependencies to readiness, liveness and degraded behavior. Establish useful correlation, redacted logs, alert ownership and thresholds for errors, latency, worker backlog, retries and cost. Check capacity, connection limits, resource budgets and recovery from dependency outages. Verify replay and quarantine procedures.

For launch define eligible cohort, first customer outcome, support path, adoption measure and stop conditions. Sequence rollout, smoke checks, monitoring window and rollback authority. Include how to reconcile writes made during rollout. A feature flag cannot reverse data loss. Report a hold when a critical gate lacks evidence. Execute release steps only within explicit authorization.
