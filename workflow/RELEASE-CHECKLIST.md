# Verification and release reference
Choose mandatory gates and timing during SPEC based on risk. For eligible Quick Deploy, apply [STANDARD.md G1–G7](STANDARD.md#quick-deploy--canonical-contract-v11); Candidate and Delivery items below are evidence categories, not a competing timing contract. Otherwise retain normal pre-release requirements. Record actual environment and evidence; do not mark unperformed tests as passes.

## Before changes
- [ ] Confirm baseline, applicable instructions, approved scope and authority.
- [ ] Identify affected interfaces/data, dependencies and rollback baseline.
- [ ] Define mandatory tests and deployment method; check essential prerequisites cheaply before expensive setup. Bound supporting experiments by expected cycle benefit and stopping condition when relevant.

## Candidate
- [ ] Structural integrity: syntax, imports/exports, references, dependencies.
- [ ] Domain correctness: invariants, calculations, edge cases and regression tests. For reported defects or substantial behavior changes, trace original problem and accepted requirements to implementation and representative outcome evidence; record reproduction limitations and separate synthetic from operational acceptance.
- [ ] Integration: persistence, backup/restore, module/service contracts and error recovery.
- [ ] Actual runtime: smoke tests, real interactions, accessibility/responsive/theme checks as applicable.
- [ ] Affected UX/UI: apply the M3 default or record the explicit override under [STANDARD.md](STANDARD.md#uxui-design-policy). Check applicable semantic colors and hierarchy, typography/spacing, control states/feedback, contrast, accessible names, keyboard focus, touch targets, relevant viewport layouts, theme and reduced-motion behavior. Preserve branding and platform conventions. Match evidence to affected boundaries and risk; no automatic comprehensive visual rerun for unrelated or documentation-only changes. Do not claim unperformed runtime checks passed.
- [ ] Reconcile mandatory scope with actual candidate and evidence before expensive acceptance; identify remaining scope and justify targeted intermediate checks when necessary. Batch preparation outside costly automatic triggers where permitted; verify trigger and enforcement prerequisites, cheap preflight and exact revision before deliberate validation. Use existing eligible validation refs with expected-head protection or supported dispatch; preserve full required checks and record any deferred acceptance gate and evidence-reuse rationale. Never substitute an optional/skip result for required evidence.
- [ ] Scope, privacy and compatibility: no unauthorized data/schema changes, private fixtures or unrelated changes.
- [ ] Recovery: known-good baseline, migration recovery if applicable, coherent versioning.
Reuse exact applicable evidence with locator and rationale; revalidate affected contracts/environment. Mandatory failure or missing mandatory evidence blocks the affected gate; pre-publication requirements block publication and applicable deferred Quick Deploy checks block verified delivery. Optional gaps are disclosed. Documentation-only changes without runtime/build impact require scope/content/consistency checks, not routine browser reruns.

## Delivery
- [ ] Authorized release; protect concurrent changes; verify correct revision.
- [ ] For the two owner-controlled Labs repositories, verify approved procedural enforcement, exact candidate and applicable acceptance evidence, explicit publication authority (may be included in the scoped GO), expected-head protection, rollback and post-promotion verification. Record the lack of server-side protection and any changed enforcement requirements; no implied authorization or bypass of actual rules.
- [ ] Restricted validation CI security: record pinned environment, scoped advisory applicability/residual risk, trusted synthetic inputs, least privilege and no production secrets/data. Block material unresolved exposure or changes beyond the recorded scope; retain container hold. Do not equate passing functional tests or an advisory inventory with vulnerability clearance.
- [ ] Confirm pipeline/publication status and actual artifact availability when possible.
- [ ] Verify intended runtime and operational acceptance separately.
- [ ] Record deviations, failed/not-run checks, limitations and next owner/action in one existing checkpoint (objective, authority, revision/artifact, scope, evidence, gate, owner/action). For local artifacts distinguish versioned delivery, installation and verified runtime.

## Report
Baseline / candidate / release:
Approved scope and actual changes:
Material decisions and deviations:
Tests (passed / failed / not run; evidence and environment):
Data compatibility / recovery:
Publication state and evidence:
Operational acceptance:
Blockers / next action / owner:

Status vocabulary: ASSESSED, PROPOSED, DESIGN ACCEPTED, AUTHORIZED, IMPLEMENTED, VALIDATED (specified tests only), COMMITTED, DEPLOYING, DEPLOYED (publication verified), ACCEPTED (applicable acceptance gates), CHECKPOINT, PAUSED, BLOCKED, CLOSED. No state implies a later state without evidence. A successful build or Git commit is not deployed/accepted. Code rollback does not undo data migration.

## Adaptive response acceptance matrix (v1.3)
Review against STANDARD.md and PROMPTS.md; documentary fixtures do not guarantee model behavior or constitute interactive UI execution.

| Scenario | Expected behavior |
| --- | --- |
| Mature EVAL | SPEC recommended |
| Ready SPEC | GO recommended, explicit scoped authorization |
| Material drift | TRAJ recommended |
| Override review | Other eligible action available, no dispatch on selection |
| Incomplete intervention | Reassessment available, reason optional |
| Missing mandatory evidence | Affected GO unavailable, communication remains possible |
| Attachment selected | Exact prompt copied for manual submission |
| BRANCH/NEW | Manual evidence handoff, no guaranteed isolation |
| Publication pending | Continue authorized execution; one terminal-condition resume action only when external wait prevents continuation; STAT for read-only status request |
| Verified milestone | Roadmap-aligned continuation or closure |
| Conflicting context | Reassess before execution |
| Controls unavailable | Complete copyable fallback |
| Substantive productive response | Actual compact panel plus AI preflight; preselected recommendation, colored EVAL/TRAJ/SPEC and eligible action pills, shared retained context, live collapsed-by-default exact preview and one current payload; demo not substitute |
| Clear authorized low-risk correction | Fast path; affected checks; explicit release authority, not necessarily a separate turn |
| Eligible scoped Quick Deploy GO | Canonical G1–G7 timing; one authorization through verified delivery; operational acceptance separate |
| Quick Deploy critical post-publication failure | Stop affected acceptance; guarded rollback if authorized; verify recovery, no failed-candidate acceptance |
| Publication not authorized or binding safety gate missing | No promotion; preserve candidate and request only necessary authority or resolve blocker |
| Expensive supporting experiment | Cheap prerequisites, expected benefit and stopping condition; defer discretionary work at boundary, preserve mandatory gates |
| Recoverable failure | Targeted correction and retest, applicable passes reused, no routine approval |
| External execution pending | Exact run link, terminal condition and one resume action; no background claim or premature repeat |
| Documentation-only delta | Exact scope/content/consistency; runtime checks only where affected |
| Local artifact delivery | Version/install instructions and actual runtime acceptance separately recorded |

- [ ] Heading, preselected recommendation, colored intent alternatives and clear selection, authority and destination agree; context persists and preview/copy/submission remain identical after selection/context edits and preview toggles. No dispatch/authority from selection/edit/copy.
- [ ] Intervention completion not proof; no silent waiver of mandatory gate.
- [ ] Canonical behavior map unique; active references/version consistent; historical case retained.
- [ ] New archive matches included source byte-for-byte, CRC/SHA-256, extraction/readability and links verified; old archives unchanged.
- [ ] Library release: stable IDs/provenance/maturity, compatibility, allowlist, clean independent adoption, immutable version and current link, actual served bytes; no private data or bundled dependencies. Separate publication and operational acceptance.

- [ ] Action-oriented closure: exact required task and owner, actionable direct link or supported assistance control, sufficient completion evidence, AI next action, contextual functional panel and flexible recovery; no redundant confirmation or unsupported navigation. Distinguish living guidance from immutable release snapshot.
