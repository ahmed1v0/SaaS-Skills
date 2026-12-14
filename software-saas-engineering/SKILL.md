---
name: software-saas-engineering
description: Design, implement, debug and review application software and SaaS workflows. Use for concrete product engineering decisions, API or UI changes, architecture, data migrations, reliability and release assessments. Skip general explanations, unrelated writing, and non-software tasks.
---

# Software and SaaS engineering

Start from the user's observable outcome. Respect the requested artifact and scope. Keep review and analysis read-only unless changes are requested. A narrow edit needs only the nearby convention, the edit and its focused check.

For material work, inspect repository rules and baseline, find existing implementations and trace one real path from actor through permission, state change and observable result. Separate working, partial, missing, defective and unknown behavior using file, test or runtime evidence. A visible control or registered handler alone proves little. Reuse the working path.

Define observable acceptance examples including the highest-risk failure. For complex changes, plan in independently verifiable slices. Resolve consequential unknowns with evidence or ask before depending on them. State reversible assumptions. Preserve existing contracts and user changes.

Choose the smallest correct option. For consequential decisions compare alternatives on the same constraints, including cost and reversibility. Avoid speculative layers. Consult [decision framework](references/decision-framework.md) for tradeoffs and [profile](references/engineering-profile.md) only for preference questions.

Check the intended branch and diff before authorized Git operations. Keep commits focused. Require authorization for each external or destructive action including push, merge and deployment. Never infer release permission from implementation scope.
