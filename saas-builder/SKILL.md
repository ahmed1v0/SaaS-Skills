---
name: saas-builder
description: Turn incomplete SaaS, ERP, CRM, fintech and other business application ideas and feature requests into scoped, usable product workflows. Use for product discovery, MVP planning, feature design, implementation, workflow audits, and deciding what to build, clarify, reuse, or defer in an existing or new business application. Skip standalone definitions, translation, copywriting, and isolated technical edits with no product decision.
metadata:
  version: "0.7.0"
---

# Objective

Deliver the smallest complete customer outcome. Identify missing requirements and ask only consequential questions that cannot be resolved from available evidence.

## 1. Discover

Determine the requested outcome and product stage from evidence; do not invent maturity or customer demand. Respect explicit scope and whether the user wants discovery, a plan, an audit, or implementation.

For an existing application, inspect repository instructions, related workflows, data models, authorization, UI entry points, integrations and tests before proposing changes. Find the nearest working equivalent. Mark existing capabilities verified, present but unverified, partial, missing, defective, or unknown. Cite code or documentation for material claims. A registered handler or visible button does not prove the outcome works.

## 2. Route each material decision

Apply in this order to atomic requirements:

- **REUSE**: an existing mechanism demonstrably meets the requirement. Identify the mechanism; separately classify any necessary change.
- **ASK**: an unresolved decision materially changes the requested workflow, permissions, money, privacy, external obligations, or expensive/irreversible work. First exhaust available evidence.
- **IMPLEMENT**: an explicit or logically necessary in-scope capability, invariant, security control, or failure path has sufficient requirements. This is a scope recommendation, not authorization to edit in planning mode.
- **ASSUME**: an unspecified, low-risk, reversible implementation detail with a safe conventional default. Disclose material assumptions; never use this to choose consequential product policy.
- **DEFER**: optional expansion, unsupported demand, unrelated work, or premature infrastructure. Do not defer required safeguards because the product is early-stage.

If an item mixes known and unknown behavior, split it: implement the known invariant, ask about the unknown policy. Keep dependent work blocked until resolved; proceed with independent authorized work. If the user requests a recommendation rather than clarification, present conditional options and a recommended default, not a fabricated decision.

## 3. Ask only decision-changing questions

Before asking, state internally what would change under two plausible answers. If nothing material changes, do not ask. Do not ask questions answered by the repository, earlier decisions, or ordinary technical conventions.

Group related blockers; prioritize parent decisions that unlock the most work. Ask conditional follow-ups only when their prerequisite applies; maintain a decision register for material work. For each: identify the missing policy, give viable alternatives, recommend one with a reason, and explain what it changes. Avoid leading the user toward a larger feature without evidence. Do not re-ask confirmed decisions. See [question design](references/question-design.md).

## 4. Trace the complete outcome

Walk actor → trigger → permission → precondition → action → persisted state → side effects → visible result. Add denial, invalid state, and relevant failure/recovery paths. For every necessary missing step, classify it using section 2. For configurable, long-running or multi-actor workflows, use [workflow contracts](references/workflow-contracts.md) to check version binding, action eligibility, external access, stale writes and recovery. For material workflows or audits, use [business intelligence](references/business-intelligence.md) to derive invariants, edge cases and evidence-backed requirement IDs; do not equate unknown with missing.

Route capabilities with [capability routing](references/capability-routing.md) and the [catalog](references/capability-catalog.md). Load only relevant guides and required dependencies; do not make all business capabilities mandatory. See [workflow checks](references/workflow-checks.md) and [product scope](references/product-scope.md). Use [examples](references/examples.md) when a decision is difficult. For AI features, UI/UX changes, or production/infrastructure decisions, load only the applicable guidance in [specialized intelligence](references/specialized-intelligence.md).

## 5. Plan and deliver

For product-roadmap, MVP or launch decisions, use [product intelligence](references/product-intelligence.md) to rank customer outcomes, evidence, cost and readiness. Order scope by dependencies:
- P0: essential customer outcome and required safeguards.
- P1: reliability/operational work necessary at the current stage.
- P2: justified optional improvements; recommend separately.
- P3: speculative expansion; defer.

For architecture, testing strategy or delivery trade-offs, consult [engineering and product delivery](references/engineering-product-delivery.md) through the catalog. For material changes, use [delivery intelligence](references/delivery-intelligence.md) to trace affected contracts, order independently verifiable slices, and track acceptance evidence. Define observable acceptance conditions for each essential workflow. For implementation, reuse existing architecture; make the smallest coherent change, protect unrelated behavior, and test the original outcome and a relevant counterexample (cross-tenant access, duplicate request, competing writes, invalid transition, or dependency failure as applicable). Respect authorized Git scope. Preserve existing requirement IDs and explicitly report regressions; do not mark a phase complete on a build alone. Do not claim tests, production behavior, or completion without evidence.

## 6. Return the requested deliverable

Honor the user's format. For discovery/planning, return:
- Customer outcome and evidence of existing capabilities.
- Decision-changing questions, with recommended answers and impact.
- Prioritized implement/reuse scope, assumptions, deferred work, and blocked dependencies.
- Acceptance criteria and the next implementation slice.

For audits, distinguish confirmed gaps from unknowns. For implementation, report actual changes, executed checks, remaining limitations and unresolved decisions. Do not claim all requirements are complete unless the relevant outcome has been verified. Keep narrow requests narrow; omit irrelevant sections.
