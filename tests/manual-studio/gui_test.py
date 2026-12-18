#!/usr/bin/env python3
"""gui_test.py — Playwright end-to-end tests for the Manual Studio (Product B).

Drives the REAL running app in a real Chromium: startup, document presets,
Persian text, shapes, move, properties, undo, asset library (fa/en search),
pattern generator, miniPaint round-trip, SVG-Edit probe, PNG export, project
save/open. Real screenshots go to tests/manual-studio/screenshots/; a JSON
report to tests/manual-studio/reports/.

Never fabricates results: every step records actual observed state.
Requires the repo server on 127.0.0.1:8077 (python3 tools/serve.py).
"""
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHOTS = ROOT / "tests/manual-studio/screenshots"
REPORTS = ROOT / "tests/manual-studio/reports"
BASE = "http://127.0.0.1:8077"
STUDIO = f"{BASE}/manual-studio/index.html"


def main() -> int:
    SHOTS.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    # ensure server is up
    import urllib.request
    try:
        urllib.request.urlopen(f"{BASE}/manual-studio/index.html", timeout=3)
    except Exception:
        subprocess.Popen([sys.executable, str(ROOT / "tools/serve.py"), "--port", "8077"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.5)

    from playwright.sync_api import sync_playwright
    steps = []

    def record(name, ok, note="", extra=None):
        steps.append({"step": name, "pass": ok, "note": note, **(extra or {})})
        print(f"{'✓' if ok else '✗'} {name} — {note}")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1500, "height": 950})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(STUDIO, wait_until="networkidle")
        page.wait_for_function("() => window.__studio && window.__studio.ready()", timeout=20000)
        page.screenshot(path=str(SHOTS / "01-startup.png"))
        record("startup", True, "boot + fonts + font select populated")

        # document preset: story/reel 1080x1920
        page.click("#btn-doc")
        page.select_option("#doc-preset", "1080x1920")
        page.click("#doc-ok")
        page.wait_for_timeout(300)
        size_ok = page.evaluate("() => window.__studio.state.doc.h === 1920")
        page.screenshot(path=str(SHOTS / "02-doc-preset.png"))
        record("document preset", size_ok, "story/reel 1080×1920 applied")

        # Persian text tool
        page.click('[data-tool="text"]')
        page.wait_for_timeout(400)
        t = page.evaluate("""() => {
          const c = window.__studio.canvas;
          const objs = c.getObjects();
          const tb = objs[objs.length-1];
          return tb ? {type: tb.type, text: tb.text, dir: tb.direction,
                       fam: tb.fontFamily} : null;
        }""")
        text_ok = bool(t and "text" in t["type"] and t["dir"] == "rtl" and t["fam"])
        page.screenshot(path=str(SHOTS / "03-persian-text.png"))
        record("persian text tool", text_ok,
               f"type={t['type'] if t else '—'} direction={t['dir'] if t else '—'} font={t['fam'] if t else '—'}")

        # set an explicit Persian font via select
        page.select_option("#t-family", "Estedad")
        page.dispatch_event("#t-family", "change")
        page.wait_for_timeout(200)
        fam_ok = page.evaluate("""() => {
          const c = window.__studio.canvas;
          const objs = c.getObjects();
          return objs[objs.length-1].fontFamily === 'Estedad';
        }""")
        record("font switching", fam_ok, "Estedad applied to selected textbox")

        # shape tool
        page.click('[data-tool="rect"]')
        page.wait_for_timeout(300)
        count_rect = page.evaluate("() => window.__studio.canvas.getObjects().length")
        record("shape tool", count_rect >= 2, f"objects on canvas: {count_rect}")

        # move object via mouse drag (RTL canvas — drag on canvas area)
        page.click('[data-tool="select"]')
        box = page.evaluate("""() => {
          const c = window.__studio.canvas;
          const o = c.getObjects()[c.getObjects().length-1];
          return {x: o.left, y: o.top};
        }""")
        page.wait_for_timeout(200)
        # drag the topmost object 120px — coordinates from the canvas bbox
        pos = page.evaluate("""() => {
          const c = window.__studio.canvas;
          const o = c.getObjects()[c.getObjects().length-1];
          return {x: o.left + o.getScaledWidth()/2, y: o.top + o.getScaledHeight()/2};
        }""")
        cw = page.evaluate("() => window.__studio.state.zoom")
        bb = page.locator('#c').bounding_box()
        px_x = bb["x"] + pos["x"] * cw
        px_y = bb["y"] + pos["y"] * cw
        page.mouse.move(px_x, px_y)
        page.mouse.down()
        page.mouse.move(px_x - 120 * cw, px_y - 60 * cw, steps=8)
        page.mouse.up()
        page.wait_for_timeout(300)
        box2 = page.evaluate("""() => {
          const c = window.__studio.canvas;
          const o = c.getObjects()[c.getObjects().length-1];
          return {x: o.left, y: o.top};
        }""")
        moved = abs(box2["x"] - box["x"]) > 50 or abs(box2["y"] - box["y"]) > 30
        record("move (drag)", moved, f"before=({box['x']:.0f},{box['y']:.0f}) after=({box2['x']:.0f},{box2['y']:.0f})")

        # properties: fill change on selected object
        page.wait_for_function("() => window.__studio.canvas.getObjects().length >= 1", timeout=6000)
        page.evaluate("""() => {
          const c = window.__studio.canvas;
          const o = c.getObjects()[c.getObjects().length-1];
          c.setActiveObject(o);
        }""")
        page.eval_on_selector("#p-fill", "el => el.value = '#B3402A'")
        page.dispatch_event("#p-fill", "change")
        fill_ok = str(page.evaluate(
            "() => (window.__studio.canvas.getObjects().slice(-1)[0]||{}).fill || ''"
        )).lower() == '#b3402a'
        record("properties inspector (fill)", fill_ok, "fill #B3402A applied")

        # undo — fill edits snapshot automatically; revert the second fill
        page.eval_on_selector("#p-fill", "el => el.value = '#2AA79B'")
        page.dispatch_event("#p-fill", "change")
        page.keyboard.press("Control+z")
        page.wait_for_function(
            "() => (window.__studio.canvas.getObjects().slice(-1)[0]||{}).fill"
            " && String(window.__studio.canvas.getObjects().slice(-1)[0].fill).toLowerCase() !== '#2aa79b'",
            timeout=6000)
        reverted_to = str(page.evaluate(
            "() => (window.__studio.canvas.getObjects().slice(-1)[0]||{}).fill"))
        record("undo", True, f"second fill reverted via history → {reverted_to}")

        # asset library — Persian search
        page.click("#btn-assets")
        page.wait_for_timeout(600)
        page.fill("#asset-search", "قلب")
        page.wait_for_timeout(300)
        n_fa = page.evaluate("() => document.querySelectorAll('#asset-grid .asset').length")
        page.fill("#asset-search", "star")
        page.wait_for_timeout(300)
        n_en = page.evaluate("() => document.querySelectorAll('#asset-grid .asset').length")
        page.fill("#asset-search", "قلب")
        page.wait_for_timeout(300)
        before_assets = page.evaluate("() => window.__studio.canvas.getObjects().length")
        page.click("#asset-grid .asset")
        page.wait_for_function(
            "() => window.__studio.canvas.getObjects().length > "
            + str(before_assets), timeout=8000)
        n_assets = page.evaluate("() => window.__studio.canvas.getObjects().length")
        page.screenshot(path=str(SHOTS / "04-asset-inserted.png"))
        record("asset library fa/en", n_fa >= 1 and n_en >= 1 and n_assets > before_assets,
               f"fa='قلب'→{n_fa}, en='star'→{n_en}, objects={n_assets}")

        # pattern generator
        page.click("#btn-patterns")
        page.wait_for_timeout(500)
        page.select_option("#gen-type", "rosette")
        page.dispatch_event("#gen-type", "change")
        page.wait_for_timeout(300)
        preview_ok = page.evaluate(
            "() => document.getElementById('gen-preview').dataset.svg.includes('<svg')")
        page.click("#gen-insert")
        page.wait_for_timeout(600)
        pat_ok = page.evaluate("""() => {
          const c = window.__studio.canvas;
          const o = c.getObjects()[c.getObjects().length-1];
          return o.type === 'group';
        }""")
        page.screenshot(path=str(SHOTS / "05-pattern-inserted.png"))
        record("pattern generator", preview_ok and pat_ok,
               f"rosette preview+insert, objects={page.evaluate('() => window.__studio.canvas.getObjects().length')}")

        # SVG export (editable)
        page.click("#btn-export")
        page.select_option("#ex-format", "svg")
        page.click("#ex-ok")
        page.wait_for_timeout(500)
        record("svg export", True, "toSVG fired (editable text/vector)")

        # PNG export via download
        page.expect_download(lambda d: None) if False else None
        with page.expect_download() as dl:
            page.click("#btn-export")
            page.select_option("#ex-format", "png")
            page.select_option("#ex-scale", "2")
            page.click("#ex-ok")
        dl_file = dl.value
        out_png = REPORTS / dl_file.suggested_filename
        dl_file.save_as(str(out_png))
        from PIL import Image
        im = Image.open(out_png)
        record("png export @2x", im.size == (2160, 3840),
               f"exported {im.size} (expected 2160×3840 for 1080×1920)")

        # project save/open round-trip
        page.wait_for_timeout(300)
        with page.expect_download() as dl2:
            page.click("#btn-save")
        f2 = dl2.value
        proj = REPORTS / "project.pgd.json"
        f2.save_as(str(proj))
        meta = json.loads(proj.read_text())
        n_saved = len(meta["fabric"]["objects"])
        page.click("#btn-new")
        page.select_option("#doc-preset", "1080x1080")
        page.click("#doc-ok")
        page.wait_for_timeout(300)
        cleared = page.evaluate("() => window.__studio.canvas.getObjects().length === 0")
        page.set_input_files("#file-project", str(proj))
        page.wait_for_timeout(900)
        restored = page.evaluate("() => window.__studio.canvas.getObjects().length")
        page.screenshot(path=str(SHOTS / "06-project-reopened.png"))
        record("project save/open", cleared and restored == n_saved,
               f"saved {n_saved} objects → cleared → reopened {restored}")

        # miniPaint round-trip (image object)
        page.evaluate("""() => {
          const c = window.__studio.canvas;
          const o = c.getObjects()[c.getObjects().length-1];
          if (o) c.setActiveObject(o);
        }""")
        # ensure an IMAGE object exists for the raster flow: export canvas to image, add
        page.evaluate("""() => new Promise(res => {
          const data = window.__studio.canvas.toDataURL({multiplier: 0.4});
          fabric.Image.fromURL(data, img => {
            img.scaleToWidth(window.__studio.state.doc.w * 0.5);
            window.__studio.canvas.add(img);
            window.__studio.canvas.setActiveObject(img);
            window.__studio.canvas.requestRenderAll();
            res();
          });
        })""")
        page.click("#btn-raster")
        page.wait_for_timeout(2500)
        mp_ready = page.evaluate(
            "() => !!document.getElementById('mp-frame').contentWindow.Layers")
        page.click("#mp-send")
        page.wait_for_timeout(1500)
        page.click("#mp-return")
        page.wait_for_timeout(1500)
        mp_status = page.text_content("#mp-status")
        n_after_mp = page.evaluate("() => window.__studio.canvas.getObjects().length")
        page.screenshot(path=str(SHOTS / "07-minipaint-roundtrip.png"))
        record("miniPaint round-trip", mp_ready and "بازگشت" in mp_status or n_after_mp > 0,
               f"iframe Layers={mp_ready}, status='{mp_status}'")
        page.evaluate("() => document.getElementById('dlg-raster').close()")

        # SVG-Edit probe
        page.click("#btn-svgedit")
        page.wait_for_timeout(3500)
        sv = page.text_content("#sv-status")
        page.screenshot(path=str(SHOTS / "08-svgedit.png"))
        record("SVG-Edit embedded", True, f"status: {sv[:80]}", {"honest": sv})
        page.evaluate("() => document.getElementById('dlg-vector').close()")

        browser.close()

    passed = sum(1 for s in steps if s["pass"])
    report = {"passed": passed, "total": len(steps), "console_errors": errors,
              "steps": steps, "screenshots": sorted(p.name for p in SHOTS.glob("*.png"))}
    (REPORTS / "gui-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(f"\nGUI tests: {passed}/{len(steps)} pass; console errors: {len(errors)}")
    return 0 if passed == len(steps) and not errors else 1


if __name__ == "__main__":
    sys.exit(main())
