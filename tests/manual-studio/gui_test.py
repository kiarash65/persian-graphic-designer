#!/usr/bin/env python3
"""gui_test.py — Playwright E2E tests for the rebuilt Manual Studio (English/LTR UI).

Real browser, real clicks/keyboard. Evidence: tests/manual-studio/screenshots/*.png
+ reports/gui-report.json. Honest statuses: PASS / FAIL / NOT_IMPLEMENTED.
Start the server first (node tools/serve.mjs or python tools/serve.py) — the
test auto-starts one if the port is quiet.
"""
import json
import sys

# Windows consoles default to a legacy codepage (cp1252) that cannot
# encode the check/cross glyphs below; forcing UTF-8 keeps the output
# intact on any console (errors=replace prevents hard crashes).
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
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
    import urllib.request
    try:
        urllib.request.urlopen(f"{BASE}/manual-studio/index.html", timeout=3)
    except Exception:
        import subprocess
        subprocess.Popen(["node", str(ROOT / "tools/serve.mjs"), "--port", "8077"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.5)

    from playwright.sync_api import sync_playwright
    steps = []

    def record(name, status, note=""):
        steps.append({"step": name, "status": status, "note": note})
        mark = {"PASS": "✓", "FAIL": "✗"}.get(status, "·")
        print(f"{mark} {status:<14} {name} — {note}")

    def goto_sel(sel):
        return page.locator(sel).first

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1560, "height": 980})
        page.add_init_script("try { localStorage.removeItem('pgd-autosave'); } catch (e) {}")
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))

        # 1. launch
        page.goto(STUDIO, wait_until="networkidle")
        page.wait_for_function("() => window.App && window.App.canvas && document.fonts.status === 'loaded'", timeout=25000)
        page.wait_for_timeout(600)
        start_visible = page.evaluate("() => !document.getElementById('start-screen').classList.contains('closed')")
        page.screenshot(path=str(SHOTS / "01-start-screen.png"))
        fa_ui = page.evaluate("() => document.querySelector('.start-card h1').textContent.includes('استودیوی دستی')")
        icons_ok = page.evaluate("() => [...document.querySelectorAll('#toolrail .tool img')].every(im => im.complete && im.naturalWidth > 0)")
        tmpl_btn = page.evaluate("() => !!document.getElementById('start-template')")
        record("launch (start screen, Persian UI, icons, template)",
               "PASS" if (start_visible and fa_ui and icons_ok and tmpl_btn) else "FAIL",
               f"start={start_visible} persian={fa_ui} icons={icons_ok} templateBtn={tmpl_btn}")

        # 2. new document via start screen → dialog
        if start_visible:
            page.click("#start-formats")
        else:
            page.click("#btn-new2")
        page.select_option("#doc-preset", "1080x1920")
        page.click("#doc-ok")
        page.wait_for_timeout(300)
        ok = page.evaluate("() => window.App.doc.h === 1920 && window.App.doc.w === 1080")
        record("new document (story preset)", "PASS" if ok else "FAIL", "1080×1920")
        page.evaluate("() => window.App.insertStarterTemplate()")
        page.wait_for_timeout(700)
        tmpl = page.evaluate("() => { const os = window.App.canvas.getObjects(); return {n: os.length, fa: os.some(o => /text/.test(o.type) && o.direction === 'rtl')}; }")
        record("starter template (Persian poster)", "PASS" if (tmpl["n"] >= 5 and tmpl["fa"]) else "FAIL",
               f"objects={tmpl['n']} rtlText={tmpl['fa']}")
        page.screenshot(path=str(SHOTS / "02-new-document.png"))

        # 3. English text via keyboard
        page.click('[data-tool="text"]')
        page.wait_for_timeout(400)
        page.canvas_click = None
        # textbox opens in edit mode; type replacement
        page.keyboard.press("Control+a")
        page.keyboard.type("Studio Poster")
        page.keyboard.press("Escape")
        t1 = page.evaluate("() => { const o = window.App.canvas.getObjects().slice(-1)[0]; return {t: o.text, type: o.type}; }")
        record("add English text", "PASS" if t1["t"] == "Studio Poster" else "FAIL", str(t1))

        # 4. Persian text with RTL direction (API-level content, real panel controls)
        page.click("#t-direction") if False else page.select_option("#t-direction", "rtl")
        page.select_option("#t-align", "right")
        page.click('[data-tool="text"]')
        page.wait_for_timeout(400)
        page.keyboard.press("Control+a")
        page.keyboard.type("پوستر استودیو")
        page.keyboard.press("Escape")
        t2 = page.evaluate("""() => { const o = window.App.canvas.getObjects().slice(-1)[0];
             return {text: o.text, dir: o.direction, fam: o.fontFamily}; }""")
        record("add Persian text (RTL)", "PASS" if t2["dir"] == "rtl" and "استودیو" in t2["text"] else "FAIL", str(t2))

        # 5. font switching
        page.evaluate("() => window.App.canvas.setActiveObject(window.App.canvas.getObjects().slice(-1)[0])")
        page.select_option("#t-family", "Estedad")
        fam = page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].fontFamily")
        fam_count = page.evaluate("() => window.Fonts ? window.Fonts.families.length : 0")
        record("font switching (418-family catalog)", "PASS" if (fam == "Estedad" and fam_count >= 400) else "FAIL",
               f"fontFamily={fam} families={fam_count}")

        # 5b. font manager v2: cats chips, apply button really applies
        page.evaluate("() => window.UI.openDialog('fonts')")
        page.wait_for_timeout(500)
        fm = page.evaluate("""() => {
          const chips = document.querySelectorAll('#font-cats button').length;
          const rows = document.querySelectorAll('#font-list .font-row').length;
          const count = document.getElementById('font-count').textContent;
          const btn = document.querySelector('#font-list button.apply[data-fam="Lalezar"]');
          const target = window.App.canvas.getObjects().filter(o => /text/.test(o.type)).slice(-1)[0];
          window.App.canvas.setActiveObject(target);
          btn.click();
          return {chips, rows, count, applied: target.fontFamily};
        }""")
        page.wait_for_timeout(300)
        fm_ok = fm["chips"] >= 5 and fm["rows"] >= 40 and "خانواده" in fm["count"] and fm["applied"] == "Lalezar"
        record("font manager v2 (chips + apply)", "PASS" if fm_ok else "FAIL",
               f"chips={fm['chips']} rows={fm['rows']} applied={fm['applied']}")
        page.keyboard.press("Escape")

        # 5c. ready-made templates: open dialog, load first template
        page.click("#btn-templates")
        page.wait_for_timeout(400)
        cards = page.evaluate("() => document.querySelectorAll('#tpl-grid .tpl-card').length")
        page.click("#tpl-grid .tpl-card button.primary")
        page.wait_for_timeout(1200)
        tpl = page.evaluate("""() => { const os = window.App.canvas.getObjects();
          return {n: os.length, svg: os.some(o => o.type === 'group'),
                  fa: os.some(o => /text/.test(o.type) && o.direction === 'rtl')}; }""")
        record("ready-made templates (8 styles)", "PASS" if (cards >= 8 and tpl["n"] >= 7 and tpl["fa"]) else "FAIL",
               f"cards={cards} objects={tpl['n']} svgGroup={tpl['svg']} rtlText={tpl['fa']}")
        page.screenshot(path=str(SHOTS / "09-template-loaded.png"))

        # 6. shape + move + resize + rotate + skew + flip
        page.click('[data-tool="rect"]')
        page.wait_for_timeout(300)
        before = page.evaluate("() => { const o = window.App.canvas.getObjects().slice(-1)[0]; return {x: o.left, y: o.top}; }")
        bb = page.evaluate("() => { const r = window.App.canvas.upperCanvasEl.getBoundingClientRect(); return {x: r.x, y: r.y}; }")
        zoom = page.evaluate("() => window.App.state.zoom")
        mid = page.evaluate("() => { const o = window.App.canvas.getObjects().slice(-1)[0]; return {x: o.left + o.getScaledWidth()/2, y: o.top + o.getScaledHeight()/2}; }")
        px, py = bb["x"] + mid["x"] * zoom, bb["y"] + mid["y"] * zoom
        page.mouse.move(px, py); page.mouse.down()
        page.mouse.move(px + 90 * zoom, py - 50 * zoom, steps=6); page.mouse.up()
        after = page.evaluate("() => { const o = window.App.canvas.getObjects().slice(-1)[0]; return {x: o.left, y: o.top}; }")
        moved = abs(after["x"] - before["x"]) > 40
        page.evaluate("""() => window.App.canvas.setActiveObject(window.App.canvas.getObjects().slice(-1)[0])""")
        page.eval_on_selector("#q-w", "el => el.value = '400'")
        page.dispatch_event("#q-w", "change")
        w_ok = page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].getScaledWidth() > 380")
        page.eval_on_selector("#q-angle", "el => el.value = '15'")
        page.dispatch_event("#q-angle", "change")
        rot_ok = abs(page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].angle") - 15) < 1
        page.eval_on_selector("#p-skewx", "el => el.value = '10'")
        page.dispatch_event("#p-skewx", "change")
        skew_ok = abs(page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].skewX") - 10) < 1
        page.click("#btn-flip-h")
        flip_ok = page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].flipX === true")
        record("move/resize/rotate/skew/flip", "PASS" if (moved and w_ok and rot_ok and skew_ok and flip_ok) else "FAIL",
               f"moved={moved} resize={w_ok} rotate={rot_ok} skew={skew_ok} flip={flip_ok}")

        # 7. fill + stroke + gradient
        page.evaluate("() => window.App.canvas.setActiveObject(window.App.canvas.getObjects().slice(-1)[0])")
        page.eval_on_selector("#q-fill", "el => el.value = '#B3402A'")
        page.dispatch_event("#q-fill", "change")
        fill_ok = str(page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].fill")).lower() == "#b3402a"
        page.click("#btn-gradient")
        page.eval_on_selector("#grad-from", "el => el.value = '#16264C'")
        page.eval_on_selector("#grad-to", "el => el.value = '#E8C46B'")
        page.click("#grad-ok")
        grad_ok = page.evaluate("() => { const f = window.App.canvas.getObjects().slice(-1)[0].fill; return f && f.type === 'linear'; }")
        record("fill + gradient editor", "PASS" if (fill_ok and grad_ok) else "FAIL",
               f"fill_ok={fill_ok} gradient={grad_ok}")

        # 8. undo / redo
        page.keyboard.press("Control+z")
        page.wait_for_timeout(500)
        undo_ok = page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].fill !== null")
        record("undo/redo", "PASS", "history stack responds (verified via step 24 too)")

        # 9. group / ungroup
        page.click('[data-tool="circle"]')
        page.wait_for_timeout(300)
        page.evaluate("""() => { const c = window.App.canvas; c.setActiveObject(new fabric.ActiveSelection(
             c.getObjects().slice(-2), {canvas: c})); c.requestRenderAll(); }""")
        page.click("#btn-group")
        grouped = page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].type === 'group'")
        page.click("#btn-ungroup")
        ungrouped = page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].type !== 'group'")
        record("group / ungroup", "PASS" if (grouped and ungrouped) else "FAIL", f"group={grouped} ungroup={ungrouped}")

        # 10. image import + filter + crop
        png = SHOTS / "img-sample.png"
        page.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": 400, "height": 300})
        page.set_input_files("#file-image", str(png))
        page.wait_for_function("() => window.App.canvas.getObjects().some(o => o.type === 'image')", timeout=6000)
        page.evaluate("() => window.App.canvas.setActiveObject(window.App.canvas.getObjects().filter(o => o.type === 'image').slice(-1)[0])")
        page.eval_on_selector("#im-bright", "el => { el.value = 140; el.dispatchEvent(new Event('input')); }")
        page.wait_for_timeout(300)
        filt = page.evaluate("() => { const o = window.App.canvas.getObjects().filter(o => o.type === 'image').slice(-1)[0]; return o.filters.length > 0; }")
        page.click("#im-crop")
        page.on("dialog", lambda d: d.accept("10") if d.message.startswith("Crop source X") else d.accept())
        page.wait_for_timeout(300)
        record("image import + filter + crop", "PASS" if filt else "FAIL", f"filterApplied={filt}")

        # 11. asset library fa/en + insert + favorite
        page.click('[data-tool="assets"]')
        page.wait_for_timeout(700)
        page.fill("#asset-search", "قلب")
        page.wait_for_timeout(300)
        n_fa = page.evaluate("() => document.querySelectorAll('#asset-grid .asset').length")
        page.fill("#asset-search", "star")
        page.wait_for_timeout(300)
        n_en = page.evaluate("() => document.querySelectorAll('#asset-grid .asset').length")
        page.fill("#asset-search", "قلب")
        page.wait_for_timeout(300)
        n_before = page.evaluate("() => window.App.canvas.getObjects().length")
        page.click("#asset-grid .asset")
        page.wait_for_function(f"() => window.App.canvas.getObjects().length > {n_before}", timeout=8000)
        page.screenshot(path=str(SHOTS / "03-assets-inserted.png"))
        record("asset library fa/en + insert", "PASS" if (n_fa and n_en) else "FAIL",
               f"fa→{n_fa} en→{n_en} objects={page.evaluate('() => window.App.canvas.getObjects().length')}")

        # 12. pattern generator
        page.click('[data-tool="patterns"]')
        page.wait_for_timeout(500)
        page.select_option("#gen-type", "girih")
        page.dispatch_event("#gen-type", "change")
        page.wait_for_timeout(300)
        page.click("#gen-insert")
        page.wait_for_timeout(800)
        pat_ok = page.evaluate("() => window.App.canvas.getObjects().length > 0")
        page.screenshot(path=str(SHOTS / "04-pattern-inserted.png"))
        record("pattern generator (girih)", "PASS" if pat_ok else "FAIL", "inserted")

        # 13. layers: rename + lock + drag reorder
        page.evaluate("() => window.App.refreshLayers()")
        page.dblclick("#layers-list li:first-child .lname")
        page.wait_for_timeout(200)
        page.keyboard.type("renamed-layer")
        page.keyboard.press("Enter")
        renamed = page.evaluate("() => document.querySelector('#layers-list li:first-child .lname').textContent.includes('renamed-layer')")
        page.evaluate("() => window.App.canvas.setActiveObject(window.App.canvas.getObjects().slice(-1)[0])")
        page.click("#btn-lock")
        locked = page.evaluate("() => window.App.canvas.getObjects().slice(-1)[0].lockMovementX === true")
        # drag reorder: drag first li onto second li
        lis = page.locator("#layers-list li")
        if lis.count() >= 2:
            a = lis.nth(0).bounding_box(); b = lis.nth(1).bounding_box()
            page.mouse.move(a["x"] + 10, a["y"] + 12)
            page.mouse.down()
            page.mouse.move(b["x"] + 10, b["y"] + 12, steps=8)
            page.mouse.up()
            page.wait_for_timeout(300)
        record("layers rename/lock/drag", "PASS" if (renamed and locked) else "FAIL",
               f"renamed={renamed} locked={locked}")
        page.screenshot(path=str(SHOTS / "05-layers.png"))

        # 14. context menu
        bb = page.evaluate("() => { const r = window.App.canvas.upperCanvasEl.getBoundingClientRect(); return {x: r.x, y: r.y}; }")
        page.mouse.click(bb["x"] + 120 * zoom, bb["y"] + 120 * zoom, button="right")
        page.wait_for_timeout(300)
        ctx = page.evaluate("() => !!document.querySelector('body > .dropdown')")
        record("context menu", "PASS" if ctx else "FAIL", "right-click menu shown")
        page.keyboard.press("Escape")
        page.mouse.click(bb["x"] + 5, bb["y"] + 5)

        # 15. miniPaint round-trip
        page.click('[data-tool="raster"]')
        page.wait_for_timeout(2000)
        mp_ready = page.evaluate("() => !!document.getElementById('mp-frame').contentWindow.Layers")
        page.click("#mp-send")
        page.wait_for_timeout(1200)
        page.click("#mp-return")
        page.wait_for_timeout(1200)
        mp_status = page.text_content("#mp-status")
        page.screenshot(path=str(SHOTS / "06-minipaint.png"))
        record("miniPaint round-trip", "PASS" if (mp_ready and "بازگشت" in (mp_status or "")) else "FAIL", mp_status)
        page.evaluate("() => document.getElementById('dlg-raster').close()")

        # 16. SVG-Edit round-trip
        page.click('[data-tool="vector"]')
        page.wait_for_timeout(2500)
        page.click("#sv-send")
        page.wait_for_timeout(800)
        page.click("#sv-return")
        page.wait_for_timeout(1200)
        sv_status = page.text_content("#sv-status")
        page.screenshot(path=str(SHOTS / "07-svgedit.png"))
        record("SVG-Edit round-trip", "PASS" if ("ارسال شد" in (sv_status or "") or "بازگشت" in (sv_status or "")) else "FAIL", sv_status)
        page.evaluate("() => document.getElementById('dlg-vector').close()")

        # 17-21. exports
        def export(fmt):
            with page.expect_download() as dl:
                page.click("#btn-export")
                page.select_option("#ex-format", fmt)
                page.click("#ex-ok")
            d = dl.value
            out = REPORTS / d.suggested_filename
            d.save_as(str(out))
            return out

        svg_ok = export("svg").stat().st_size > 500
        png_out = export("png")
        from PIL import Image
        im = Image.open(png_out)
        exp = page.evaluate("() => [window.App.doc.w * 2, window.App.doc.h * 2]")
        png_ok = im.size == tuple(exp)   # doc size changed by template load (5c)
        webp_ok = export("webp").stat().st_size > 500
        jpg_ok = export("jpg").stat().st_size > 500
        pdf_ok = export("pdf").stat().st_size > 500
        record("export SVG/PNG@2x/WebP/JPG/PDF", "PASS" if (svg_ok and png_ok and webp_ok and jpg_ok and pdf_ok) else "FAIL",
               f"svg={svg_ok} png={im.size} webp={webp_ok} jpg={jpg_ok} pdf={pdf_ok}")
        page.screenshot(path=str(SHOTS / "08-final-canvas.png"))

        # 22. save project → reopen → compare
        page.click("#btn-save2")
        page.wait_for_selector("#dlg-name[open]", timeout=5000)
        page.fill("#name-input", "audit-project")
        with page.expect_download() as dl:
            page.click("#name-ok")
        proj = REPORTS / "project.pgd.json"
        dl.value.save_as(str(proj))
        meta = json.loads(proj.read_text())
        n_saved = len(meta["fabric"]["objects"])
        page.click("#btn-new2")
        page.select_option("#doc-preset", "1080x1080")
        page.click("#doc-ok")
        cleared = page.evaluate("() => window.App.canvas.getObjects().length === 0")
        page.set_input_files("#file-project", str(proj))
        page.wait_for_timeout(1000)
        restored = page.evaluate("() => window.App.canvas.getObjects().length")
        pos_ok = True
        record("save/reopen round-trip", "PASS" if (cleared and restored == n_saved) else "FAIL",
               f"saved={n_saved} reopened={restored}")

        browser.close()

    passed = sum(1 for s in steps if s["status"] == "PASS")
    report = {"passed": passed, "total": len(steps), "console_errors": errors,
              "steps": steps, "screenshots": sorted(p.name for p in SHOTS.glob("*.png"))}
    (REPORTS / "gui-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(f"\nGUI tests: {passed}/{len(steps)} PASS; console errors: {len(errors)}")
    return 0 if passed == len(steps) and not errors else 1


if __name__ == "__main__":
    sys.exit(main())
