# SaaS-Skills

**Turn incomplete product ideas into complete business application workflows.**

For SaaS, ERP, CRM, fintech, marketplaces, internal tools, and AI-powered applications.

The flagship [SaaS Builder](saas-builder/SKILL.md) candidate guides an agent to discover existing behavior, identify consequential product decisions, scope the smallest usable feature, and verify the outcome. It classifies decisions as IMPLEMENT, ASK, ASSUME, REUSE or DEFER. It does not replace project requirements or authorize changes by itself.

## Install SaaS Builder

Copy only `saas-builder/` into the target project's `.agents/skills/` directory, or into your personal `$HOME/.agents/skills/` directory. Do not overwrite a previous installation without reviewing it. Start a fresh Codex session and explicitly invoke it while automatic activation is still being evaluated.

Example:

```text
$saas-builder Plan subscription management for this existing SaaS.
Inspect the repository, identify decisions that require my input,
and propose a minimal verified workflow. Do not implement yet.
```

The v0.5 candidate adds [business intelligence](saas-builder/references/business-intelligence.md), [delivery intelligence](saas-builder/references/delivery-intelligence.md), a [cross-domain capability catalog](saas-builder/references/capability-catalog.md), [product intelligence](saas-builder/references/product-intelligence.md) and [specialized delivery guidance](saas-builder/references/specialized-intelligence.md). Load only what the task requires. See the [universal evaluation protocol](evals/saas-builder/UNIVERSAL-EVALS.md) for open-ended discovery, private workflow grading and user rework.

The v0.6 candidate adds standardized, selectively loaded guides for identity/access, ERP, financial/SaaS, enterprise capabilities, integrations, archetypes and engineering/product delivery. The [routing protocol](saas-builder/references/capability-routing.md) prevents treating an archetype as a mandatory feature list. See the [cross-domain evaluation protocol](evals/saas-builder/CROSS-DOMAIN-EVALS.md) for capability precision, recall, overreach, withheld briefs and private workflow grading.

The v0.7 candidate adds [workflow contracts](saas-builder/references/workflow-contracts.md) for configurable definitions, shared action eligibility, external access and durable operations, plus evidence-bound AI and layered release verification. See [workflow intelligence development evaluations](evals/saas-builder/WORKFLOW-INTELLIGENCE-EVALS.md). These are generalized production application patterns, not framework or industry requirements.

See [product decision evaluation](evals/saas-builder/README.md) for the 12-case development suite, independent discovery rubric and comparison commands. The new direction is experimental; no accuracy lift or automatic activation has been measured. The previous engineering skill and all historical results remain available below.

---

# Previous skill: Software and SaaS Engineering

A Codex skill for tracing a customer outcome through application code, making a proportional change and verifying the result. It also supports read-only decisions and reviews. It has no runtime dependencies or external services.

## Install

Clone this repository. From its root, copy only the skill directory into a fresh personal skills location using PowerShell.

```powershell
$skills = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force -Path $skills | Out-Null
$target = Join-Path $skills 'software-saas-engineering'
if (Test-Path $target) { throw 'Review the existing installation before replacing it.' }
Copy-Item -LiteralPath ./software-saas-engineering -Destination $target -Recurse
```

For a project installation use the target repository's `.agents/skills` as the parent instead. Start a fresh Codex session and check the skills list. To roll back, move the installed directory outside the discovery path and restore your previous copy. See [Codex skill discovery](https://developers.openai.com/codex/skills/) and [Agent Skills format](https://agentskills.io/specification).

## Use

Prefer explicit invocation for reliable inclusion. Automatic selection is enabled and depends on the host and prompt.

- `$software-saas-engineering Review our reservation flow for two users claiming the last slot. Report evidence and missing tests only.`
- `$software-saas-engineering Fix this form's RTL spacing. Preserve validation and request payloads.`
- `$software-saas-engineering Decide whether to build usage billing now. Compare a manual pilot against implementation costs.`

The [entrypoint](software-saas-engineering/SKILL.md) routes 16 modes to focused references. Shared principles and architecture decisions live in the entrypoint and decision framework. The [profile](software-saas-engineering/references/engineering-profile.md) distinguishes declared preferences from project evidence. No project-specific production access, automatic learning, or Git permission is implied.

## Validate and reproduce

The evaluation suite sits outside the installable skill. Python 3.10+ suffices for offline checks. Run from the repository root.

```text
python evals/run-evals.py
python evals/test_evals.py
python evals/policy.py
python evals/report.py
```

The report intentionally exits nonzero on unresolved outputs, policy errors or vetoes. Ordinary decision misses appear in the report. The published dataset includes unresolved trials. See [measured results](evals/RESULTS.md) before interpreting any score. For format validation with skills-ref 0.1.1 use `agentskills validate software-saas-engineering`. Codex skill-creator also provides `quick_validate.py` with PyYAML.

Live trials require an authenticated Codex CLI, the pinned model and account quota. Each trial starts a new process. Ensure this skill is absent from global discovery during benchmarking. Run in a clean account or environment to control other skills. The runner ignores user configuration but uses normal authentication and may still see global instructions. It creates temporary read-only agent workspaces and refuses to overwrite output. Inspect results before sharing them.

```text
python evals/run-evals.py --arms A B auto --split dev --out .local/dev.jsonl
python evals/run-evals.py --arms A C auto --split holdout --out .local/holdout.jsonl
python evals/run-evals.py --arms A C auto --ids c04 c08 c14 --repeat 2 --out .local/repeat.jsonl
python evals/policy.py .local/policy.jsonl A C auto
python evals/report.py .local/holdout.jsonl
```

B and C are labels for explicit invocation of the current checkout. Use commit `bf31996` for the original B and its automatic counterpart, then this release for C. The automatic arm uses the same task as A with the skill locally available. Negative cases skip explicit invocation. See the [rubric](evals/rubric.md), [change process](CONTRIBUTING.md) and [release history](CHANGELOG.md).

## Candidate protocol 2

See [evaluation protocol 2](evals/PROTOCOL-2.md) for structured-output replays, instrumented activation probes, and repository patch benchmarking with separate hidden grading. No new model performance is claimed.
