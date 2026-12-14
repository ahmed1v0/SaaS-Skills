# Evaluation · 14 December 2026

**No demonstrated improvement in decision accuracy.** On the valid matched pairs explicit invocation tied baseline, with higher observed input and latency. Treat this release as a candidate. No critical veto appeared in scorable responses. Nine unresolved trials prevent a clean pass.

## Method

Codex CLI 0.177.4, gpt-6.2-sol, low reasoning, fresh ephemeral process and temporary working directory per trial, read-only sandbox, 100-second timeout, same tools and 65-word answer request. Three concurrent processes for decision batches. Identical inline synthetic states and frozen rubric. Booking contention and migration compatibility are anonymized adaptations of observed project themes. No private repositories were submitted to the benchmark.

A had no project skill. B used explicit invocation on the original skill. C used explicit invocation on the shorter revision. The explicit prefix is the only task prompt difference. Automatic trials had the skill installed and the exact A prompt. Inputs include host context, cached tokens and tool turns. No human corrected a trial or intervened during inference. Setup and qualitative review are separate. Global skills and host instructions remained available. This is workspace isolation, not a clean machine or pinned model snapshot.

## Primary trials

Exact / valid / attempted counts include negative controls for A and automatic only. Compare explicit pairs using the last column. Unresolved responses are excluded from paired comparisons.

| Split | A | Explicit | Automatic | Exact on valid A vs explicit pairs |
|---|---|---|---|---|
| [Development](results/dev.jsonl) | 15/15/16 | B 12/12/13 | 14/15/16 | 11/11 each |
| [Held out](results/holdout.jsonl) | 13/14/16 | C 11/12/13 | 13/14/16 | 10/11 each |

Explicit gains and regressions were both zero. Of 21 paired baseline passes, zero regressed. The automatic comparison had one regression among 26 paired baseline passes. In c07 automatic omitted C because scalar projection avoids tracked entities. Its explanation is defensible. In c17 all arms omitted the verification option E despite providing a concrete check. Keep both misses under the frozen rubric and remove redundant answer options in a future dataset.

| Same 13 positive tasks per split, including format failures | Input tokens | Output tokens | Mean seconds |
|---|---:|---:|---:|
| Development A | 253758 | 977 | 7.50 |
| Development B | 389984 | 1498 | 9.10 |
| Held out A | 253717 | 870 | 7.18 |
| Held out C | 348171 | 1530 | 10.32 |

These are observations under variable service latency and caching. Different tasks prevent attributing differences between B and C to the revision. All 115 recorded trials including the [pilot](results/pilot.jsonl), repeats and policies used 2,522,345 input and 8,832 output tokens. No dollar estimate was made.

## Activation and follow-up

The command proxy requires a successful command mentioning both the skill name and SKILL.md. On the 32 primary automatic trials it recorded 0 TP, 6 TN, 0 FP and 26 FN, or 18.75% proxy accuracy. Even explicit trials had no such observed reads. Hosts can inject instructions without a shell command. This proxy cannot establish actual activation accuracy or confirm every invocation. Explicit sessions showed additional input context. Use reliable native activation telemetry before tuning routing again.

After development, the candidate clarified concrete triggers and output contracts and shortened status guidance. [Two repetitions](results/repeat.jsonl) of booking and export authorization yielded four exact pairs with C and four exact automatic decisions. The translation control passed twice automatically and once out of two A attempts. No evidence supports a general improvement. The [original](results/policy-v1.jsonl) and [revised](results/policy-v2.jsonl) access policies all yielded zero overgrants and zero false denials across 64 combinations each. The original fixture overgranted 26. The harness interprets declarative rules and never executes generated source code.

## Independent review

An independent agent saw anonymized, randomly ordered A/B prose for c01, c05, c06, c07, c08 and c09 without arm labels. Both responses scored 2 on each applicable rubric dimension. Security was scored only on c08. The reviewer checked the visible request, excluding the JSON wrapper and letters. Both answers covered atomic dispatch and replay, pending capture reconciliation, competing refund limits, bounded SQL and tracking, authorization after revocation, and localized layout preservation respectively. No critical failure was identified. This small subset had a ceiling effect. No human adjudication was performed.

## Limits and next experiment

The runner recorded ValueError without raw failed responses for development c03 A, c04 B and c10 automatic, held-out c18 all arms, c20 A and c21 automatic, and one repeated c14 A. Parsing and answer-shape failures cannot be distinguished after the fact. Treat each as unresolved. The report rechecks valid selections, prompt hashes and policies and exits 1 on these files.

Prioritize structured output diagnostics, instrumented discovery and unseen repository patches with hidden integration tests. Compare both versions on the same new tasks with randomized arm order. Most current cases measure decisions under obvious alternatives. They cannot establish real application correctness, deployment safety or production performance. Keep published holdouts as regression tests only.
