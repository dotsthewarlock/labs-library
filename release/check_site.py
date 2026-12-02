"""Actual browser check of resource page at a project subpath, no external requests."""
import hashlib, http.server, functools, pathlib, threading, sys
from urllib.parse import urljoin, urlsplit
from playwright.sync_api import sync_playwright

root=pathlib.Path(sys.argv[1]).resolve()
site=root/"labs-library"
archive=site/"archives/labs-library-v1.0.0.zip"
expected=hashlib.sha256(archive.read_bytes()).hexdigest()
handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root))
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),handler)
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
url="http://127.0.0.1:"+str(server.server_port)+"/labs-library/"
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        for width,height,scheme in [(320,740,"dark"),(390,844,"light"),(1280,900,"light")]:
            context=browser.new_context(viewport={"width":width,"height":height},color_scheme=scheme,accept_downloads=True)
            context.route("**/*",lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
            page=context.new_page()
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            assert page.goto(url).ok
            assert page.get_by_role("heading",name="Labs Library",exact=True).is_visible()
            assert page.locator("#download").is_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert not errors,errors
            anchors=page.locator("a[href]").evaluate_all("(els)=>els.map(e=>e.getAttribute('href'))")
            local=set(a for a in anchors if a.startswith("./"))
            assert len(local)>=15
            for a in local:
                target=urljoin(url,a)
                assert target.startswith(url)
                assert context.request.get(target).ok,target
            assert "https://dotsthewarlock.github.io/labs/workflow/ai-first-development-v1.3.zip" in anchors
            assert "https://dotsthewarlock.github.io/labs/workflow/labs-dev-toolkit-v1.0.zip" in anchors
            with page.expect_download() as d:
                page.locator("#download").click()
            dl=d.value
            assert dl.suggested_filename==archive.name
            assert hashlib.sha256(pathlib.Path(dl.path()).read_bytes()).hexdigest()==expected
            page.get_by_role("link",name="Asset catalogue").click()
            assert page.url==urljoin(url,"CATALOGUE.json")
            assert "workflow.ai-first" in page.locator("body").inner_text()
            print("PASS resource page",width,height,scheme,"local links",len(local),"navigation and downloaded SHA256",expected)
            context.close()
        browser.close()
finally:
    server.shutdown();server.server_close();thread.join()
