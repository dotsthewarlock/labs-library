"""Separate controlled staging, not acquisition. Exact artifact digests verified; only isolated ref can be written."""
import os, pathlib, subprocess, urllib.request, urllib.parse, hashlib
repo="dotsthewarlock/labs-library";branch="research-r1-finalize"
assert os.environ["GITHUB_REPOSITORY"]==repo and os.environ["GITHUB_REF"]=="refs/heads/"+branch
token=os.environ["GH_TOKEN"];expected=os.environ["GITHUB_SHA"]
class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        u=urllib.parse.urlsplit(newurl)
        assert u.scheme=="https" and not u.username and not u.password
        return urllib.request.Request(newurl,headers={"User-Agent":"Labs-R1-artifact-transfer"}) # never forward token
opener=urllib.request.build_opener(Redirect())
def get(aid,digest):
    r=urllib.request.Request("https://api.github.com/repos/"+repo+"/actions/artifacts/"+str(aid)+"/zip",headers={"Authorization":"Bearer "+token,"User-Agent":"Labs-R1-artifact-transfer","Accept":"application/vnd.github+json"})
    with opener.open(r,timeout=60) as f:b=f.read(20*1024*1024+1)
    assert len(b)<=20*1024*1024 and hashlib.sha256(b).hexdigest()==digest
    p=pathlib.Path("/tmp")/("r1-"+str(aid)+".zip");p.write_bytes(b);return str(p)
def git(*args):return subprocess.check_output(["git",*args],text=True).strip()
proof=get(15634752683,"a53175ebe1477a619a8cd27d4a6d5ea350d021cd48698deebb61b0de8e7aa257")
coll=get(15637467159,"904af18db2b79d2ed87082e8d862fe5877b931ac33a732e5e57a2871c34d740e")
assert git("rev-parse","HEAD")==expected
subprocess.run(["python3","research/validation/build.py",proof,coll],check=True)
# Embed only escaped JSON, never upstream HTML.
p=pathlib.Path("research/index.html");p.write_text(p.read_text().replace("__CATALOGUE__",pathlib.Path("research/CATALOGUE.json").read_text().replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")))
git("config","user.name","github-actions[bot]");git("config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
# No permanent write-enabled or acquisition workflows in final source.
git("rm",".github/workflows/research-r1-stage.yml",".github/workflows/research-r1-collection.yml","research/validation/stage.py")
git("add","research",".gitignore",".github/workflows/research-r1-validation.yml")
git("commit","-m","research: compile independently reviewed R1 catalogue and permitted sources")
source=git("rev-parse","HEAD")
subprocess.run(["python3","research/validation/package.py","build",source],check=True)
git("add","research/MANIFEST.json","research/SHA256SUMS","research/archives")
git("commit","-m","research: package deterministic R1 v1.0.0 release candidate")
subprocess.run(["python3","research/validation/package.py","verify"],check=True)
# Lease check: no direct main write, no force-overwriting concurrent branch state.
assert git("ls-remote","origin","refs/heads/"+branch).split()[0]==expected
git("push","--force-with-lease=refs/heads/"+branch+":"+expected,"origin","HEAD:refs/heads/"+branch)
print("STAGED",git("rev-parse","HEAD"),"SOURCE",source)
