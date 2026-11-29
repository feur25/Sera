import json
import sys
import time

from playwright.sync_api import sync_playwright

import os

TOOL = sys.argv[1]
HTML_PATH = sys.argv[2]
TRIAL = int(sys.argv[3])
SCREENSHOT_DIR = sys.argv[4] if len(sys.argv) > 4 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")

url = "file:///" + HTML_PATH.replace("\\", "/")


def run_trial():
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--disable-gpu-vsync"])
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        cdp = page.context.new_cdp_session(page)
        cdp.send("Performance.enable")

        t_nav_start = time.perf_counter()
        page.goto(url, wait_until="load")
        t_load = time.perf_counter()

        page.wait_for_timeout(500)

        paint = page.evaluate(
            "() => performance.getEntriesByType('paint').map(e => ({name: e.name, time: e.startTime}))"
        )
        fcp = next((e["time"] for e in paint if e["name"] == "first-contentful-paint"), None)

        mem_before = cdp.send("Performance.getMetrics")
        heap_before = next((m["value"] for m in mem_before["metrics"] if m["name"] == "JSHeapUsedSize"), None)

        chart_box = page.evaluate(
            "() => { const el = document.querySelector('canvas') || document.querySelector('.svg-container') || document.querySelector('svg'); if (!el) return null; const r = el.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2, w: r.width, h: r.height}; }"
        )

        zoom_ms = None
        pan_ms = None
        if chart_box:
            cx, cy = chart_box["x"], chart_box["y"]
            t0 = time.perf_counter()
            for _ in range(5):
                page.mouse.wheel(0, -100)
                page.wait_for_timeout(16)
            page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
            zoom_ms = (time.perf_counter() - t0) * 1000

            t0 = time.perf_counter()
            page.mouse.move(cx, cy)
            page.mouse.down()
            for i in range(10):
                page.mouse.move(cx + i * 5, cy + i * 2)
                page.wait_for_timeout(8)
            page.mouse.up()
            page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
            pan_ms = (time.perf_counter() - t0) * 1000

        mem_after = cdp.send("Performance.getMetrics")
        heap_after = next((m["value"] for m in mem_after["metrics"] if m["name"] == "JSHeapUsedSize"), None)

        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, f"{TOOL}_trial{TRIAL}.png"))

        browser.close()

        return {
            "tool": TOOL,
            "trial": TRIAL,
            "load_ms": (t_load - t_nav_start) * 1000,
            "fcp_ms": fcp,
            "heap_before_mb": heap_before / 1e6 if heap_before else None,
            "heap_after_mb": heap_after / 1e6 if heap_after else None,
            "zoom_interaction_ms": zoom_ms,
            "pan_interaction_ms": pan_ms,
            "chart_found": chart_box is not None,
        }


if __name__ == "__main__":
    result = run_trial()
    print(json.dumps(result))
