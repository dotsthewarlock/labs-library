# R4 — Comparative AI development workflow audit
2026-12-02. Baseline fa574d8733e9512e3ff7d948b9faf8fe6ce3b5df; protected Labs 9e3d1c4a4a78b920d7e7767b8deffc8cf3f80755. [R3 methodology](../r3/STRATEGY.md), [canonical standard](../../../workflow/STANDARD.md), [provisional R2 review](../../reviews/r2/REVIEW.md). This is a bounded descriptive audit, not a controlled productivity study or authorization for R5/R6.
 
## Outcome
Prioritize cycle-level orchestration, recovery, evidence reuse, proportionate validation and explicit stopping rules; retain reporting preference and test it in actual work. No further CI optimization. Security maintenance remains a separate unresolved obligation. No application or toolkit changes.

## Coverage and comparisons
Six selected episodes accounted for: five have primary repository/log or private artifact evidence; sixth has direct evidence of current authored continuation pattern but only a summary lead for original refinement episode. Four have primary run windows, one private artifact observation window, one no reliable window. Zero have complete measured problem-to-verified-outcome wall time; zero have reliable active human time or token/cache cost. These are different tasks and risk profiles; do not pool durations or claim causal effect. [EPISODES.json](EPISODES.json) records chronology, boundaries, authority, eight metrics per episode, missing values, sources and evidence type. Private evidence summarized without personal identifiers, transcript quotes, diagnostic values or private locators.

| Episode | Direct evidence and bounded comparison | Outcome / missingness |
|---|---|---|
| R4-01 R3 publication | One observed GO, exact two-file diff, 34s Pages run | Repository/Pages success; no independent live retrieval, request time unknown |
| R4-02 Balance Companion | Header versions 0.1.0 and 0.2.1; diagnostics artifact; 4051s artifact observation interval | Latest runtime acceptance, rework and full timeline unknown; no conclusion about reuse efficacy |
| R4-03 Decathlon r12 | [Run 46747439277](https://github.com/dotsthewarlock/labs/actions/runs/46747439277) 34 browser regressions, four viewports, 10s validator, 299s run window | Historical controlled validation success, no current application change; original request/acceptance missing |
| R4-04 R2 publication | [Failed run 46955229491](https://github.com/dotsthewarlock/labs-library/actions/runs/46955229491) 241s; [acceptance 46956202481](https://github.com/dotsthewarlock/labs-library/actions/runs/46956202481) passed exact candidate, archive and 3 viewports; [Pages](https://github.com/dotsthewarlock/labs-library/actions/runs/46956640077) passed; 826s observed window | User acceptance inherited from living record, not new independent verification; original research review not independently verified |
| R4-05 CI pilot/security | [Pilot results](https://github.com/dotsthewarlock/labs-library/blob/c044f325bef3a78b41f1e2ba9d3cd2c3a6f346e6/ci-pilot/RESULTS.md), 81s vs 59s medians, 343 excluded runner-seconds, 2312s investigation window, 7 observed GO submissions (2 status-only), 9 initial passes reused and one targeted retry | Pilot accepted, adoption deferred; initial planning and final decision not clocked; avoidability and active human effort unknown |
| R4-06 Reporting refinement | Summary lead reports live-preview lag; current authored collapsed preview/shared prompt pattern observed | No original trace, measured lag, token or actual UI action test; preference provisional |

UTC windows use run created_at to terminal updated_at (not job runtime); Balance artifact timestamps are creation metadata, not execution time. CI 2312s spans first invalid dispatch to updated scan terminal state, includes wait and legitimate security work; 343 runner-seconds must not be added to elapsed span. CI 27.16% median improvement (15.1% sensitivity excluding slowest host), 5 valid trials per arm. No proof of net ROI; illustrative break-even for excluded runner time alone is ceil(343/22)=16 median-sized jobs, not a payback estimate for full investigation or human effort. Two status-only turns of seven observed GO submissions are a subset of the CI phase, not established avoidable interventions. R3's one execution submission is a useful counterexample, not a matched experimental control.

## Findings and decisions
[FRICTION.json](FRICTION.json) contains eight traceable findings, recurrence/denominator, impact, alternative explanations, smallest option, effort and verification. R2 findings are hypothesis links only, no new source-review claim. Canonical rules already cover most intended behavior; gap is execution and evidence, not need for a parallel framework.

| Priority | Recommendation | Acceptance for future R5 specification |
|---|---|---|
| Required | F04 preserve risk-proportional gates; F08 truthful evidence/status | No mandatory gate loss, no authority violation, explicit limitations |
| High | F01 reduce unnecessary status relays within actual platform boundaries | Count status-only and justified vs avoidable actions; no background or automatic cross-chat claims |
| High | F02 early prerequisite and diminishing-return check | Bound supporting optimization before scaling; stop or defer with evidence |
| High | F03 cheap preflight, targeted repair and exact-evidence reuse | First-pass results, recovery with/without manual/user intervention, same acceptance gates |
| High | F05 single durable checkpoint and local acceptance distinction | Objective/authority/revision/scope/evidence/gate/owner 7/7; restart effort |
| Test | F06 local deployment and working logic reuse | Actual installation, version identity, safe runtime verification; no forced reuse |
| Test/preference | F07 compact reporting/shared prompt and collapsed preview | Visible response volume, real UI latency if measurable, authorization/payload correctness |

Do not conflate status-only turns with avoidable relays; a platform turn ending before a remote job completes may require a later user submission. Avoid repeated polling by presenting terminal-state resume links and doing independent authorized work first. Explicit approval remains mandatory. No new orchestrator, agent topology, permanent service, caching experiment or transcript warehouse. Do not merge R5/R6 into this audit.

## Outcome measurement and limits
Keep R3 provisional future targets (50% fewer avoidable interventions, 25% shorter total cycle, 30% fewer redundant operations, 30% lower nonessential visible response volume), but no measured historical baseline supports a numeric guarantee. Use first real matched tasks to establish baseline and comparison; capture request/verified timestamps, risk, necessary/avoidable human actions, gate outcomes, recovery and checkpoint completeness in existing records. Record visible words only where actual content available; no tokens or latency inferred. If denominator zero or missing, mark N/A/unavailable. Correctness/security/integrity/authorization are guardrails, not tradeable for speed. The six episodes are enough to prioritize bounded R5 design; insufficient to establish population-level effects or validate target percentages. No additional episode required now. Revisit weak findings only if material to a concrete proposed change.

## Acceptance and scope
Six episodes, eight metric dimensions each, eight friction entries; all IDs cross-referenced; primary logs reused and selected actual runs rechecked. Exact candidate content, JSON parsing and relational consistency, authorized four-file diff, immutable archive and application preservation via unchanged tree paths, expected-head publication and post-promotion head checks are required. Documentation-only repository publication, no browser rerun or live content claim. No R5/R6, new infrastructure, container adoption or maintenance implementation.
