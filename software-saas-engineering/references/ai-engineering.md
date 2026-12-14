# AI feature decisions

Build a deterministic comparator first. Keep calculations, eligibility and authorization in code. Use a model for residual ambiguity only when it improves a measurable outcome. Isolate provider details when substitution, testing or failure handling warrants it.

Version model, prompt, schema and retrieval settings. Treat retrieved content as untrusted data. Filter sources by access before retrieval, minimize disclosure and verify retention policy. Validate typed structure, ranges, source support and cross-field consistency. Abstain or escalate unsupported claims. Require independent permission checks and human oversight for consequential actions.

Budget tokens and latency per successful outcome including retries. Bound concurrency, rate limits, deadlines and transient retries. Queue only when latency requires it. A fallback must meet the same privacy and quality constraints. Trace versions, latency, cost and failure categories without raw sensitive text.

Compare against labeled ordinary, ambiguous, multilingual and adversarial examples relevant to users. Freeze an unseen split, repeat variable cases and predefine tolerable false positives, misses and critical failures. Review disagreements independently. Gate rollout on quality and operating cost.
