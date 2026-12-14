# Specialized delivery intelligence

Select only the relevant section. The core decision engine, scope boundaries and acceptance requirements still apply.

## AI features

Discover the intended user decision or outcome, existing providers/prompts, data access, usage limits and any baseline quality evidence. Compare deterministic rules/search with probabilistic generation; choose AI only if it improves the intended outcome. Ask about consequential autonomy, acceptable error/uncertainty, sensitive input use and retention if undefined; do not invent policy.

Define an input/output contract, evidence requirement and safe behavior for invalid/unsupported output, timeout and provider failure. Validate structured outputs server-side; treat retrieved and generated content as untrusted data, never authority to execute actions. Enforce resource access before retrieval, avoid leaking secrets or tenant data, and retain human review for consequential decisions where required. Prevent repeated jobs from duplicating side effects or unexpected billing.

Before claiming quality, evaluate against representative cases including ambiguous input, insufficient evidence, invalid schema and failure paths. Record model/prompt version, task pass rate, latency and token/cost measurements when available. Separate quality improvements from format compliance. Use provider abstraction only when switching or testing requirements justify it.

## UI/UX enhancement

Classify requested scope:
- Visual: typography, colors, spacing, styling; preserve behavior.
- UX: layout, navigation, interaction and feedback; preserve business rules and discoverability of existing actions.
- Functional: change the explicitly requested behavior; verify contracts.
- Business: change policy only after consequential decisions are confirmed.

Inspect shared components, tokens, localization/RTL and responsive layout before redesign. Preserve existing workflows, action availability, authorization, validation, payloads, filtering and sorting unless explicitly requested. Verify keyboard access, contrast, focus, loading/empty/error/success states and mobile behavior where affected. Do not add features merely to fill a dashboard. For material changes compare before/after paths and run focused UI/contract regression tests.

## Production readiness

Distinguish local implementation, tested behavior, deployability and production verification. For the actual product stage and risk inspect: environment config and secrets, migration compatibility, identity/access boundaries, external credentials and contracts, background processing, health checks, observability, backup/restore, rollback, data retention, support/recovery and capacity. Identify evidence and blocker for each applicable gate; a configured backup is not a demonstrated restore. Do not call a product ready based on a passing build, mock or unexecuted checklist. Use separate product/market gates from product intelligence.

## Infrastructure and cost

Discover current deployment topology, traffic/workload, service limits, budget, unit economics and operational ownership. Distinguish measured costs, published estimates and assumptions; state units, usage period and source/date if known. Estimate total cost including database, storage, compute, egress, external APIs, observability and maintenance where relevant. For AI, model input/output tokens, audio duration or requests per workflow; include retries and concurrency. Do not invent provider prices or account usage.

Compare keeping existing infrastructure, a small managed service and larger alternatives only when justified. Choose the least complex configuration satisfying availability, security, latency and recovery requirements. Recommend capacity changes after measurement, not speculative scale. Define budget alarms/usage caps or rate limits when justified, with explicit failure/degradation behavior. Require authorization before provisioning, changing billing or deploying.
