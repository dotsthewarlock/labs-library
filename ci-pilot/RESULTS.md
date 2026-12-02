# CI efficiency pilot — completed 2026-12-02

## Decision
Recommend a separately authorized, bounded container adoption specification. Five valid trials per arm; all five container trials passed initially, four Ubuntu trials passed initially and one passed targeted retry. Median full job runtime 81s vs 59s (27.16% improvement, exceeding 20% threshold). Reliability-led exception not needed. No production adoption.

Source 5fa2f5455e8b60f8ceae6dac1977b758a2b72b22; protected Labs 9e3d1c4a4a78b920d7e7767b8deffc8cf3f80755; workflow 47215d3ccf74966ed886a925184f29e1e35366bc. Official AMD64 image mcr.microsoft.com/playwright/python@sha256:3de745b23fc4b33fccbcb3f592ee52dd5c80ce79f19f839c825ce23364e403c1, resolved by actual pull. Python 3.12, Node 22, Playwright 1.57.0 and pinned requirements; launch and pip check passed. Digest pin is not a signature or vulnerability assessment.

## Measurements
[Run 46960265205](https://github.com/dotsthewarlock/labs-library/actions/runs/46960265205), original attempt plus targeted recovery job 143755078478, attempt 2. Full job duration = completed_at minus started_at, not queue or end-to-end workflow. Raw API timestamps and step statuses in MEASUREMENTS.json.

| Trial | Ubuntu job seconds | Browser install | Container job seconds | Container initialization |
|---|---:|---:|---:|---:|
| 1 (Ubuntu retry) | 40 | 18 | 61 | 31 |
| 2 | 81 | 53 | 67 | 27 |
| 3 | 366 | 341 | 54 | 28 |
| 4 | 90 | 43 | 54 | 18 |
| 5 | 58 | 27 | 59 | 31 |
| Median | 81 | 43 | 59 | 28 |
| Range | 40–366 | 18–341 | 54–67 | 18–31 |
| Total job seconds | 635 | | 295 | |

Total successful runner job time reduction 340s (53.54%); dominated by one slow Ubuntu run, not a forecast. Excluding slow Ubuntu trial gives median 69.5s and improvement 15.11% (sensitivity only, no exclusion from primary). Queue medians 84s Ubuntu vs 66s container, using job created_at to started_at, affected by independent matrices and retry scheduling. Successful initial image preflight 40s separately; amortized across five container jobs adds 8s/job, illustrative effective median 67s vs 81s (17.28%). Prefer reviewed static digest for routine adoption rather than pulling on separate runner each time. Discovery latency and human time not systematically instrumented; no claims of full elapsed-time savings. Hosted jobs fresh, underlying cache state unknown; no controlled warm-cache comparison. Two separate matrices each max-parallel 2, not global limit 2; scheduler order not controlled. Small sample, not statistical proof of reliability.

## Acceptance and recovery
Successful trials ran the same pinned source and compatibility checkout; library deterministic rebuild, R1 package/schema/offline Chromium, library extracted toolkit and resource navigation/download, compatibility navigation, R2 complete text/source links and responsive keyboard/navigation checks all passed. Recovery job API showed stale step status despite overall success; actual job log confirms archive SHA256 b14c7b45ce052b8316ace6ce2e384ee6c93a0dff5621c1e417b43d88defaf4ae, R1 SHA256 402ebde3ec67dc7f6471f3fc95b7be31df4beaf96794d9ddfac504ee58a8b2b8, compatibility 390/1280 and R2 320/390/1280 PASS. Original Ubuntu trial 1 failed immediate URL/heading assertion in release/check_compat.py; timing sensitivity plausible, not proven root cause. Unchanged test passed retry. Initial failed 79s retained separately. Run 46957602217 malformed generated workflow, zero jobs. Run 46959966293 superseded preflight failures due to Node assertion quoting and container Git safe-directory ownership, 264 job-seconds including image resolution. Combined excluded execution 343s; no inference of environment reliability from configuration defects. Retry requested only for failed job; successful jobs reused. Initial pass rates 4/5 vs 5/5. 

## Portable guidance
Use official version-matched Playwright Python Noble image pinned by reviewed digest, with explicit Python/Node version setup and assertions, pinned Python requirements and pip check, actual browser launch. Keep read-only token, persist-credentials false, trust only exact ephemeral checkout paths, never safe.directory wildcard. No privileged container options; official image default execution context and browser sandbox/security posture require review before adoption; limit to trusted code, no untrusted browsing or secrets. Review image vulnerabilities and action versions separately (runner warned Node 20 action runtime deprecated). Preserve full history where package contracts need it, exact compatibility revision, existing acceptance and artifact checks. Do not install browsers or apt dependencies in normal container jobs. Keep deterministic cheap checks ahead of browser tests where practical. Container startup necessarily precedes them; do not split jobs without evidence.

Python install only a few seconds; defer cache experiment unless dependency growth warrants it; use OS/runtime/requirements hash keyed pip cache, not browser cache, measure separately. Cancel only superseded disposable branch runs with workflow+branch scoped concurrency; never cancel release-critical validation implicitly. Separate action version/security maintenance and retrying navigation assertions (expect URL and visible heading, same assertions, bounded timeout) from environment rollout. No changes to application or canonical validators during pilot. Rollback by retaining previous host workflow, with same test gates; revert authorized workflow-only adoption if performance, parity or security regress. Retain pinned source and release protections. Adoption requires separate SPEC/GO and final security review; no production changes now.

Production heads independently verified identical to authorized baselines before persistence. Results-only commit uses [skip ci] to prevent redundant push workflow. Raw measurements retain original failure and superseded runs.
