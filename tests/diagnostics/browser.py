"""Actual Chromium, local synthetic fixtures, no provider access."""
import functools, http.server, pathlib, threading
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[2]
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root)))
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
origin=f"http://127.0.0.1:{server.server_port}/"
try:
    with sync_playwright() as p:
        browser=p.chromium.launch()
        print("Diagnostic Chromium",browser.version)
        assert browser.version=="159.0.8154.6"
        context=browser.new_context(accept_downloads=True)
        context.route("**/*",lambda r:r.continue_() if r.request.url.startswith(origin) else r.abort())
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        assert page.goto(origin+"tests/diagnostics/").ok
        page.locator("#status").filter(has_text="PASS").wait_for(timeout=15000)
        assert not errors,errors
        with page.expect_download() as d:
            page.get_by_role("button",name="Download synthetic report").click()
        assert d.value.suggested_filename=="synthetic-diagnostics.json"
        assert pathlib.Path(d.value.path()).read_bytes()==b'{"count":2}\n'
        print("PASS",page.locator("#status").inner_text(),"existing UI/download integration")
        context.close();browser.close()
finally:
    server.shutdown();server.server_close();thread.join()
