"""Validate compatibility links under real Chromium against staged static sites."""
import functools, http.server, pathlib, threading, sys
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright

root=pathlib.Path(sys.argv[1]).resolve()
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root)))
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
origin="http://127.0.0.1:"+str(server.server_port)
canonical="https://dotsthewarlock.github.io/labs-library/"
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        for width in (390,1280):
            ctx=browser.new_context(viewport={"width":width,"height":844})
            page=ctx.new_page()
            assert page.goto(origin+"/labs/workflow/").ok
            link=page.locator("#canonical-library")
            assert link.is_visible() and link.get_attribute("href")==canonical
            for ver in ("1.0","1.1","1.2","1.3"):
                href="./ai-first-development-v"+ver+".zip"
                assert page.locator("a[href='"+href+"']").count()==1
                assert ctx.request.get(urljoin(page.url,href)).ok
            assert ctx.request.get(urljoin(page.url,"./labs-dev-toolkit-v1.0.zip")).ok
            assert page.locator("a[href='./labs-dev-toolkit-v1.0.zip']").count()==1
            ctx.route(canonical,lambda route:route.fulfill(status=200,content_type="text/html",body=(root/"labs-library/index.html").read_text()))
            link.click()
            assert page.url==canonical and page.get_by_role("heading",name="Labs Library",exact=True).is_visible()
            print("PASS compatibility navigation",width,"historical archives 5; canonical target exact (local staged response)")
            ctx.close()
        browser.close()
finally:
    server.shutdown();server.server_close();thread.join()
