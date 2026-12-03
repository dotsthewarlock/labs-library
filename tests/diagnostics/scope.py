"""Cheap exact candidate scope and living catalogue checks."""
import json,pathlib,subprocess
base="cc159a71d5c28f4037f8d4fe9f40e406e8860a3f"
expected={"CATALOGUE.json","CHANGELOG.md","PROVENANCE.md",".github/workflows/library-validation.yml",
"components/diagnostics/validation.js","components/diagnostics/ingestion.js","components/diagnostics/statistics.js","components/diagnostics/export.js",
"components/diagnostics/README.md","components/diagnostics/CHECKPOINT.md","tests/diagnostics/fixtures.js","tests/diagnostics/index.html","tests/diagnostics/browser.js","tests/diagnostics/browser.py","tests/diagnostics/scope.py"}
changed=set(subprocess.check_output(["git","diff","--name-only",base,"HEAD"],text=True).splitlines())
# Exact first candidate gate. Later branches retain catalogue validation but require their own scope checks.
branch=subprocess.check_output(["git","rev-parse","--abbrev-ref","HEAD"],text=True).strip()
import os
if os.environ.get("GITHUB_REF_NAME",branch)=="library-diagnostic-foundation-v0.1.0":
    assert changed==expected,(changed,expected)
before=json.loads(subprocess.check_output(["git","show",base+":CATALOGUE.json"]))
after=json.load(open("CATALOGUE.json"))
assert after["assets"][:len(before["assets"])]==before["assets"]
assert len({a["id"] for a in after["assets"]})==len(after["assets"])
for a in after["assets"]:
    assert pathlib.Path(a["source"]).is_file() and pathlib.Path(a["documentation"]).is_file()
    for d in a["dependencies"]:
        if "/" in d: assert pathlib.Path(d).is_file(),d
assert after["assets"][-1]["id"]=="diagnostics.foundation"
print("PASS diagnostic candidate scope and additive catalogue",len(changed))
