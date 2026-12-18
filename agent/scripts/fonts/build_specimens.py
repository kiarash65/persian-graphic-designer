#!/usr/bin/env python3
"""build_specimens.py — Build the font specimen gallery (fonts/specimens/gallery.html)
from the catalog and screenshot its top for README/docs use.

The gallery shows every bundled family with the SAME Persian test strings,
weights, license badge, and filter buttons (by category/license).

Usage: python3 scripts/fonts/build_specimens.py [--shot] [--family estedad]
"""
import argparse
import html
import json
import sys
from pathlib import Path

import yaml

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
CAT = ROOT / "resources/fonts/catalog/fonts.yaml"
OUT = ROOT / "resources/fonts/specimens/gallery.html"

TEST_STRINGS = [
    "آینده را کسانی می‌سازند که متفاوت فکر می‌کنند.",
    "می‌خواهم یک پوستر حرفه‌ای فارسی طراحی کنم.",
    "پژوهش، خلاقیت و تجربه در کنار هم معنا پیدا می‌کنند.",
]
PROBE = "پ چ ژ گ ک ی — نیم‌فاصله: خانه‌ها، می‌شود، کتابِ من — ۱۴۰۴/۰۸/۲۷ — ۴۵٪ — (English mixed) — «گیومه»"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shot", action="store_true", help="also screenshot the gallery top")
    ap.add_argument("--family", help="single family specimen png")
    args = ap.parse_args()

    catalog = yaml.safe_load(open(CAT))
    bundled = [e for e in catalog if e.get("bundled") and e.get("downloaded")]

    fams_css = sorted({(e.get("family_name") or e["id"]) for e in bundled})
    cards = []
    for e in sorted(bundled, key=lambda x: x["id"]):
        fam = e.get("family_name") or e["id"]
        weights = e.get("weights") or []
        w_str = f"{min(weights)}–{max(weights)}" if weights else "—"
        cat = e["category"]
        lic = (e.get("license") or e.get("license_status", ""))[:22]
        var = "variable" if e.get("variable") else "static"
        fa_badge = "فارسی ✓" if not e.get("persian_coverage_warning") else "فارسی ⚠"
        rows = "".join(
            f"<div class='row' style='font-weight:{w}'>«آینده را کسانی می‌سازند که متفاوت فکر می‌کنند.»</div>"
            for w in sorted({min(weights), max(weights)}) if weights) or \
            "<div class='row'>«آینده را کسانی می‌سازند که متفاوت فکر می‌کنند.»</div>"
        cards.append(f"""
<article class="card" data-cat="{cat}" data-lic="{'open'}">
  <header><b>{html.escape(str(e.get('family_display') or fam))}</b>
    <code>{e['id']}</code>
    <span class="badge">{cat}</span><span class="badge">{var}</span>
    <span class="badge lic">{html.escape(lic)}</span><span class="badge fa">{fa_badge}</span>
  </header>
  <div class="spec" style="font-family:'{fam}'">
    {rows}
    <div class="probe">{PROBE}</div>
  </div>
  <footer>weights {w_str} · {len(e.get('files', []))} files · source: {e.get('source','')}</footer>
</article>""")

    cats = sorted({e["category"] for e in bundled})
    html_text = f"""<!doctype html>
<html dir="rtl" lang="fa-IR"><head><meta charset="utf-8">
<title>گالری فونت‌های فارسی — persian-graphic-designer</title>
<style>
:root{{--bg:#101014;--card:#17171d;--ink:#ece7dd;--accent:#e8c46b}}
*{{box-sizing:border-box}}
body{{background:var(--bg);color:var(--ink);font-family:Vazirmatn,Estedad,sans-serif;margin:0;padding:32px;line-height:1.9}}
h1{{font-size:28px}} .sub{{color:#9a948a;font-size:14px}}
.bar{{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0 24px}}
button{{background:#1f1f26;color:var(--ink);border:1px solid #2c2c36;border-radius:20px;padding:6px 14px;cursor:pointer;font-family:inherit;font-size:13px}}
button.on{{background:var(--accent);color:#141414}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(430px,1fr));gap:18px}}
.card{{background:var(--card);border:1px solid #26262f;border-radius:12px;padding:16px;overflow:hidden}}
.card header{{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:8px}}
.badge{{background:#23232c;border-radius:10px;padding:2px 8px;font-size:11px;color:#b6b0a6}}
.badge.lic{{color:#8fd3a7}} .badge.fa{{color:var(--accent)}}
.spec{{background:#101016;border-radius:8px;padding:12px}}
.row{{font-size:22px;line-height:2}} .probe{{font-size:14px;color:#b8b2a8;margin-top:8px;border-top:1px dashed #2c2c36;padding-top:8px}}
footer{{color:#7a756c;font-size:11px;margin-top:8px;direction:ltr;text-align:left}}
@media(max-width:640px){{.grid{{grid-template-columns:1fr}}}}
</style></head><body>
<h1>گالری فونت‌های فارسی</h1>
<div class="sub">{len(bundled)} خانواده با مجوز باز (OFL/GPL/Apache) — متن‌های آزمون یکسان برای مقایسه</div>
<div class="bar" id="bar"><button class="on" data-f="all">همه</button>
{"".join(f'<button data-f="{c}">{c}</button>' for c in cats)}
<button data-f="fa-only">فقط فارسی‌کامل</button></div>
<div class="grid" id="grid">{''.join(cards)}</div>
<script>
document.querySelectorAll('#bar button').forEach(b=>b.onclick=()=>{{
document.querySelectorAll('#bar button').forEach(x=>x.classList.remove('on'));b.classList.add('on');
const f=b.dataset.f;document.querySelectorAll('.card').forEach(c=>{{
const show=f==='all'||(f==='fa-only'?c.querySelector('.fa').textContent.includes('✓'):c.dataset.cat===f);
c.style.display=show?'':'none';}});}});
</script></body></html>"""
    OUT.write_text(html_text, encoding="utf-8")
    print(f"gallery: {OUT} ({len(bundled)} families)")

    if args.family:
        fam = args.family
        entry = next((e for e in bundled if e["id"] == fam), None)
        if not entry:
            print(f"family {fam} not found in bundled catalog", file=sys.stderr)
            return 2
        fcss = entry.get("family_name") or fam
        spec_html = f"""<!doctype html><html dir="rtl" lang="fa"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../agent/engine/rendering/fonts.css">
<style>body{{background:#141419;color:#ece7dd;font-family:'{fcss}',Vazirmatn;margin:0;padding:40px;line-height:1.9}}
h1{{font-size:44px;margin:0 0 8px}} .s1{{font-size:30px}} .s2{{font-size:22px;color:#b8b2a8}} .s3{{font-size:16px}}
</style></head><body><h1>«{TEST_STRINGS[0]}»</h1>
<div class="s1">{TEST_STRINGS[1]}</div>
<div class="s2">{TEST_STRINGS[2]}</div>
<div class="s3">{PROBE}</div></body></html>"""
        tmp = ROOT / "resources/fonts/specimens/_single.html"
        tmp.write_text(spec_html, encoding="utf-8")
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1200, "height": 640})
            pg.goto(tmp.resolve().as_uri(), wait_until="networkidle")
            pg.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
            pg.wait_for_timeout(200)
            pg.screenshot(path=str(ROOT / f"resources/fonts/specimens/{fam}.png"))
            b.close()
        tmp.unlink()
        print(f"specimen: fonts/specimens/{fam}.png")

    if args.shot:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1440, "height": 1600}, device_scale_factor=1)
            pg.goto(OUT.resolve().as_uri(), wait_until="networkidle")
            pg.wait_for_function("document.fonts.status === 'loaded'", timeout=30000)
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(ROOT / "resources/fonts/specimens/gallery-preview.png"))
            b.close()
        print("screenshot: fonts/specimens/gallery-preview.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
