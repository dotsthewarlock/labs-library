from pathlib import Path
import json, tempfile, zipfile
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
    with zipfile.ZipFile(root/"archives/labs-research-catalogue-v1.0.0.zip") as z:z.extractall(d)
    pagepath=Path(d)/"research/index.html"
    with sync_playwright() as p:
        b=p.chromium.launch()
        for w,h,theme in [(320,700,"dark"),(390,844,"light"),(1280,900,"light")]:
            ctx=b.new_context(viewport={"width":w,"height":h},color_scheme=theme,offline=True)
            page=ctx.new_page();errors=[];external=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.on("request",lambda r:external.append(r.url) if r.url.startswith(("http:","https:")) else None)
            page.goto(pagepath.as_uri(),wait_until="load")
            assert page.locator("article").count()==88
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
            assert page.get_by_role("link",name="Online release ZIP").get_attribute("href").startswith("https://")
            page.locator("#q").fill("CT-02");assert page.locator("article").count()==1
            page.locator("#reset").click();assert page.locator("article").count()==88
            assert set(page.locator("#evidence option").all_text_contents())=={"All","community discussion","repository or source documentation","publication or documentation"}
            for f in ("category","priority","evidence","access","status"):
                v=page.locator("#"+f+" option").nth(1).get_attribute("value")
                page.locator("#"+f).select_option(v);assert 0<page.locator("article").count()<88
                page.locator("#reset").click()
            page.locator("#q").fill("CT-02");page.locator("article summary").click()
            href=page.get_by_role("link",name="Download source").get_attribute("href")
            assert href and (pagepath.parent/href).is_file()
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
            assert not errors and not external,(errors,external)
            print("PASS offline file navigation and filters",w,h,theme)
            ctx.close()
        b.close()
