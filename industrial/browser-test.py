"""Real headless browser interaction checks against the committed static portal."""
from pathlib import Path
import functools, http.server, threading, tempfile
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT/"docs"))
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/research-studio.html"
def run(browser_type):
    browser=browser_type.launch(headless=True)
    try:
        for width in (1440,390):
            page=browser.new_page(viewport={"width":width,"height":900},accept_downloads=True)
            errors=[]
            page.on("pageerror",lambda exc:errors.append(str(exc)))
            page.goto(url,wait_until="load")
            expect(page.get_by_role("heading",name="Vulnerability encyclopedia")).to_be_visible()
            page.locator("#provider").select_option("AWS")
            page.get_by_role("button",name="Apply").click()
            expect(page.get_by_text("12 of 43 control conditions")).to_be_visible()
            page.get_by_role("button",name="Knowledge graph",exact=True).click()
            expect(page.locator("svg.graph")).to_be_visible()
            page.locator("[data-node]").first.click()
            expect(page.locator("#detail")).to_contain_text("Evidence required")
            with page.expect_download() as d: page.locator("#graph-export").click()
            assert d.value.suggested_filename=="cloud-knowledge-graph.json"
            page.get_by_role("button",name="Service labs",exact=True).click()
            page.get_by_role("button",name="Fixed fixture").click()
            expect(page.locator("#decision")).to_contain_text("EXPECTED FIXTURE STATE")
            page.get_by_role("button",name="Missing evidence").click()
            expect(page.locator("#decision")).to_contain_text("INDETERMINATE")
            page.get_by_role("button",name="CVE library",exact=True).click()
            page.locator("#search").fill("CVE-2024-21626")
            page.get_by_role("button",name="Apply").click()
            expect(page.get_by_text("1 records")).to_be_visible()
            page.get_by_role("button",name="Incidents",exact=True).click()
            expect(page.get_by_text("12 records")).to_be_visible()
            page.get_by_role("button",name="Query studio",exact=True).click()
            page.get_by_role("button",name="Execute").click()
            expect(page.locator("#result")).to_contain_text("rows")
            page.locator("#language").select_option("XQL")
            page.locator("#query").fill("dataset = findings | comp count() as total")
            page.get_by_role("button",name="Execute").click()
            expect(page.locator("#result")).to_contain_text("43")
            page.locator("#query").fill("dataset = invalid")
            page.get_by_role("button",name="Execute").click()
            expect(page.get_by_role("alert")).to_contain_text("Unknown or unsupported dataset")
            assert not errors,errors
            page.close()
            print(f"{browser_type.name} {width}px passed")
    finally: browser.close()
try:
    with sync_playwright() as p:
        run(p.chromium)
        run(p.firefox)
finally: server.shutdown()
