"""Bounded public metadata probes and pre-reviewed PDF candidates. Never execute fetched bytes."""
import concurrent.futures as cf, hashlib, json, pathlib, re, urllib.request, urllib.parse, urllib.error, html.parser, time
ROOT=pathlib.Path("r1-collection"); ROOT.mkdir(exist_ok=True)
inventory=json.load(open("research/discovery/transfer-inventory.json"))
assert len(inventory["records"])==88
jobs=[(r["id"],i,r["title"],a) for r in inventory["records"] for i,a in enumerate(r["artifacts"])]
assert len(jobs)==95
approved={urllib.parse.urlsplit(a[k]).hostname for _,_,_,a in jobs for k in ("url","pinned") if k in a}|{"export.arxiv.org","www.arxiv.org","api.github.com","raw.githubusercontent.com","www.github.com","aclanthology.org","zenodo.org","www.zenodo.org","huggingface.co","www.reddit.com","reddit.com","old.reddit.com","www.every.to","www.anthropic.com","anthropic.com","openai.com","www.openai.com","developers.openai.com","www.microsoft.com","microsoft.com","www.vercel.com","vercel.com","www.metr.org","metr.org","www.skillsbench.ai","skillsbench.ai","www.simonwillison.net","simonwillison.net","www.agents.md","agents.md","www.agentskills.io","agentskills.io","creativecommons.org","www.creativecommons.org","www.owasp.org","genai.owasp.org","www.artificialanalysis.ai","artificialanalysis.ai","link.springer.com","www.link.springer.com","tessl.io","www.tessl.io","blog.x.com","developers.googleblog.com"}
class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        u=urllib.parse.urlsplit(newurl)
        if u.scheme!="https" or u.hostname not in approved or u.username or u.password or u.port not in (None,443): raise ValueError("redirect outside approved HTTPS hosts")
        return super().redirect_request(req,fp,code,msg,headers,newurl)
opener=urllib.request.build_opener(Redirect())
def get(url,limit,timeout=18):
    u=urllib.parse.urlsplit(url)
    assert u.scheme=="https" and u.hostname in approved and not u.username and not u.password and u.port in (None,443)
    with opener.open(urllib.request.Request(url,headers={"User-Agent":"Labs-R1-Research-Metadata/1.0","Accept":"text/html,application/json,application/pdf;q=0.8,*/*;q=0.1"}),timeout=timeout) as r:
        data=r.read(limit+1)
        return data[:limit],r.geturl(),r.status,r.headers.get("Content-Type",""),len(data)>limit
class Meta(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.meta={};self.title="";self.in_title=False;self.licenses=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="title":self.in_title=True
        if tag=="meta":
            key=a.get("name") or a.get("property")
            if key and a.get("content") and key.lower() in {"citation_title","citation_author","citation_date","citation_publication_date","citation_doi","og:title","article:published_time","twitter:title","dc.title","dc.creator","dc.date"}:
                self.meta.setdefault(key.lower(),[]).append(a["content"][:500])
        if tag in ("a","link") and "license" in a.get("rel","").lower().split() and a.get("href"):self.licenses.append(a["href"][:500])
    def handle_endtag(self,tag):
        if tag=="title":self.in_title=False
    def handle_data(self,s):
        if self.in_title:self.title=(self.title+s)[:500]
def probe(job):
    rid,i,label,a=job;url=a.get("pinned",a["url"])
    result={"id":rid,"artifact_index":i,"input_url":a["url"],"checked_url":url,"title_label":label,"checked_at":"2026-12-02","status":"unresolved","license_url":None}
    for attempt in range(2):
        try:
            b,final,status,ctype,truncated=get(url,768*1024)
            result.update(http_status=status,final_url=final,content_type=ctype,truncated=truncated)
            if "html" in ctype.lower() or b.lstrip().startswith((b"<!DOCTYPE",b"<html")):
                p=Meta();p.feed(b.decode("utf-8",errors="replace"));result.update(metadata=p.meta,page_title=" ".join(p.title.split()),license_links=p.licenses[:10])
                # arXiv license link is explicitly tied to the selected version when rel=license.
                if urllib.parse.urlsplit(final).hostname in {"arxiv.org","www.arxiv.org","export.arxiv.org"}:
                    license_links=[x for x in p.licenses if "creativecommons.org/licenses/" in x]
                    if not license_links:
                        license_links=re.findall(r'<a[^>]+href=["\x27](https?://creativecommons\.org/licenses/[^"\x27 ]+)["\x27][^>]*>\s*(?:view license|<img[^>]*>)',b.decode("utf-8",errors="replace"),re.I)
                    result["license_url"]=license_links[0] if len(set(license_links))==1 else None
                result["status"]="response_with_metadata" if p.title or p.meta else "response_without_identity"
            else:result["status"]="response_without_identity"
            return result
        except urllib.error.HTTPError as e:
            result.update(http_status=e.code,status="gated_or_rate_limited" if e.code in (401,403,429) else "unavailable_response",error=type(e).__name__)
            if e.code not in (429,500,502,503,504):return result
        except Exception as e:result.update(error=type(e).__name__+": "+str(e)[:160])
        if attempt==0:time.sleep(1)
    return result
with cf.ThreadPoolExecutor(max_workers=6) as ex: observations=list(ex.map(probe,jobs))
(ROOT/"OBSERVATIONS.json").write_text(json.dumps(observations,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
# Explicit, independently reviewed versioned links: CC BY 4.0 as declared at version page.
# EV-12 deferred due to potential IEEE notice/rights conflict, and CT-02 proof already acquired.
allow={"CT-03":"2607.27250v1","EV-10":"2602.12670v4","HE-08":"2609.32459v1"}
out=[]
for rid,rev in allow.items():
    url="https://arxiv.org/pdf/"+rev
    entry={"id":rid,"revision":rev,"url":url,"license":"CC BY 4.0","license_url":"https://creativecommons.org/licenses/by/4.0/","publication":"https://arxiv.org/abs/"+rev,"state":"unresolved"}
    try:
        b,final,status,ctype,truncated=get(url,10*1024*1024,40)
        assert not truncated and b.startswith(b"%PDF-") and b"%%EOF" in b[-2048:]
        p=ROOT/(rid+"-"+rev+".pdf");p.write_bytes(b)
        entry.update(state="downloaded_pending_independent_review",path=p.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),final_url=final)
    except Exception as e:entry["error"]=type(e).__name__+": "+str(e)[:160]
    out.append(entry)
(ROOT/"ACQUISITION.json").write_text(json.dumps(out,indent=2)+"\n")
assert sum(p.stat().st_size for p in ROOT.iterdir())<25*1024*1024
sums="".join(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n" for p in sorted(ROOT.iterdir()))
(ROOT/"SHA256SUMS").write_text(sums)
from collections import Counter
print("METADATA",len(observations),dict(Counter(o["status"] for o in observations)))
print("ACQUISITION",json.dumps(out))
print(sums)
