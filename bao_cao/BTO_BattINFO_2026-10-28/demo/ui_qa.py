"""Headless offline browser acceptance checks. Requires playwright+Chromium."""
import json
from datetime import datetime, timezone
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
qa = HERE / "qa"
qa.mkdir(exist_ok=True)
checks, errors, network = [], [], []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 1100}, device_scale_factor=1)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: network.append(r.url) if r.url.startswith(("http://", "https://")) else None)
    page.route("http://**/*", lambda route: route.abort())
    page.route("https://**/*", lambda route: route.abort())
    page.goto((HERE / "index.html").as_uri())
    page.wait_for_timeout(250)
    checks.append({"name": "offline_loaded", "pass": page.locator("#comparison tr").count() == 3})
    for sid in ["nominal", "units", "missing", "scope"]:
        page.select_option("#scenario", sid)
        for mode in ["raw", "normalized", "ontology"]:
            page.locator(f"[data-mode='{mode}']").click()
            checks.append({"name": f"scenario_{sid}_mode_{mode}", "pass": page.locator(f"[data-mode='{mode}']").get_attribute("class") == "active"})
    page.locator("#timeline").fill("76")
    checks.append({"name": "timeline_19h", "pass": page.locator("#time").inner_text() == "19:00"})
    page.locator("#play").click()
    page.wait_for_timeout(800)
    page.locator("#play").click()
    checks.append({"name": "play_advances", "pass": int(page.locator("#timeline").input_value()) > 76})
    page.locator("#reset").click()
    checks.append({"name": "reset", "pass": page.locator("#time").inner_text() == "00:00"})
    page.select_option("#scenario", "scope")
    page.locator("[data-mode='ontology']").click()
    page.locator("[data-rack='2']").click()
    checks.append({"name": "evidence_rejects_scope", "pass": "khác đối tượng" in page.locator("#trace").inner_text()})
    page.screenshot(path=str(qa / "desktop_scope_ontology.png"), full_page=True)
    page.locator("[data-mode='raw']").click()
    page.screenshot(path=str(qa / "desktop_scope_raw.png"), full_page=True)
    page.select_option("#scenario", "nominal")
    page.locator("[data-mode='ontology']").click()
    page.locator("#timeline").fill("48")
    # Stop animation differences by comparing coordinates through a drag and a visible screenshot.
    rect = page.locator("#scene").bounding_box()
    before = page.locator("#scene").evaluate("c => c.toDataURL()")
    page.mouse.move(rect["x"] + rect["width"] / 2, rect["y"] + 150)
    page.mouse.down(); page.mouse.move(rect["x"] + rect["width"] / 2 + 150, rect["y"] + 180, steps=5); page.mouse.up()
    after = page.locator("#scene").evaluate("c => c.toDataURL()")
    checks.append({"name": "3d_drag_changes_projection", "pass": before != after})
    page.screenshot(path=str(qa / "desktop_rotated.png"), full_page=True)
    page.reload(); page.wait_for_timeout(150)
    page.screenshot(path=str(qa / "desktop_nominal.png"), full_page=True)
    mobile = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    mobile.on("pageerror", lambda e: errors.append(str(e)))
    mobile.goto((HERE / "index.html").as_uri()); mobile.wait_for_timeout(150)
    checks.append({"name": "mobile_no_body_overflow", "pass": mobile.evaluate("document.documentElement.scrollWidth <= innerWidth")})
    mobile.select_option("#scenario", "missing")
    mobile.locator("[data-rack='3']").click()
    mobile.screenshot(path=str(qa / "mobile_missing.png"), full_page=True)
    browser.close()

checks.extend([{"name": "no_javascript_error", "pass": not errors}, {"name": "no_network_request", "pass": not network}])
report = {"executed_utc": datetime.now(timezone.utc).isoformat(), "checks": checks,
          "passed": sum(c["pass"] for c in checks), "total": len(checks),
          "javascript_errors": errors, "network_requests": network}
(qa / "ui_results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(report, ensure_ascii=False, indent=2))
raise SystemExit(0 if all(c["pass"] for c in checks) else 1)
