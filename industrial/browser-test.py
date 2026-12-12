"""Exercise the shipped static pages over loopback in desktop and mobile viewports."""
import argparse
import functools
import http.server
import json
import os
from pathlib import Path
import threading

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class StaticFiles(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def download(page, button, filename):
    with page.expect_download() as pending:
        button.click()
    item = pending.value
    assert item.suggested_filename == filename
    return json.loads(item.path().read_text(encoding="utf-8"))


def fits_viewport(page):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), page.url


def portal(page, base):
    page.goto(base + "/index.html")
    # Source radar is the only optional network integration. Exercise its failure UI
    # deterministically without consuming public API quota.
    page.route("https://api.github.com/**", lambda route: route.fulfill(status=429, body=""))
    expect(page.get_by_role("heading", level=1)).to_contain_text("Cloud security assessment lab")
    page.get_by_role("button", name="Start learning").click()
    expect(page.get_by_role("heading", name="Learning roadmap")).to_be_visible()
    nav = page.get_by_role("navigation", name="Learning sections")
    views = nav.locator("button").all_text_contents()
    assert len(views) == 10
    for view in views:
        nav.get_by_role("button", name=view, exact=True).click()
        expect(page.locator("main h1, main h2").first).to_be_visible()
        fits_viewport(page)
    page.get_by_role("button", name="Check upstream releases").click()
    expect(page.get_by_role("link", name="Check manually")).to_have_count(4)
    nav.get_by_role("button", name="Roadmap").click()
    page.get_by_role("button", name="Mark complete", exact=True).first.click()
    page.reload()
    nav.get_by_role("button", name="Roadmap").click()
    expect(page.get_by_role("button", name="Mark incomplete")).to_have_count(1)
    nav.get_by_role("button", name="Exposure graph").click()
    for scenario in page.locator('[data-action="scenario"]').all():
        scenario.click()
        open_edges = page.locator(".edge:not(.broken)")
        count = open_edges.count()
        fix = page.locator('[data-action="fix"]').first
        fix.click()
        expect(open_edges).to_have_count(count - 1)
        page.get_by_role("button", name="Undo proposed control").click()
        expect(open_edges).to_have_count(count)
        fix.click()
        expect(page.get_by_text("Modeled path interrupted", exact=True)).to_be_visible()
        page.get_by_role("button", name="Reset scenario").click()
        expect(page.get_by_text("Complete modeled path", exact=True)).to_be_visible()
    nav.get_by_role("button", name="Inventory").click()
    page.locator("#cloud").select_option("AWS")
    page.get_by_role("button", name="Apply filters").click()
    assets = download(page, page.get_by_role("button", name="Export filtered JSON"), "synthetic-assets.json")
    assert assets and all(row[0] == "AWS" for row in assets)
    nav.get_by_role("button", name="CNAPP console").click()
    for i in range(6):
        page.locator(f'[data-action="drill-select"][data-id="{i}"]').click()
        page.locator('[data-action="drill-answer"]').first.click()
    expect(page.get_by_text("6 attempted", exact=False)).to_be_visible()
    page.locator("#query").fill("invalid")
    page.get_by_role("button", name="Run training query").click()
    expect(page.locator("#qresult")).to_contain_text("Unsupported syntax")
    nav.get_by_role("button", name="Compliance").click()
    page.get_by_role("button", name="Mark evidence reviewed").first.click()
    nav.get_by_role("button", name="Interview studio").click()
    page.locator('[data-action="answer"]').first.click()
    nav.get_by_role("button", name="Lab notebook").click()
    page.locator("#notes").fill("Window ends at 09:10 UTC.")
    progress = download(page, page.get_by_role("button", name="Export training progress"), "cloud-vapt-progress.json")
    assert progress["notes"] == "Window ends at 09:10 UTC."
    assert len(progress["completed"]) == len(progress["answers"]) == len(progress["checks"]) == 1


