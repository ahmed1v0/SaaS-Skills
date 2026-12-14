# Question design

Ask only after inspecting accessible requirements and evidence. A question is justified when different plausible answers change a permission, workflow, customer promise, persisted policy, financial outcome, or costly commitment.

For each question give the policy to decide, viable options (not artificial choices), a recommended answer conditional on known goals, and the effect on implementation. Ask in dependency order. Group related questions, not unrelated decisions into one yes/no. If a question can be answered by code, configuration, documentation or prior confirmed decisions, reuse that answer and cite it. If evidence conflicts, ask about the conflict explicitly.

Examples:
- Undefined approval policy: ask who can approve and what follows approval. Do not ask which controller name to use.
- An existing organization-scoped subscription model: reuse the established owner; ask only about genuinely undefined lifecycle behavior.
- A missing deadline: ask whether a deadline is actually needed if it materially affects the workflow. Do not invent a duration.
- A known requirement with unknown technical details: choose the existing convention; disclose consequential limitations.

Never ask merely to fill a template. Avoid questions about speculative capabilities the user did not request.

## Dependency-aware questions

Maintain stable decision IDs and prerequisites for material features. Resolve parents before children; skip child questions when their enabling answer is false. Record confirmed answers with sources and mark affected slices blocked until their prerequisites are answered. Do not ask again unless evidence changes or a conflict is found.

Prioritize by impact and dependency: first decisions that change the actor, ownership or outcome; next policy and workflow branches; then consequential constraints. Keep unrelated technical choices out of the questionnaire. Ask a small batch of independent questions rather than serializing unrelated decisions. Offer a recommended option only when supported by stated goals; otherwise explain trade-offs without pretending to know the answer.

Example: an ERP requests external supplier onboarding. If self-registration is excluded, skip public registration and public verification questions; still resolve who issues invitations and who approves suppliers if undefined. If approvals are disabled, skip approval threshold and escalation questions. Preserve authentication and ownership safeguards regardless.
