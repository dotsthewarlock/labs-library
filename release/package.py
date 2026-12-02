#!/usr/bin/env python3
"""Deterministic, allowlisted unified library release; no writes to repository refs."""
import argparse, hashlib, io, json, pathlib, re, subprocess, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
VERSION = "1.0.0"
ZIP = pathlib.Path("archives/labs-library-v1.0.0.zip")
CHECKSUM = pathlib.Path(str(ZIP) + ".sha256")
MANIFEST = pathlib.Path("MANIFEST.json")
REVISED = {"workflow/README.md", "workflow/LIBRARY-CHARTER.md", "workflow/LABS-PROFILE.md", "workflow/ROADMAP.md"}
P1 = "79f9110569b5a098a223715921138bf0067817d7"
def require(ok, message):
    if not ok:
        raise ValueError(message)
def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])
def digest(data):
    return hashlib.sha256(data).hexdigest()
def json_bytes(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
def safe(name):
    return (isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", name)
            and all(x not in (".", "..") and not x.startswith(".") for x in name.split("/"))
            and not name.endswith(".zip") and name.split("/")[0] not in ("archives", "release", "node_modules"))
def blob(commit, path):
    meta = git("ls-tree", commit, "--", path).decode().splitlines()
    require(len(meta)==1 and meta[0].startswith("100644 blob ") and meta[0].split("\t",1)[1]==path, "Not a regular tracked file: "+path)
    return git("show", commit+":"+path)
def content(commit):
    require(bool(re.fullmatch(r"[a-f0-9]{40}", commit)), "Full source commit SHA required")
    require(git("rev-parse", commit+"^{commit}").decode().strip()==commit, "Invalid source identity")
    paths = json.loads(blob(commit,"release/ALLOWLIST.json"))["paths"]
    require(len(paths)==41 and len(paths)==len(set(paths)) and all(safe(n) for n in paths), "Unsafe or unexpected allowlist")
    # Exact P1 content path set, no hidden/generated files.
    original = set(git("ls-tree","-r","--name-only",P1).decode().splitlines())
    require(set(paths)=={n for n in original if not n.startswith(".")}, "Allowlist differs from P1 content set")
    data = {n:blob(commit,n) for n in sorted(paths)}
    catalog = json.loads(data["CATALOGUE.json"])
    assets = catalog["assets"]
    require(catalog["schema_version"]==1 and catalog["library_version"]==VERSION and len(assets)==7 and len({a["id"] for a in assets})==7,"Catalogue identity")
    for a in assets:
        require(all(a.get(k) for k in ("id","category","version","maturity","source","documentation","interface","environment","adoption","evidence","limitations","provenance")), "Missing catalogue field")
        require(a["maturity"] in ("reference","validated","candidate","ratified","deprecated"),"Maturity")
        require(all(n in data for n in (a["source"],a["documentation"])),"Catalogue paths")
        for n in a["dependencies"]:
            if "/" in n: require(n in data,"Missing dependency "+n)
        require(re.fullmatch(r"[a-f0-9]{40}",a["provenance"]["commit"]),"Provenance commit")
    rows = re.findall(r"^\| (\S+) \| (\S+) \| ([a-f0-9]{40}) \| (\d+) \|$",data["PROVENANCE.md"].decode(),re.M)
    require(len(rows)==28 and len({r[1] for r in rows})==28,"Migration evidence count")
    for source,dest,sha,size in rows:
        require(dest in data,"Missing migration member "+dest)
        original_bytes=blob(P1,dest)
        gh=hashlib.sha1(b"blob "+str(len(original_bytes)).encode()+b"\0"+original_bytes).hexdigest()
        require(gh==sha and len(original_bytes)==int(size),"Historical provenance "+dest)
        if dest not in REVISED: require(data[dest]==original_bytes,"Protected migrated file "+dest)
        else: require(data[dest]!=original_bytes,"Expected reconciliation missing "+dest)
    manifest = dict(schema_version=1,library_version=VERSION,canonical_repository="dotsthewarlock/labs-library",
        package_source_commit=commit,workflow_version="1.3",toolkit_version="1.0",catalogue_schema=1,
        assets=[{k:a[k] for k in ("id","version","maturity","provenance")} for a in assets],
        compatibility={"toolkit":"Python 3.11+, Node 22+, pinned Playwright Chromium; development only","runtime":"Optional browser reference modules; caller owns data and design"},
        limitations=["P2a repository release snapshot; live Pages and canonical transition separately verified","Reference components are not independently ratified","No application refactor or P3-P5 work","No license grant inferred"],
        files=[{"path":n,"sha256":digest(v),"bytes":len(v)} for n,v in data.items()])
    data["MANIFEST.json"]=json_bytes(manifest)
    data["SHA256SUMS"]="".join(digest(v)+"  "+n+"\n" for n,v in sorted(data.items())).encode()
    return data
def generate(source):
    data=content(source)
    stream=io.BytesIO()
    with zipfile.ZipFile(stream,"w",compression=zipfile.ZIP_STORED) as z:
        for n,v in sorted(data.items()):
            info=zipfile.ZipInfo(n,(2026,12,2,0,0,0))
            info.create_system=3
            info.external_attr=0o100644 << 16
            info.compress_type=zipfile.ZIP_STORED
            z.writestr(info,v)
    archive=stream.getvalue()
    check=(digest(archive)+"  "+ZIP.name+"\n").encode()
    return data, {MANIFEST:data["MANIFEST.json"],ZIP:archive,CHECKSUM:check}
def validate_archive(data, archive):
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        names=z.namelist()
        require(len(names)==len(set(names)) and set(names)==set(data),"Archive member set")
        require(z.testzip() is None,"CRC failure")
        require(all(z.read(n)==v for n,v in data.items()),"Source/checksum mismatch")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("command",choices=("build","verify"))
    p.add_argument("--source",required=True)
    p.add_argument("--output",type=pathlib.Path,required=True)
    a=p.parse_args()
    data,files=generate(a.source)
    validate_archive(data,files[ZIP])
    if a.command=="build":
        require(not any((a.output/n).exists() for n in files),"Refuse to overwrite release output")
        for n,v in files.items():
            target=a.output/n
            target.parent.mkdir(parents=True,exist_ok=True)
            with target.open("xb") as out: out.write(v)
    else:
        require(all((a.output/n).read_bytes()==v for n,v in files.items()),"Committed artifact not byte-identical to rebuilt source")
        validate_archive(data,(a.output/ZIP).read_bytes())
    print("PASS",a.command,"catalogue 7; protected migration 24/24; reconciled 4; members",len(data),"bytes",len(files[ZIP]),"SHA256",digest(files[ZIP]))
if __name__=="__main__": main()
