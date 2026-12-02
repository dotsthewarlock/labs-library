# Unified release engineering
Development-only. P2a uses Python 3.12 standard library and deterministic ZIP_STORED (no compression-version variability), sorted ASCII relative member names, fixed timestamp/mode, no extra fields. The 41 explicit content paths plus generated MANIFEST.json and SHA256SUMS form 43 members. Release tools/site/CI/Git metadata and prior archives are not included. No installed dependencies or private data.

From repository root, with full Git history:
    python release/package.py build --source FULL_PACKAGE_SOURCE_SHA --output /tmp/library-release
    python release/package.py verify --source FULL_PACKAGE_SOURCE_SHA --output /tmp/library-release

The manifest identifies source commit, versions, asset maturity/provenance, compatibility, and each content blob SHA-256. Build writes MANIFEST.json, archives/labs-library-v1.0.0.zip and .zip.sha256 under output; refuses to replace existing output files. Verification regenerates expected bytes from that commit, checks CRC, exact members, manifest, SHA256SUMS and external ZIP checksum. For an extracted package verify SHA256SUMS with sha256sum -c SHA256SUMS or equivalent; validate the toolkit from extracted root with python tools/toolkit.py validate example --root tools after installing pinned dependencies. The Decathlon profile needs the original Labs checkout.

CI builds the source snapshot first, then verifies the exact committed release in a second candidate run, including clean extraction, actual Chromium toolkit and local resource page navigation/download. Source-stage CI may emit base64 chunks of the already-public allowlisted archive to transport bytes through a connector with no direct binary download. No credentials included. Final candidate has no transport dump. No auto-deploy or write permissions. Published archive never overwritten; correction requires a new release version. P2b Pages configuration/verification and P2c cutover are separate.

## Post-release living guidance
P2c intentionally changes only the Markdown paths listed in PROVENANCE.md under the living guidance delta; v1.0.0 verification always uses its immutable package-source commit, not living docs. Candidate CI verifies committed archive and all non-delta source files, exact delta allowlist, compatibility navigation and extracted toolkit. No archive regeneration or replacement is published. Subsequent releases require separate authorization and a new version.
