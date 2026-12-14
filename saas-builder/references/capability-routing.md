# Core decision intelligence: capability routing

Use for material product discovery, feature planning, cross-module implementation or workflow audits. A narrow technical or visual edit does not justify full product discovery.

## Discover and reuse

Identify the requested outcome, actor, scope, existing behavior and explicit exclusions. Locate the nearest working path and requirements. Separate evidence, unresolved policy and technical implementation details. A product archetype is a hint, not a reason to invent a capability.

## Select and expand

1. Select the smallest set of catalog capabilities needed to achieve the outcome.
2. For each selected capability, identify the invariant or observable outcome that justifies it; load the corresponding detailed guide only when the catalog is insufficient.
3. Follow an adjacent capability only when a required contract, state transition, side effect, access check or consistency boundary depends on it. Stop when existing behavior satisfies that dependency. Record reuse rather than recursively expanding every possible integration.
4. For each atomic requirement apply the core REUSE / ASK / IMPLEMENT / ASSUME / DEFER rules. A selected capability is not authorization to implement everything in its guide.
5. Reconcile the chosen scope with the original outcome, including denial, invalid state, retries or failure as relevant. Do not turn a missing feature into an invented business policy.

## Ask if unresolved

Use [question design](question-design.md). Maintain stable decision IDs only for material decisions. Resolve a parent before asking conditional children. For each question name two plausible outcomes, the implementation difference, and the dependent requirements. If existing evidence resolves it, record the answer instead. If no material difference exists, choose a reversible convention. If the parent excludes a capability, do not ask its follow-up questions.

## Implement and verify

Use [business intelligence](business-intelligence.md) to trace complete workflows, assign requirement IDs and classify evidence. Use [delivery intelligence](delivery-intelligence.md) for impact and exit checks. Distinguish capability coverage (relevant guides consulted) from requirement completeness (agreed outcomes implemented and verified). A capability or table existing in source is not acceptance evidence.

## Defer

Reject scope justified solely by a generic checklist, industry label, hypothetical scale or an unanswered optional capability. Do not defer essential safeguards. Stop after a proportional set of questions and a coherent next slice. For discovery-only tasks return the plan, not edits.

## Standard guide contract

Each detailed capability section uses the same five fields: Discover/reuse, Ask if unresolved, Implement/invariants, Verify, and Defer. The guide supplements the core decision rules; its suggestions are conditional, not preapproved policies.