def research(page, base):
    page.get_by_role("link", name="Evidence lab").click()
    expect(page.get_by_role("heading", name="Evidence decision lab")).to_be_visible()
    page.get_by_role("link", name="Academy console").click()
    page.get_by_role("link", name="Research studio").click()
    button = page.get_by_role
    def click(name):
        button("button", name=name, exact=True).click()
    expect(button("heading", name="Vulnerability encyclopedia")).to_be_visible()
    page.locator("#provider").select_option("AWS")
    click("Apply")
    expect(page.get_by_text("12 of 43 control conditions", exact=False)).to_be_visible()
    click("Knowledge graph")
    page.locator("#provider").select_option("All")
    click("Apply")
    click("Next conditions")
    expect(page.locator("#detail")).to_contain_text("CV-013")
    node = page.locator('[data-node="CV-017"]:visible')
    node.focus()
    node.press("Enter")
    expect(page.locator("#detail")).to_contain_text("anonymous")
    graph = download(page, page.locator("#graph-export"), "cloud-knowledge-graph.json")
    assert graph == json.loads((ROOT / "industrial/graph.json").read_text())
    page.locator("#search").fill("no-condition-matches")
    page.locator("#search").press("Enter")
    expect(page.get_by_role("status")).to_contain_text("No conditions")
    expect(page.locator("#detail")).to_have_count(0)
    click("Service labs")
    page.locator("#lab").select_option("CV-043")
    click("Fixed fixture")
    expect(page.locator("#decision")).to_contain_text("EXPECTED FIXTURE STATE")
    click("Missing evidence")
    expect(page.locator("#decision")).to_contain_text("INDETERMINATE")
    fits_viewport(page)
    editor = page.locator("#fixture")
    editor.fill('{"usageAlerts":"true"}')
    expect(page.locator("#decision")).to_contain_text("INDETERMINATE")
    editor.fill("{")
    expect(page.locator("#decision")).to_contain_text("Invalid JSON")
    editor.fill('{"usageAlerts":true}')
    expect(page.locator("#decision")).to_contain_text("EXPECTED FIXTURE STATE")
    click("CVE library")
    page.locator("#search").fill("CVE-2024-21626")
    click("Apply")
    expect(page.get_by_text("1 record", exact=True)).to_be_visible()
    expect(page.get_by_text("1.1.11-1.amzn2", exact=False)).to_be_visible()
    click("Incidents")
    expect(page.get_by_text("12 records")).to_be_visible()
    click("Query studio")
    click("Execute")
    expect(page.locator("#result")).to_contain_text("rows")
    page.locator("#language").select_option("XQL")
    page.locator("#query").fill("dataset = findings | comp count() as total by cloud | sort desc total")
    click("Execute")
    rows = download(page, page.locator("#query-export"), "query-results.json")
    assert sum(row["total"] for row in rows) == 43
    assert rows[0] == {"cloud": "aws", "total": 12}
    page.locator("#query").fill("dataset = invalid")
    expect(page.locator("#query-export")).to_be_disabled()
    click("Execute")
    expect(button("alert")).to_contain_text("Unknown or unsupported dataset")
    page.get_by_text("Practice with the Azure read investigation").click()
    click("Load storage events")
    click("Execute")
    expect(page.locator("#result tbody tr")).to_have_count(6)
    page.locator("#query").fill(
        "dataset = storage_events | filter account = 'academyclose' and operation = 'GetBlob' "
        "and requester = 'oid-report' and object_key = 'reports/close.csv' and status = 200 "
        "and time >= '2026-12-10T09:00:00Z' and time < '2026-12-10T09:10:00Z' | fields evidence_id"
    )
    click("Execute")
    expect(page.locator("#result tbody td")).to_have_text("Z3")
    fits_viewport(page)
    click("Encyclopedia")
    page.locator("#search").fill("CV-007")
    click("Apply")
    click("Open lab")
    expect(page.locator("#lab")).to_have_value("CV-007")
    fits_viewport(page)


