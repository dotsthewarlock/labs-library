"""Deterministic explicit-allowlist research package; no network."""
import hashlib, json, pathlib, subprocess, sys, zipfile, io
root=pathlib.Path(__file__).resolve().parents[1]
names=["README.md","ROADMAP.md","VERSION","CHANGELOG.md","CATALOGUE.json","index.html","discovery/transfer-inventory.json","discovery/OBSERVATIONS.json","discovery/README.md","reports/ACQUISITION.md","schemas/catalogue.schema.json","validation/build.py","validation/collect.py","validation/package.py","validation/browser.py","sources/ATTRIBUTION.md","sources/PROVENANCE.json","sources/CT-02-v3.pdf","sources/CT-03-2607.27250v1.pdf","sources/EV-10-2602.12670v4.pdf","sources/HE-08-2609.32459v1.pdf","sources/EV-10-source-subset.zip"]
def sha(b):return hashlib.sha256(b).hexdigest()
def make(source):
    assert len(source)==40 and all(c in "0123456789abcdef" for c in source)
    d={n:subprocess.check_output(["git","show",source+":research/"+n],cwd=root.parent) for n in names}
    assert all((root/n).read_bytes()==b for n,b in d.items())
    manifest={"version":"1.0.0","package_source_commit":source,"files":[{"path":n,"bytes":len(b),"sha256":sha(b)} for n,b in sorted(d.items())]}
    d["MANIFEST.json"]=(json.dumps(manifest,indent=2)+"\n").encode()
    d["SHA256SUMS"]="".join(sha(b)+"  "+n+"\n" for n,b in sorted(d.items())).encode()
    out=io.BytesIO()
    with zipfile.ZipFile(out,"w",compression=zipfile.ZIP_STORED) as z:
        for n,b in sorted(d.items()):
            i=zipfile.ZipInfo("research/"+n,(2026,12,2,0,0,0));i.external_attr=0o100644<<16;z.writestr(i,b)
    data=out.getvalue()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        assert z.testzip() is None and all(z.read("research/"+n)==b for n,b in d.items())
    assert len(data)<=10*1024*1024
    return data,d
archive=root/"archives/labs-research-catalogue-v1.0.0.zip"; checksum=archive.with_suffix(".zip.sha256")
if sys.argv[1]=="build":
    data,d=make(sys.argv[2]);assert data==make(sys.argv[2])[0]
    assert not archive.exists();archive.parent.mkdir(exist_ok=True)
    archive.write_bytes(data);checksum.write_text(sha(data)+"  "+archive.name+"\n")
    for n in ("MANIFEST.json","SHA256SUMS"):(root/n).write_bytes(d[n])
else:
    source=json.loads((root/"MANIFEST.json").read_text())["package_source_commit"]
    data,d=make(source);assert data==make(source)[0] and data==archive.read_bytes()
    assert checksum.read_text()==sha(data)+"  "+archive.name+"\n"
    for n in ("MANIFEST.json","SHA256SUMS"):assert (root/n).read_bytes()==d[n]
    assert sum(p.stat().st_size for p in root.rglob("*") if p.is_file())<=50*1024*1024
    assert all(p.stat().st_size<=10*1024*1024 for p in root.rglob("*") if p.is_file())
    c=json.loads((root/"CATALOGUE.json").read_text()); inv=json.loads((root/"discovery/transfer-inventory.json").read_text())
    assert len(c["records"])==88 and len({r["id"] for r in c["records"]})==88 and sum(len(r["artifacts"]) for r in c["records"])==95
    original={r["id"]:[a["url"] for a in r["artifacts"]] for r in inv["records"]}
    assert original=={r["id"]:[a["original_url"] for a in r["artifacts"]] for r in c["records"]}
    for r in c["records"]:
        assert set(r["related_ids"])<=set(original)
        for a in r["artifacts"]:
            if a["status"]=="acquired_public":
                p=root/a["archive_path"]; assert p.is_file() and sha(p.read_bytes())==a["sha256"] and p.stat().st_size==a["bytes"] and a["license"] and a["review"]
            else:assert a["archive_path"] is None and a["sha256"] is None and a["bytes"] is None
    assert c["artifact_counts"]["acquired_public"]==5
    assert all(r.get("discovered_at")=="2026-12-02" and all(a.get("discovered_at")=="2026-12-02" for a in r["artifacts"]) for r in c["records"])
    from collections import Counter
    assert dict(Counter(r["acquisition_status"] for r in c["records"]))==c["record_counts"]
    assert dict(Counter(a["status"] for r in c["records"] for a in r["artifacts"]))==c["artifact_counts"]
    assert len({a["sha256"] for r in c["records"] for a in r["artifacts"] if a["sha256"]})==5
    assert all(a["status"]!="not_attempted" for r in c["records"] for a in r["artifacts"])
    assert subprocess.check_output(["git","diff","--name-only","f759feb852a4b98ead09f9bf1665a8304c0239fe","HEAD"],cwd=root.parent).decode()
print("PASS deterministic archive",len(data),sha(data),len(d),"members")
