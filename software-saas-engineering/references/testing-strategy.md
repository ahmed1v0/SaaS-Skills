# Verification by risk

Translate each uncertain behavior into setup, action and observable result. Choose the cheapest faithful boundary. Unit-test pure transitions, integrate actual persistence and permission checks, exercise the browser for cross-layer journeys. Reproduce a bug before fixing it and confirm the same check changes outcome. Characterize public behavior before moving code.

Use clocks, barriers and stable fixtures instead of sleeps. For retries simulate failure after durable success but before acknowledgement. Check final rows, balances, messages and visible state. For denied or invalid actions assert absence of side effects. Rehearse migrations on populated and fresh stores. Compare performance under equivalent load and data.

Run focused checks first and the relevant broader build or suite next. Inspect skips, exit codes and diffs. Record command, scope, evidence and any failing location. Distinguish prior failures with baseline evidence. If infrastructure is unavailable, report exactly what a substitute check leaves unknown.
