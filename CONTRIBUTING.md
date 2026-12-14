# Updating this skill

Keep feedback in a proposed change until the owner approves adoption. Do not harvest project files or chats into this repository. Redact names, identifiers, private decisions and operational data. Use the [profile](software-saas-engineering/references/engineering-profile.md) to distinguish statements, observations and inferences.

## Proposal record

- Date, evidence type, anonymized example and current behavior
- Context and scope, including one counterexample where the proposal should stay dormant
- Proposed wording or deletion, affected reference and risk of overgeneralization
- Existing-version result, candidate result, unseen case and previously passing control
- Reviewer concerns, owner decision, version and rollback commit

A rejected implementation or corrected architecture starts as a local exception. For a recurring failure, reproduce it independently and check whether the cause is routing, ambiguous guidance, excess context, missing domain knowledge, a weak check or a model limitation. Change the narrowest cause. For a convention or new stack, verify applicability in the target repository before making it a default. For a product pivot, record the changed customer assumption and invalidate obsolete examples.

## Release procedure

1. Write a failing example and preserve the old output. Reserve new unseen fixtures before tuning. Published holdouts become regression cases for future releases.
2. Prefer deleting redundant guidance. Keep specialized details in one linked file. Run both validators and offline tests. Use matched agent trials under the same controls. Have another reviewer compare blinded answers.
3. Present costs, regressions, unresolved cases and any critical failure. Hold promotion on safety violations. Require an explicit owner decision for preference changes. Never trade correctness for token savings.
4. On adoption update the profile version for preference changes, release history and evidence. Use a patch for clarification, minor for new compatible capabilities, major for changed invocation or incompatible workflow. Retain old results and identify the prior revision for rollback. Publishing or deploying requires separate authorization.
