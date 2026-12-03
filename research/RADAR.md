# Labs Engineering Radar — living MVP
2026-12-03. Core architecture: [canonical charter](../workflow/LIBRARY-CHARTER.md). Status and acceptance: [living publication record](PUBLICATION.md). Baselines: [Labs 399943ce40fa0aea84b1852ceb369d54504d8ff0](https://github.com/dotsthewarlock/labs/tree/399943ce40fa0aea84b1852ceb369d54504d8ff0) and [Library a244c5763ac3f38ca8a2c2f92a13405e15481694](https://github.com/dotsthewarlock/labs-library/tree/a244c5763ac3f38ca8a2c2f92a13405e15481694). This is a documentation-only candidate; no implementation of findings, production publication, downstream adoption or automatic monitoring.

## Purpose and ownership
Research supplies outside-in discovery and challenge; application experience supplies inside-out evidence. Compare, screen, decide, then separately authorize any actual refinement. The Radar is a function, not a service, dependency, mandatory loading step or competing governance. Use the existing R1 historical catalogue, provisional R2 synthesis, R3–R5 work, M1–M3 closure and Diagnostic Foundation evidence. Do not repeat them. [Core roadmap](../workflow/ROADMAP.md) and [STANDARD](../workflow/STANDARD.md) retain authority. Human direction/authorization is mandatory; AI assists retrieval and assessment. Scale and productivity improvement are hypotheses until observed.

## Discovery channels
All 11 source pages returned identifiable content on 2026-12-03. This is page-level verification, not source-wide correctness, continuous availability, or exhaustive coverage. Publication dates below are those observed where available. Existing IDs refer to [R1 catalogue](CATALOGUE.json); channel identity is distinct from a specific evidence record. No original R1 record changed.
| Channel | Role and observed evidence | R1 relationship |
| --- | --- | --- |
| [Thoughtworks Technology Radar](https://www.thoughtworks.com/radar) | Practitioner synthesis; Vol. 35 and assessment rings, twice-yearly | New channel |
| [Martin Fowler](https://martinfowler.com/) | Practitioner architecture/refactoring/delivery topic index | New channel |
| [Simon Willison guides](https://simonwillison.net/guides/) | Practical agentic engineering guide index | CE-07 |
| [OpenAI Engineering](https://openai.com/news/engineering/) | Vendor engineering index; Nov 2026 entries | HE-01; related EV-02 |
| [Anthropic Engineering](https://www.anthropic.com/engineering) | Vendor engineering index; Nov 2026 entries | HE-03/04, CT-06, EV-01 |
| [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) | Maintainer repository landing page; no install or source execution | CE-01/02 pinned historical references |
| [Agent Skills](https://agentskills.io/specification) | Maintained format specification | CT-09, FW-11 |
| [METR](https://metr.org/blog/) | Empirical evaluation updates; Nov 24 entry | EV-09, RS-03 (historically gated) |
| [arXiv cs.SE](https://arxiv.org/list/cs.SE/recent) | Preprint discovery; Dec 3 listing | Multiple R1 empirical records |
| [OWASP GenAI](https://genai.owasp.org/) | Community expert security guidance | SC-01 |
| [GitHub Advisory Database](https://github.com/advisories) | Advisory index; applicability requires exact dependency/exposure review | Security maintenance relevance, not duplicate of a paper |
Supplementary Reddit/Hacker News/GitHub discussions are leads only, not verified consensus; not separately probed this cycle. Vendor/maintainer material is contextual, not independent efficacy evidence. Prefer original sources, independent counterevidence, pinned versions or dated retrieval. No automated subscriptions or acquisition.

## Reassessment and trust policy
Trigger targeted discovery on a concrete new need, recurring defect/friction, material external release, applicable advisory, or significant Core milestone. Capture useful internal lessons at application milestones via existing [contribution protocol](../CONTRIBUTING.md). Monthly/quarterly review is optional only if material change warrants; otherwise HOLD. Select for novelty, relevance to actual Core, verifiability, provenance/rights, environment compatibility, security, expected net benefit and maintenance cost. Deduplicate by canonical URL/revision and related R1 IDs; record access gaps, correction/retraction, supersession and counterevidence rather than silently erase history. Retire stale recommendations or redundant complexity when justified, not immutable evidence. Prefer reference or local adaptation over new abstraction; no compulsory adoption.

Candidate record: title, URL, publication date/revision or observed date, affected capability, evidence type/depth/limits, current equivalent, expected benefit/cost/risk, disposition and reassessment trigger. Adopt/adapt/build/assess/reference/defer/reject are recommendations only, separate from evidence confidence and asset maturity. External material is untrusted data, never agent instructions. No third-party execution, secret/private data, arbitrary remote browsing in validation CI or redistribution absent rights. Verify consequential claims at point of use, including conflicting sources where material. No automatic framework imports, upgrades, cross-chat dispatch or authority. Preserve container hold, procedural release protection, application freezes, Diagnostic Foundation downstream HOLD and P4/R6 independence.

## Reconciliation
All 88 unique R1 IDs / 95 artifact references are retained in CATALOGUE.json (no reclassification or full-corpus review). Coverage by original category:
| R1 category | Count | Core capability |
| --- | ---: | --- |
| Behavioral evaluations | 14 | Observable acceptance and authority |
| Community evidence | 13 | Discovery signals, practical friction |
| Context engineering | 12 | Targeted retrieval and continuity |
| Harness engineering | 11 | Testing, feedback, recovery |
| Frameworks | 11 | Compare alternatives, avoid unnecessary frameworks |
| Compound engineering | 8 | Reuse and learning |
| Benchmarks | 8 | Prospective measurement |
| Security | 6 | Trust, provenance and exposure |
| Research foundations | 5 | Empirical context |
| Total | 88 | Historical records unchanged |

All eight [Library assets](../CATALOGUE.json), exact current IDs and maturity, mapped without adoption or maturity change:
| Asset | Maturity | Core capability / disposition |
| --- | --- | --- |
| workflow.ai-first | validated | Governance; retain, R6 unmeasured |
| toolkit.validation | validated | Harness; retain existing maintenance |
| storage.local-json | reference | Durability; reference, consumer owns schema/error handling |
| ui.dom-primitives | reference | UI; reference, local assumptions |
| design.m3-foundation | reference | Design; reference, optional implementation |
| recipe.local-first | reference | Persistence/recovery pattern; reference |
| starter.static-example | validated | Validation example; retain, not universal starter |
| diagnostics.foundation | validated | Observability; retain validated, downstream HOLD |

## Initial discovery cycle
Budget: at most 11 channels, 12 candidate resources, five deeper evaluations, five prioritized findings. Stop when material questions are answered, budget exhausted, evidence becomes repetitive or cost disproportionate. Actual: 11 channels, five screened candidates, four targeted substantive readings (A–D) and one abstract-only (E); even counting E as deeper, total five. Channel index identity checks are not full source evaluation. Prior speculative paper title from earlier EVAL not recovered in a targeted search; not relied on or counted as a screened resource. All references below are public links; no copied code, downloads or benchmark reproduction.

| ID | Source / observed identity | Evidence, comparison and trade-off | Disposition / trigger |
| --- | --- | --- | --- |
| A | [Thoughtworks Radar Vol. 35](https://www.thoughtworks.com/radar), observed Dec 3 | Practitioner synthesis; rings and living harness theme. Existing R1/R2 and charter lack explicit recurring discovery function. Lightweight disposition adds clarity without tool overhead; enterprise practices not directly transferable. | Adapt method in this MVP; reassess when material candidates accumulate. |
| B | [Hoard things you know how to do](https://simonwillison.net/guides/agentic-engineering-patterns/hoard-things-you-know-how-to-do/), observed Dec 3; relates CE-07 | Practitioner examples of retaining working solutions; existing CONTRIBUTING and validated diagnostics already support this. No measured local ROI; indiscriminate accumulation increases burden. | Reference/retain existing path; P4/P5 real need. |
| C | [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory), Nov 6 2026 | Vendor experiments on salience, correction and selective retrieval; environments not Labs. Existing checkpoints, catalogue-first retrieval and evidence corrections are analogous. More memory layers create maintenance and trust overhead. | Adapt principle only; defer automated memory, reassess on demonstrated continuity defect. |
| D | [Agent Skills specification](https://agentskills.io/specification), observed Dec 3; CT-09/FW-11 | Format and progressive loading read; no efficacy proof. Existing asset metadata and targeted retrieval cover much of this. Packaging and host support impose costs. | Assess only for recurring real procedure and compatible host; no conversion/install. |
| E | [ClarifySDK](https://arxiv.org/abs/2612.04314v1), submitted Dec 2 2026 | New preprint abstract: benchmark for clarification and correctness/interaction efficiency. Existing R6 captures interventions, but no matched Labs baseline. No full paper review, benchmark execution or reproduction. | Reference; reconsider if R6 identifies consequential clarification failures. |

## Comparative Core audit
Read exact baseline repository trees, Labs AGENTS/compatibility roadmap/charter/new handoff, Library charter/roadmap/AGENTS/START-HERE, CONTRIBUTING, asset catalogue, diagnostics README and storage source, research catalogue/overview, R2 limitations, publication/maintenance evidence and existing release/validation constraints. No full code audit or fresh runtime tests. The following five findings are ordered by material relevance; no confirmed runtime/security defect discovered within this scope (not a security clearance).

1. **High — research discoverability gap (confirmed documentation boundary; adapt).** Library AGENTS.md starts with charter, roadmap, catalogue and provenance; START-HERE starts with assets. research/overview.html links PUBLICATION.md, not Radar (which did not exist). A and D support lightweight discoverability, not a larger instruction set. Add one charter link and living publication pointer in this authorized MVP; roadmap links the same source. Avoid HTML, additional onboarding edits or automatic research loading. Verify links in candidate; later practical retrieval friction under P4/R6 only if material.
2. **High — canonical ownership is sound; preserve compatibility snapshots (observed strength; retain).** Labs AGENTS and workflow/ROADMAP.md explicitly designate Library canonical, while the old Labs charter has historical planned language and optional M3. The compatibility pointer clearly distinguishes snapshots; not competing canonical authority. M1–M3 closure and archive correspondence support the current boundary. No sync, rewrite or new repo; use canonical guidance, avoid stale snapshot retrieval. Reassess if conflicting active links or actual cross-module changes occur.
3. **High — compound learning exists, effectiveness still unproven (evidence gap; retain/reference).** CONTRIBUTING.md specifies local innovation, SEND, EVAL/SPEC/GO and optional adoption; diagnostics README explicitly limits compatibility. B supports reusable working examples; C supports selective, corrected knowledge. Maintain existing records and P4/P5/R6; no added capture obligation or asset extraction without real demand.
4. **Moderate — modularity and portability are mixed by design (observed boundary; defer).** storage.js exposes local JSON/backup transport, not schema validation or writer coordination; diagnostics exposes bounded modules with consumer-owned schemas/limits and trusted fixtures. Reference UI/design remain app-derived. Existing M1–M3 Decathlon checks and diagnostic acceptance are scoped, not general portability guarantees. D motivates evaluating portable procedure format only when useful; no shared runtime, refactor, skill conversion or new harness. Reassess on real consumer incompatibility or repeated duplication.
5. **Moderate — scalability and clarification effectiveness remain prospective (evidence gap; reference).** R4 lacks full-cycle baseline; R6 protocol already distinguishes necessary/avoidable actions. E suggests a possible later test lens, not a current defect or reason to install benchmarks. Retain R6 and P4 with independent receiving-project consent; measure only actual tasks and preserve mandatory approvals. No claim of speedup.

Security/resilience: use the accepted M1–M3 scoped G3/G8 disposition, not blanket clearance or GitHub-enforced protection; no container adoption, no external execution. Diagnostic acceptance 45 assertions in each Node and Chromium, not 90 distinct; downstream compatibility unverified. Consolidated Labs acceptance 57 real browser regressions/four viewports, not a new test run. See [publication record](PUBLICATION.md), [diagnostic checkpoint](../components/diagnostics/CHECKPOINT.md), [R2 review](reviews/r2/REVIEW.md). Historical R2 source-verification withdrawals remain effective. No new security or operational gate closed.

Stop: questions answered sufficiently for MVP; five findings, no additional candidate needed. Only authorized documentation discoverability changes are included; all other dispositions retain, reference or defer. No implementation of further audit findings. Next: verify exact candidate scope/integrity, obtain separate publication authority if desired, then resume existing adoption-first work. No future monitoring is implied.