def decisions(page, base):
    page.goto(base + "/decision-lab.html#LOG-AWS")
    expect(page.get_by_role("heading", name="A canary outside the incident prefix")).to_be_visible()
    page.locator('[data-answer="1"]').click()
    page.locator("#check-evidence").click()
    expect(page.locator("#feedback")).to_contain_text("Select one conclusion and two records")
    page.get_by_label("A1 · Ticket").check()
    page.locator('[data-citation][value="A3"]').check()
    page.locator("#check-evidence").click()
    expect(page.locator("#feedback")).to_contain_text("Reassess")
    page.locator('[data-citation][value="A3"]').uncheck()
    page.locator('[data-citation][value="A2"]').check()
    page.locator("#check-evidence").click()
    expect(page.locator("#feedback")).to_contain_text("Supported")
    page.locator("#notes").fill("Different prefix.")
    for title, choice, refs in [("Two callers", 0, ("Z1", "Z3")), ("The principal missing", 2, ("G1", "G2"))]:
        page.get_by_role("button", name=title, exact=False).click()
        page.locator(f'[data-answer="{choice}"]').click()
        for ref in refs:
            page.locator(f'[data-citation][value="{ref}"]').check()
        page.locator("#check-evidence").click()
        expect(page.locator("#feedback")).to_contain_text("Supported")
    page.get_by_role("button", name="Case 1, S3 role-session authorization", exact=True).click()
    page.locator('[data-answer="1"]').click()
    expect(page.locator("#feedback")).to_contain_text("Supported")
    rows = download(page, page.locator("#export-worksheet"), "evidence-worksheet.json")
    assert len(rows) == 11 and sum(r["correct"] is True for r in rows) == 4
    aws = next(row for row in rows if row["id"] == "LOG-AWS")
    assert aws["evidence"] == ["A1", "A2"] and aws["notes"] == "Different prefix."
    for boundary, resource, deny, expected in [
        ("no", "role", "no", "DENIED"), ("no", "session", "no", "ALLOWED IN MODEL"),
        ("no", "session", "yes", "DENIED"), ("unknown", "none", "no", "INDETERMINATE")
    ]:
        for field, value in [("boundary", boundary), ("resource", resource), ("deny", deny)]:
            page.locator("#" + field).select_option(value)
        page.locator("#evaluate").click()
        expect(page.locator("#decision h3")).to_have_text(expected)
    page.locator("#reset-cases").click()
    expect(page.get_by_text("0 / 11 attempted")).to_be_visible()
    expect(page.get_by_label("Evidence notes")).to_have_value("")
    page.locator('[data-answer="1"]').click()
    page.get_by_label("Evidence notes").fill("Verify authorization.")
    reset_rows = download(page, page.locator("#export-worksheet"), "evidence-worksheet.json")
    assert reset_rows[0]["correct"] and reset_rows[0]["notes"] == "Verify authorization."
    assert all(row["correct"] is None for row in reset_rows[1:])
    fits_viewport(page)


def run(browser_type, base):
    options = {}
    if browser_type.name == "chromium" and os.getenv("CHROMIUM_EXECUTABLE"):
        options["executable_path"] = os.environ["CHROMIUM_EXECUTABLE"]
    with browser_type.launch(headless=True, **options) as browser:
        for width in (1440, 390):
            page = browser.new_page(viewport={"width": width, "height": 900}, accept_downloads=True,
                                    reduced_motion="reduce")
            errors = []
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            for exercise in (portal, research, decisions):
                exercise(page, base)
            assert not errors, errors
            page.close()
            print(f"{browser_type.name} {width}px: portal, studio and decision lab passed", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", choices=("chromium", "firefox"), action="append")
    args = parser.parse_args()
    handler = functools.partial(StaticFiles, directory=str(ROOT / "docs"))
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as pw:
                for name in args.browser or os.getenv("ACADEMY_TEST_BROWSERS", "chromium,firefox").split(","):
                    run(getattr(pw, name), f"http://127.0.0.1:{server.server_port}")
        finally:
            server.shutdown()
            thread.join()
