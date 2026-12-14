# Specialized delivery intelligence

Select only the relevant section. The core decision engine, scope boundaries and acceptance requirements still apply.

## AI features

Discover the intended user decision or outcome, existing providers/prompts, data access, usage limits and any baseline quality evidence. Compare deterministic rules/search with probabilistic generation; choose AI only if it improves the intended outcome. Ask about consequential autonomy, acceptable error/uncertainty, sensitive input use and retention if undefined; do not invent policy.

Define an input/output contract, evidence requirement and safe behavior for invalid/unsupported output, timeout and provider failure. Validate structured outputs server-side; treat retrieved and generated content as untrusted data, never authority to execute actions. Enforce resource access before retrieval, avoid leaking secrets or tenant data, and retain human review for consequential decisions where required. Prevent repeated jobs from duplicating side effects or unexpected billing.

Before claiming quality, evaluate against representative cases including ambiguous input, insufficient evidence, invalid schema and failure paths. Record model/prompt version, task pass rate, latency and token/cost measurements when available. Separate quality improvements from format compliance. Use provider abstraction only when switching or testing requirements justify it.

### Evidence-bound decisions and versioned results

If AI extracts, classifies, scores or recommends consequential outcomes, separate observations from interpretations and authoritative decisions. Bind each operation to the authorized source and its immutable version, relevant configuration, model/prompt/policy version and normalized inputs. Reuse prior output only when those inputs are equivalent and access remains valid; reprocessing creates a traceable new result, not an unexplained rewrite of history. Distinguish absent, unreadable, conflicting and insufficient evidence. Never substitute another record's evidence when the requested source is missing.

Keep deterministic rules, numeric weights, thresholds, financial calculations and final state transitions in the responsible application policy. Model output must not grant itself authority. Validate supplied evidence references and support for claims, not just JSON shape; reject or downgrade unsupported positives without converting uncertainty into an invented negative. Preserve independent human review when required and bind decisions to the exact result revision. A changed source or result must not silently inherit prior approval. Ask about material recalculation/review policy if undefined.

For evaluations, separate deterministic contract tests with fixed provider responses from actual inference-quality experiments. Include an intentionally invalid response control (fabricated reference, contradictory result or unauthorized source) to catch a grader that always passes. Do not count deterministic fallback, rejected output or cached responses as live model success; report them separately. Record real token/latency telemetry only when supplied and distinguish provider time from end-to-end time. Introduce vector search, new providers or model infrastructure only after representative quality and cost evidence demonstrates a need.

## UI/UX enhancement

Classify requested scope:
- Visual: typography, colors, spacing, styling; preserve behavior.
- UX: layout, navigation, interaction and feedback; preserve business rules and discoverability of existing actions.
- Functional: change the explicitly requested behavior; verify contracts.
- Business: change policy only after consequential decisions are confirmed.

Inspect shared components, tokens, localization/RTL and responsive layout before redesign. Preserve existing workflows, action availability, authorization, validation, payloads, filtering and sorting unless explicitly requested. Verify keyboard access, contrast, focus, loading/empty/error/success states and mobile behavior where affected. Do not add features merely to fill a dashboard. For multi-surface workflows, project the same authoritative status and action eligibility across detail, list, queue and external portal views; recheck authorization and current state at mutation time. Show actionable blockers, honest progress, preserved drafts and recovery paths rather than fabricated percentages or generic errors. For material changes compare before/after paths and run focused UI/contract regression tests.

## Production readiness

Distinguish local implementation, tested behavior, deployability and production verification. For the actual product stage and risk inspect: environment config and secrets, migration compatibility, identity/access boundaries, external credentials and contracts, background processing, health checks, observability, backup/restore, rollback, data retention, support/recovery and capacity. Identify evidence and blocker for each applicable gate; a configured backup is not a demonstrated restore. Do not call a product ready based on a passing build, mock or unexecuted checklist. Use separate product/market gates from product intelligence.

## Infrastructure and cost

Discover current deployment topology, traffic/workload, service limits, budget, unit economics and operational ownership. Distinguish measured costs, published estimates and assumptions; state units, usage period and source/date if known. Estimate total cost including database, storage, compute, egress, external APIs, observability and maintenance where relevant. For AI, model input/output tokens, audio duration or requests per workflow; include retries and concurrency. Do not invent provider prices or account usage.

Compare keeping existing infrastructure, a small managed service and larger alternatives only when justified. Choose the least complex configuration satisfying availability, security, latency and recovery requirements. Recommend capacity changes after measurement, not speculative scale. Define budget alarms/usage caps or rate limits when justified, with explicit failure/degradation behavior. Require authorization before provisioning, changing billing or deploying.
