# Question design

Ask only after inspecting accessible requirements and evidence. A question is justified when different plausible answers change a permission, workflow, customer promise, persisted policy, financial outcome, or costly commitment.

For each question give the policy to decide, viable options (not artificial choices), a recommended answer conditional on known goals, and the effect on implementation. Ask in dependency order. Group related questions, not unrelated decisions into one yes/no. If a question can be answered by code, configuration, documentation or prior confirmed decisions, reuse that answer and cite it. If evidence conflicts, ask about the conflict explicitly.

Examples:
- Undefined approval policy: ask who can approve and what follows approval. Do not ask which controller name to use.
- An existing organization-scoped subscription model: reuse the established owner; ask only about genuinely undefined lifecycle behavior.
- A missing deadline: ask whether a deadline is actually needed if it materially affects the workflow. Do not invent a duration.
- A known requirement with unknown technical details: choose the existing convention; disclose consequential limitations.

Never ask merely to fill a template. Avoid questions about speculative capabilities the user did not request.
