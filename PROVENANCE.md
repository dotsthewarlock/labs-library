# P1 provenance
Allowlisted migration from [Labs 960268338232e6f37ef481fcbbdc1d81b35125d7](https://github.com/dotsthewarlock/labs/tree/960268338232e6f37ef481fcbbdc1d81b35125d7). The table below is the immutable historical P1 migration contract (Git blob SHA, not SHA-256). Source public; no explicit license granted in this milestone. Any new rights/redistribution decisions require user direction. Historical workflow/Toolkit ZIPs stay in Labs, no unified package or Pages in P1. Copied workflow ROADMAP/README/CHARTER describe P0 snapshot; living status is [Labs roadmap](https://github.com/dotsthewarlock/labs/blob/main/workflow/ROADMAP.md). Original toolkit Decathlon profile is a reference requiring Labs checkout. New root docs and CI are library-specific; they do not change copied assets.

P0 Pages: https://github.com/dotsthewarlock/labs/actions/runs/46923231533; user supplied downloaded ZIP verified in current environment, 46,276 bytes, SHA-256 442715f6f1681da8e6d19e4d312339aaa0a72b06614283c354a97ab8467060a1, 13 members, CRC and 12 checksums passed. Download origin user-reported, live resource page not independently inspected.

| Source | Destination | Git blob SHA | Bytes |
| --- | --- | --- | --- |
| shared/m3.css | design/m3.css | 5f2ee19cedb7554a4b9764be2a6f52bdf80f7acf | 7203 |
| shared/storage.js | components/storage.js | b3242e391efffcd608db3d5ae8d19088da3c1b13 | 967 |
| shared/ui.js | components/ui.js | 5220b8f6fdb38648aad972d1304a306b3ed6ba46 | 4114 |
| tools/ADOPTION.md | tools/ADOPTION.md | 41f9eaee409970442f8e1b04f1776b80bb821373 | 2101 |
| tools/CI-EXAMPLE.yml | tools/CI-EXAMPLE.yml | addc6ea74c7ab93e55b5f751329cf1632fa23d71 | 1908 |
| tools/README.md | tools/README.md | dd92a77556451f241b189dc9ae09eaf1e91c59b7 | 2680 |
| tools/VERSION | tools/VERSION | d3827e75a5cadb9fe4a27e1cb9b6d192e7323120 | 4 |
| tools/example/app.js | tools/example/app.js | f6cc9b443087bbde75eb1fbd956c197e49e65161 | 210 |
| tools/example/index.html | tools/example/index.html | 43e4c85359c8cbd4da819f9083cbae12ee1b419f | 326 |
| tools/example/tests.html | tools/example/tests.html | 010aca7ade546923efec5f4af470fb0f8d5ea74b | 186 |
| tools/example/tests.js | tools/example/tests.js | 4e280437cfdcf5b5b68003089467ea751ce28226 | 95 |
| tools/profiles/decathlon.json | tools/profiles/decathlon.json | 6da5e4070c25d7ef4272d703ad342f6ece3336a1 | 193 |
| tools/profiles/example.json | tools/profiles/example.json | 7046a979b48fb636531545bed47c36c05dc976d8 | 170 |
| tools/requirements.txt | tools/requirements.txt | 6c6e2cff89220c7e5b0502e39b0742962f2e5910 | 74 |
| tools/smoke.py | tools/smoke.py | 70d98ac14126bff54ffd044bc36f5f33ff5d05dd | 8125 |
| tools/toolkit.py | tools/toolkit.py | d82ba63c0a649dfd54fecbfef1e1fda106c8a192 | 6685 |
| workflow/CHANGELOG.md | workflow/CHANGELOG.md | d4836d19e91bd7471e06f1e7db7e1d38da49c5dc | 768 |
| workflow/DECATHLON-CASE.md | workflow/DECATHLON-CASE.md | b98da3b9c8c690a50eb8ea4b9ad1f9b45e296f78 | 2827 |
| workflow/GPT-INSTRUCTIONS.md | workflow/GPT-INSTRUCTIONS.md | cd7103cdfde32d97e05613dd532837a238d18ac5 | 4634 |
| workflow/LABS-PROFILE.md | workflow/LABS-PROFILE.md | 5c5416e78a409ad02784fcd28dc424641c4edc9f | 2654 |
| workflow/LIBRARY-CHARTER.md | workflow/LIBRARY-CHARTER.md | 12e2a2ac06fd841956495d5a87e1b12496216fac | 3684 |
| workflow/PROJECT-PROFILE.md | workflow/PROJECT-PROFILE.md | fc14b4dac5262c0bb5588f684ffb1469bc671abe | 1715 |
| workflow/PROMPTS.md | workflow/PROMPTS.md | 4de3ecd3fbf1dd331206953b5830dda8023042a8 | 4671 |
| workflow/README.md | workflow/README.md | 5b042613d73f5155595486809a0a78524a74966c | 962 |
| workflow/RELEASE-CHECKLIST.md | workflow/RELEASE-CHECKLIST.md | 49fd926fe98344047da4587594be3995411b919a | 3880 |
| workflow/REVIEW.md | workflow/REVIEW.md | ad3c31174e65204c75dca4bb96d35fe069f4d48a | 2466 |
| workflow/ROADMAP.md | workflow/ROADMAP.md | 295d13ef187654b9003bfedb5cc40129ed182d16 | 3185 |
| workflow/STANDARD.md | workflow/STANDARD.md | da0f1d1da7cbdc4d717982f6c2e247c95634f02c | 12492 |

## P2a documentation reconciliation
P1 verified foundation: https://github.com/dotsthewarlock/labs-library/tree/79f9110569b5a098a223715921138bf0067817d7; CI 46926055264 succeeded. The four migrated documents below are intentionally revised for P2a; their original P1 blob IDs remain in the table above. The remaining 24 migrated files, including all toolkit files, runtime reference JS/CSS, Workflow STANDARD/GPT instructions and the historical case, retain exact P1 bytes. Root release/onboarding documents and catalogue are library-specific. Current release bytes and source commit are recorded in MANIFEST.json and SHA256SUMS, not in this historical migration table.
- workflow/README.md
- workflow/LIBRARY-CHARTER.md
- workflow/LABS-PROFILE.md
- workflow/ROADMAP.md
Published canonical ownership is not transferred in P2a. No changes to existing Labs or historical standalone archives. No new license is granted.

## P2c living guidance delta
The v1.0.0 manifest and archive identify immutable package-source 9c54ff5c9417683a7a0fae853b8066c4d6378bf1 and release 2423cf26fbc842e2666c47fcc01fc0b242e2caf5. P2b verified Pages run 46927869564 and user-reported live download, with independently verified ZIP checksum b14c7b45ce052b8316ace6ce2e384ee6c93a0dff5621c1e417b43d88defaf4ae. The following allowlisted Markdown paths intentionally differ from the v1.0.0 package-source in P2c; original hashes remain in MANIFEST.json and P1 table. All other packaged source files, toolkit, runtime reference components and archives remain unchanged. Site/validation CI are living repository infrastructure outside the package. No new archive or license.
- AGENTS.md
- CHANGELOG.md
- PROVENANCE.md
- README.md
- workflow/GPT-INSTRUCTIONS.md
- workflow/LABS-PROFILE.md
- workflow/LIBRARY-CHARTER.md
- workflow/PROMPTS.md
- workflow/README.md
- workflow/RELEASE-CHECKLIST.md
- workflow/ROADMAP.md
- workflow/STANDARD.md

## Diagnostic foundation v0.1.0 validated source release
Reference extraction/adaptation from owner-controlled Labs `399943ce40fa0aea84b1852ceb369d54504d8ff0:nexus-capture-lab/index.html`; Nexus `7038f11fd6fae9cb06cce341106b05119b104692:scripts/capture_history.py` is a contract reference, not a Python port. New code and synthetic fixtures; no private data or third-party source copied. No license grant inferred. CATALOGUE.json is one additional authorized living delta; MANIFEST.json and archive retain original source identity. See components/diagnostics/README.md and CHECKPOINT.md. Existing storage/UI unchanged. Current GiftCash/userscript compatibility unverified.

Technical evidence: exact candidate `53df9343ed4ed508244a334ddcc132628a17ba18`, [run 47127741062](https://github.com/dotsthewarlock/labs-library/actions/runs/47127741062). Release successors change only living documentation and catalogue maturity/evidence; runtime, tests, executed workflow and archive bytes are unchanged. Publication authorization does not grant downstream adoption or a new archive.
