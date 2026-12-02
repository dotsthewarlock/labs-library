"""Compile only independently reviewed existing artifact bytes. No source requests or third-party execution."""
import collections as C, hashlib, html, json, pathlib, re, sys, urllib.parse, zipfile
root=pathlib.Path(__file__).resolve().parents[1]
def read(p):return json.loads(p.read_text(encoding="utf-8"))
def write(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def sha(b):return hashlib.sha256(b).hexdigest()
proof=pathlib.Path(sys.argv[1]); collection=pathlib.Path(sys.argv[2])
assert sha(proof.read_bytes())=="a53175ebe1477a619a8cd27d4a6d5ea350d021cd48698deebb61b0de8e7aa257"
assert sha(collection.read_bytes())=="904af18db2b79d2ed87082e8d862fe5877b931ac33a732e5e57a2871c34d740e"
pz,cz=zipfile.ZipFile(proof),zipfile.ZipFile(collection)
for z,expected in [(pz,{"CT-02-v3.pdf","PROVENANCE.json","SHA256SUMS","EV-10-source-subset.zip"}),(cz,{"ACQUISITION.json","OBSERVATIONS.json","SHA256SUMS","CT-03-2607.27250v1.pdf","EV-10-2602.12670v4.pdf","HE-08-2609.32459v1.pdf"})]:
    assert set(z.namelist())==expected and len(z.namelist())==len(expected)
    assert z.testzip() is None
    for line in z.read("SHA256SUMS").decode().splitlines():
        digest,name=line.split("  ",1);assert name in expected and sha(z.read(name))==digest
inventory=read(root/"discovery/transfer-inventory.json")
observations=json.loads(cz.read("OBSERVATIONS.json"))
lookup={(a["id"],a["artifact_index"]):a for a in observations}
assert len(lookup)==95 and len(inventory["records"])==88
# Alternative checks performed after runner results. Record evidence without pretending original HTTP probe succeeded.
extra={
("CE-02",0):{"title":"Compound Engineering Strategy","method":"GitHub pinned file read","reference":"https://github.com/EveryInc/compound-engineering-plugin/blob/2346bcd68bb2958fc6404e894ecf1f98ceb44e45/STRATEGY.md","revision":"2346bcd68bb2958fc6404e894ecf1f98ceb44e45","blob":"df6a609d72f1bfd6fdd74f82a91baee6c20175dc"},
("EV-05",0):{"title":"Evaluate Coding Agents","method":"GitHub file read at main","reference":"https://github.com/promptfoo/promptfoo/blob/main/site/docs/guides/evaluate-coding-agents.md","blob":"aa990e63871ef005df72efb9a9e0dbcb75303aa9"},
("CT-05",0):{"title":"Repository map","method":"GitHub file read at main","reference":"https://github.com/Aider-AI/aider/blob/main/aider/website/docs/repomap.md","blob":"900c31f1a369c2a2e88a08442699af62603a963e"},
("HE-05",0):{"title":"Rebuilding the global town square from scratch","authors":["Yagiz Nizipli"],"date":"2026-11-04","method":"Publisher indexed primary article","reference":"https://blog.x.com/en/engineering/rebuilding-the-global-town-square-from-scratch"},
("RS-01",0):{"title":"From Code Completion to Agentic Development: A Survey of AI Coding Agents, Ecosystems, and Evolving Software Engineering Practice","authors":["Yanshu Wang et al."],"date":"2026-11-13","method":"Publisher indexed article","reference":"https://link.springer.com/article/10.1007/s41019-026-00371-9"},
("CT-12",0):{"title":"Benchmarking Long-Horizon Agent Context Compaction with CompactionBench","authors":["Banruo Liu","Haoran Qiu","Inigo Goiri","Jingran Zhou","Rodrigo Fonseca","Ricardo Bianchini","Fan Lai","Esha Choukse"],"method":"Publisher PDF page 1 metadata","reference":"https://www.microsoft.com/en-us/research/wp-content/uploads/2026/10/CompactionBench_preprint.pdf"},
}
related={"CE-02":["CE-01"],"EV-04":["FW-10"],"EV-05":["EV-08"],"CT-05":["FW-05"],"FW-11":["CT-09"],"EV-10":["EV-11","EV-12","EV-13"],"CM-12":["EV-10"]}
# Exact copies, independent byte and identity checks conducted before staging.
sources={
("CT-02",0):(pz,"CT-02-v3.pdf","e945b406632dcd8246563e5a3fca907534551732a6e49cad165c7690cde3f4ae","2602.11988v3",24,"CC BY 4.0","https://creativecommons.org/licenses/by/4.0/",46934536307,15634752683),
("CT-03",0):(cz,"CT-03-2607.27250v1.pdf","fcf153dbd49b7faea48e9c0a83697942b1e5ecde89524421cf3b7a963fa57967","2607.27250v1",11,"CC BY 4.0","https://creativecommons.org/licenses/by/4.0/",46935886753,15637467159),
("EV-10",1):(cz,"EV-10-2602.12670v4.pdf","e987ebc3f0084a1ffc8acbca58259e33120b95fcef3876abfad060e169cf210b","2602.12670v4",42,"CC BY 4.0","https://creativecommons.org/licenses/by/4.0/",46935886753,15637467159),
("HE-08",0):(cz,"HE-08-2609.32459v1.pdf","e5e1b52ecbd38b6346a8036750dc2c060060c62f2ba7d496f995496fe9333d2c","2609.32459v1",15,"CC BY 4.0","https://creativecommons.org/licenses/by/4.0/",46935886753,15637467159),
("EV-10",2):(pz,"EV-10-source-subset.zip","cf7e878c0260a0e6aa7f4330178d34279cb425bda6f8c8c528e871bdb1b03a42","9301fe0c48f96e7fa19abea223f50ed48f5fa8c5",None,"Apache-2.0","https://www.apache.org/licenses/LICENSE-2.0",46934536307,15634752683)
}
(root/"sources").mkdir(exist_ok=True)
records=[];acquired=[];identities={}
for old in inventory["records"]:
    rid=old["id"];arts=[]
    for i,a in enumerate(old["artifacts"]):
        key=(rid,i);o=lookup[key]
        assert o["input_url"]==a["url"] and o["checked_url"]==a.get("pinned",a["url"])
        meta=o.get("metadata",{});supp=extra.get(key)
        title=(meta.get("citation_title") or meta.get("og:title") or [o.get("page_title")])[0]
        if supp:title=supp["title"]
        title=title or old["title"]
        verified=o["status"]=="response_with_metadata" or supp is not None
        pinned=a.get("pinned") or (supp or {}).get("reference") if (supp or {}).get("revision") else a.get("pinned")
        revision=(supp or {}).get("revision")
        if pinned and not revision:
            m=re.search(r"(?:/tree/|/abs/)([0-9a-f]{40}|\d{4}\.\d+v\d+)$",pinned);revision=m.group(1) if m else None
        license_url=o.get("license_url")
        if license_url and license_url.startswith("http://creativecommons.org/"):license_url=license_url.replace("http://","https://",1)
        evidence="community discussion" if old["category"]=="Community evidence" and "reddit.com" in a["url"] else ("repository or source documentation" if "github.com/" in a["url"] else "publication or documentation")
        d={"artifact_index":i,"original_url":a["url"],"immutable_url":pinned,"revision":revision,"canonical_url":o.get("final_url") or (supp or {}).get("reference") or a["url"],"title":title,"title_status":"verified_metadata" if verified else "provisional_discovery_label","authors":(supp or {}).get("authors") or meta.get("citation_author") or None,"publication_date":(supp or {}).get("date") or (meta.get("citation_publication_date") or meta.get("citation_date") or meta.get("article:published_time") or [None])[0],"doi":(meta.get("citation_doi") or [None])[0],"evidence_type":evidence,"access":"public_metadata" if verified else ("gated_or_rate_limited" if o["status"]=="gated_or_rate_limited" else "unresolved"),"status":"verified_reference" if verified else ("gated" if o["status"]=="gated_or_rate_limited" else "unresolved"),"last_checked_at":"2026-12-02","license_url":license_url,"license":"CC BY 4.0" if license_url=="https://creativecommons.org/licenses/by/4.0/" else None,"rights_disposition":"reference_only; no redistribution authorization inferred","archive_path":None,"bytes":None,"sha256":None,"probe_status":o["status"],"http_status":o.get("http_status"),"supplementary_verification":supp,"limitations":"Metadata or reference identity only; no full-source evaluation. " + ("Unpinned mutable reference. " if not revision else "") + ("No local bytes; selected bounded collection prioritizes four complementary empirical papers and one pinned subset. Rights or utility of other copies not established." if verified else "Not independently verified; preserve lead and retry if material to R2. Access failure does not establish nonexistence.")}
        if rid=="EV-14":d["limitations"]="GitHub live file lookup 404; indexed copy of Skill evals found, current path unresolved. Preserve reference; do not execute.";d["supplementary_verification"]={"method":"indexed historical GitHub result","reference":a["url"],"title":"Skill evals"}
        if rid=="EV-11" and i==1:d["limitations"]="GitHub URL returned 404; linked by the arXiv paper, repository identity/version remains unresolved. Paper retained as reference."
        if rid=="EV-12":d["limitations"]="CC BY 4.0 version page, but IEEE submission/copyright notice requires additional rights review; deliberately reference-only."
        if rid=="FW-06" or rid=="FW-07":d["limitations"]+=" Redirected repository identity recorded; original discovery URL preserved."
        if key in sources:
            z,name,digest,rev,pages,lic,lurl,run,artifact=sources[key];b=z.read(name)
            assert sha(b)==digest and len(b)<=10*1024*1024
            path="sources/"+name;(root/path).write_bytes(b)
            d.update(status="acquired_public",access="public",revision=rev,license=lic,license_url=lurl,rights_disposition="redistribution permitted for the reviewed unchanged copy with attribution and notices retained",archive_path=path,bytes=len(b),sha256=digest,source_url=("https://arxiv.org/pdf/"+rev if pages else a.get("pinned")),retrieved_at="2026-12-02",review={"run_id":run,"artifact_id":artifact,"independent_sha256":digest,"pdf_pages":pages,"scope":"complete pinned PDF; independently text-readable and version identified" if pages else "LICENSE and pyproject.toml only; both original Git blob identities matched; no root NOTICE present at revision","changes":"none"},limitations="Unchanged source evidence; not a claim about its conclusions. " + ("No third-party exceptions identified in inspected text; preserve original notices." if pages else "Subset only, not the repository or dataset."))
            if not pages:
                d["members"]={"LICENSE":{"git_blob_sha":"261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64"},"pyproject.toml":{"git_blob_sha":"916197a5674bf42f3444986f4f9055a8fcd9a79d"}}
            acquired.append((rid,d))
        # Artifact identity includes revision; preserve different versions and related works.
        identity=d["canonical_url"]+"|"+str(d["revision"] or "")
        if identity in identities:
            d["duplicate_of"]=identities[identity]
        else:identities[identity]=f"{rid}:{i}"
        arts.append(d)
    statuses=[a["status"] for a in arts];agg="acquired_public" if all(x=="acquired_public" for x in statuses) else ("partial" if "acquired_public" in statuses or any(x=="verified_reference" for x in statuses) and any(x in ("unresolved","gated") for x in statuses) else ("verified_reference" if all(x=="verified_reference" for x in statuses) else ("gated" if all(x=="gated" for x in statuses) else "unresolved")))
    # Prefer verified publication title or original label where record contains multiple related artifacts.
    title=next((d["title"] for d in arts if d["evidence_type"]=="publication or documentation" and d["title_status"]=="verified_metadata"),old["title"])
    records.append({"id":rid,"canonical_id":rid,"original_title":old["title"],"original_status":old["original_status"],"title":title,"category":old["category"],"priority":old["priority"],"acquisition_status":agg,"evidence_type":("community evidence" if old["category"]=="Community evidence" else old["category"]),"related_ids":related.get(rid,[]),"artifacts":arts,"audit_status":"not_started_R2"})
assert len(records)==88 and len({r["id"] for r in records})==88 and sum(len(r["artifacts"]) for r in records)==95 and len(acquired)==5
rc=C.Counter(r["acquisition_status"] for r in records);ac=C.Counter(a["status"] for r in records for a in r["artifacts"])
c={"schema_version":2,"release_version":"1.0.0","status":"release_candidate_pending_validation_and_publication","baseline":"f759feb852a4b98ead09f9bf1665a8304c0239fe","protected_labs":"9e3d1c4a4a78b920d7e7767b8deffc8cf3f80755","checkpoint_sha256":inventory["checkpoint_sha256"],"record_counts":dict(rc),"artifact_counts":dict(ac),"records":records}
write(root/"CATALOGUE.json",c)
# Only whitelisted factual fields; not raw webpage content, scripts, or arbitrary text.
write(root/"discovery/OBSERVATIONS.json",[{k:o.get(k) for k in ("id","artifact_index","input_url","checked_url","final_url","http_status","status","content_type","license_url","error")} for o in observations])
write(root/"sources/PROVENANCE.json",{"proof":{"run_id":46934536307,"artifact_id":15634752683,"outer_sha256":sha(proof.read_bytes())},"collection":{"run_id":46935886753,"artifact_id":15637467159,"outer_sha256":sha(collection.read_bytes())},"sources":[{"id":rid,**{k:d.get(k) for k in ("title","authors","publication_date","canonical_url","source_url","revision","license","license_url","archive_path","bytes","sha256","review","members")}} for rid,d in acquired]})
# Attribution companion; unchanged papers retain their original authors/credits.
lines=["# Source attribution","Unchanged copies. Authors and rights notices in the original PDFs remain intact. No endorsement implied. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. Apache-2.0 license included in the pinned subset.",""]
for rid,d in acquired:lines += ["## "+rid+" — "+d["archive_path"],"Title: "+d["title"],"Authors: "+("; ".join(d["authors"]) if d["authors"] else ("SkillsBench project contributors" if not d["review"]["pdf_pages"] else "See original PDF")), "Source: "+str(d["source_url"]),"License: "+d["license"]+" "+d["license_url"],"Changes: none. "+d["review"]["scope"],""]
(root/"sources/ATTRIBUTION.md").write_text("\n".join(lines),encoding="utf-8")
high=[f'- {r["id"]}:{a["artifact_index"]} — {a["limitations"]}' for r in records if r["priority"]=="A" for a in r["artifacts"] if a["status"] in ("unresolved","gated")]
report="# R1 acquisition report\n\nOriginal 88 records and 95 artifact URLs/pins preserved; exact original checkpoint SHA-256 "+inventory["checkpoint_sha256"]+". Original ZIP is independently retained in user-supplied/local evidence bundle, not republished; transfer-inventory is a faithful reconstruction of the handoff table, not a full verbatim transcript. Original checkpoint statuses retained separately.\n\nProbe run 46935886753 returned all 95 observations. 74 with page metadata, 14 gated/rate-limited, 5 unavailable responses, 1 response without identity, 1 unresolved redirect. Six priority-A alternative checks added; do not infer availability from indexed copies alone. Five source artifacts independently transferred and validated from proof and collection runs; four PDFs (92 readable pages total), one two-file pinned subset. No framework, skills or third-party code executed.\n\nRecord counts: "+json.dumps(dict(rc))+"\n\nArtifact counts: "+json.dumps(dict(ac))+"\n\nThe four PDFs have version-specific CC BY 4.0 declarations; full readable text and version markers verified, no embedded files or JavaScript/Launch actions found in object scan; original notices retained. EV-12 remains reference-only due to IEEE copyright notice. Subset Apache-2.0 license retained; root NOTICE absent at pinned tree, two blob identities checked. No rights inferred for other sources. References include unpinned pages; evidence quality and claims await R2. Reddit access errors are runner-specific and not proof of removal. No direct X community consensus verified. Full prior conversation unavailable; reconstructed inventory not verbatim. All metadata labels and corrections trace to original URL or observation; source snapshots counted once per path/hash. Related sources are not duplicates unless exact identity/revision matches.\n\n## Outstanding priority-A reference limitations\n"+"\n".join(high)+"\n\n## Validation/publication\nThis source is a candidate. Exact archive, browser checks, protected tree comparison, publication and live bytes require separate actual CI evidence. No acceptance claimed by this report.\n"
(root/"reports").mkdir(exist_ok=True);(root/"reports/ACQUISITION.md").write_text(report,encoding="utf-8")
print("COMPILED",len(records),sum(len(r["artifacts"]) for r in records),dict(rc),dict(ac))
