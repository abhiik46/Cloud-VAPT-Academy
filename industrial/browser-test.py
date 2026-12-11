"""Real headless browser interaction checks against the committed static portal."""
from pathlib import Path
import functools, http.server, json, os, threading
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT/"docs"))
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}"

def check_academy(page):
    page.goto(f"{origin}/index.html")
    expect(page.get_by_role("heading", level=1)).to_contain_text("Prove the risk.")
    page.get_by_role("button", name="Start learning").click()
    expect(page.get_by_role("heading", name="Learning roadmap")).to_be_visible()
    page.get_by_role("button", name="Mark complete", exact=True).first.click()
    page.reload()
    page.get_by_role("button", name="Start learning").click()
    expect(page.get_by_role("button", name="Mark incomplete", exact=True)).to_have_count(1)

    nav = page.get_by_role("navigation", name="Learning sections")
    nav.get_by_role("button", name="Exposure graph", exact=True).click()
    fix = page.locator('[data-action="fix"]').first
    initial_open = page.locator(".edge:not(.broken)").count()
    assert initial_open > 0
    fix.click()
    expect(page.locator(".edge:not(.broken)")).to_have_count(initial_open - 1)
    page.get_by_role("button", name="Undo proposed control").click()
    expect(page.locator(".edge:not(.broken)")).to_have_count(initial_open)

    nav.get_by_role("button", name="Inventory", exact=True).click()
    page.get_by_label("Provider").select_option("AWS")
    page.get_by_role("button", name="Apply filters").click()
    with page.expect_download() as download:
        page.get_by_role("button", name="Export filtered JSON").click()
    rows = json.loads(download.value.path().read_text())
    assert rows and all(row[0] == "AWS" for row in rows), rows

    nav.get_by_role("button", name="Source radar", exact=True).click()
    page.route("https://api.github.com/repos/**", lambda route: route.abort())
    page.get_by_role("button", name="Check upstream releases").click()
    expect(page.get_by_text("Live request unavailable")).to_have_count(4)
    expect(page.get_by_role("link", name="Check manually")).to_have_count(4)

    page.get_by_role("link", name="Evidence lab", exact=False).click()
    expect(page.get_by_role("heading", name="Evidence decision lab")).to_be_visible()
    page.get_by_role("button", name="Allowed under the stated direct-session grant semantics").click()
    expect(page.get_by_text("Supported", exact=True)).to_be_visible()
    page.get_by_label("Evidence notes").fill("Verify the actual authorization context.")
    with page.expect_download() as worksheet:
        page.get_by_role("button", name="Export case worksheet").click()
    report = json.loads(worksheet.value.path().read_text())
    first = report[0]
    assert first["id"] == "AWS-01" and first["correct"] is True
    assert first["notes"] == "Verify the actual authorization context."
    assert all(case["correct"] is None for case in report[1:])
    page.get_by_role("button", name="Reset decisions").click()
    expect(page.get_by_text("Supported", exact=True)).to_have_count(0)
    expect(page.get_by_label("Evidence notes")).to_have_value("")
    page.locator("#identity").select_option("yes")
    page.locator("#boundary").select_option("no")
    page.locator("#resource").select_option("session")
    page.locator("#deny").select_option("no")
    evaluate = page.get_by_role("button", name="Evaluate modeled request")
    evaluate.click()
    expect(page.locator("#decision")).to_contain_text("ALLOWED IN MODEL")
    page.locator("#deny").select_option("yes")
    evaluate.click()
    expect(page.locator("#decision")).to_contain_text("DENIED")
    page.locator("#deny").select_option("unknown")
    evaluate.click()
    expect(page.locator("#decision")).to_contain_text("INDETERMINATE")
    page.get_by_role("link", name="Academy console").click()
    page.get_by_role("link", name="Research studio").click()


def run(browser_type):
    opts = {"executable_path": os.environ["CHROMIUM_EXECUTABLE"]} if (
        browser_type.name == "chromium" and "CHROMIUM_EXECUTABLE" in os.environ
    ) else {}
    browser=browser_type.launch(headless=True, **opts)
    try:
        for width in (1440,390):
            page=browser.new_page(viewport={"width":width,"height":900},accept_downloads=True)
            errors=[]
            page.on("pageerror",lambda exc:errors.append(str(exc)))
            check_academy(page)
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
        for name in os.environ.get("ACADEMY_TEST_BROWSERS", "chromium,firefox").split(","):
            run(getattr(p, name))
finally: server.shutdown()
