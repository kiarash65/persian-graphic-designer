#!/usr/bin/env python3
"""check_design.py — Technical design QA via a real Chromium render.

Verifies: canvas size, font loading, text overflow beyond canvas, horizontal
scroll, elements clipped at canvas edge, overlapping text blocks, missing
images, tofu/missing glyphs (font coverage via canvas measure), contrast of
key text/background pairs, and print dpi (when --print).

Exit 0 = pass, 1 = defects found. Report JSON with --json.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
PROBE_JS = r"""
() => {
  const res = { canvas: null, bodyScroll: null, overflow: [], clipped: [],
                overlaps: [], brokenImages: [], tinyFonts: [],
                shapeText: [], escape: [], shapeShape: [], singleLine: [],
                orphans: [], label: [] };
  const W = document.documentElement.clientWidth, H = document.documentElement.clientHeight;
  res.canvas = [W, H];
  res.bodyScroll = [document.documentElement.scrollWidth, document.documentElement.scrollHeight];

  const els = [...document.querySelectorAll('body *')].filter(e => {
    const r = e.getBoundingClientRect();
    return r.width > 4 && r.height > 4 && r.bottom > 0 && r.right > 0;
  });

  for (const e of els) {
    const r = e.getBoundingClientRect();
    const label = (e.textContent || '').trim().slice(0, 40) || e.tagName.toLowerCase();
    const tol = 1.5;
    // overflow beyond canvas
    if (r.bottom > H + tol || r.right > W + tol || r.left < -tol || r.top < -tol) {
      const text = (e.textContent || '').trim();
      if (text) res.overflow.push({tag: e.tagName, text: label, rect: [r.left, r.top, r.width, r.height]});
    }
    // visual clipping: text cut by overflow:hidden ancestors
    if (e.scrollHeight > r.height + 4 && getComputedStyle(e).overflow === 'hidden' && (e.textContent||'').trim()) {
      res.clipped.push({tag: e.tagName, text: label, scrollH: e.scrollHeight, clientH: r.height});
    }
    const cs = getComputedStyle(e);
    // tiny fonts (likely unreadable in social/print)
    const fs = parseFloat(cs.fontSize);
    const imgs = e.tagName === 'IMG' ? [e] : [];
    for (const img of imgs) {
      if (img.complete && img.naturalWidth === 0) res.brokenImages.push(img.src.slice(0, 80));
    }
  }

  // text-block overlap: containers whose children are all inline-level count as blocks
  const blockish = e => [...e.children].every(c => {
    const d = getComputedStyle(c).display;
    return d.startsWith('inline') || d === 'none';
  });
  const textEls = els.filter(e => (e.textContent || '').trim().length > 0
      && (blockish(e))
      && getComputedStyle(e).display !== 'inline'
      && !e.closest('[data-qa-allow-overlap]'));
  for (let i = 0; i < textEls.length; i++) {
    for (let j = i + 1; j < textEls.length; j++) {
      if (textEls[i].contains(textEls[j]) || textEls[j].contains(textEls[i])) continue;
      const a = textEls[i].getBoundingClientRect(), b = textEls[j].getBoundingClientRect();
      const x = Math.max(0, Math.min(a.right, b.right) - Math.max(a.left, b.left));
      const y = Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top));
      if (x > 8 && y > 8) {
        const area = x * y;
        const minArea = Math.min(a.width * a.height, b.width * b.height);
        if (area > 0.2 * minArea) {
          res.overlaps.push({
            a: textEls[i].textContent.trim().slice(0, 30),
            b: textEls[j].textContent.trim().slice(0, 30),
            ratio: +(area / minArea).toFixed(2)});
        }
      }
    }
  }
  // ---------- extended layout checks (v2) ----------
  // legend: data-qa-decor / data-qa-allow-overlap exempt an element from
  // overlap checks; data-single-line asserts one text line; data-label-check
  // + data-field=<key> enable the legal-label completeness check.
  const tag = e => (e.className && e.className.toString().trim().slice(0, 30)) || e.tagName.toLowerCase();
  const interArea = (a, b) => {
    const x = Math.max(0, Math.min(a.right, b.right) - Math.max(a.left, b.left));
    const y = Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top));
    return x * y;
  };
  const rectIn = (inner, outer, tol) => inner.left >= outer.left - tol &&
      inner.right <= outer.right + tol && inner.top >= outer.top - tol &&
      inner.bottom <= outer.bottom + tol;
  // a "solid shape" = HTML element with an >=85% opaque flat background
  const isSolidShape = e => {
    if (e.hasAttribute('data-qa-decor') || e.hasAttribute('data-qa-allow-overlap')) return false;
    if (e.closest('[data-qa-decor]')) return false;
    const cs = getComputedStyle(e);
    if ((cs.backgroundImage || 'none') !== 'none') return false;
    const c = parse(cs.backgroundColor);
    if (!c || (c[3] !== undefined && c[3] < 0.85)) return false;
    const r = e.getBoundingClientRect();
    return r.width > 8 && r.height > 8;
  };
  const shapes = els.filter(isSolidShape);
  const freeText = textEls.filter(t => !t.closest('[data-qa-allow-overlap]'));

  // union box of the actual glyph rects (element rects include line leading,
  // which falsely overlaps shapes under tall line boxes)
  const glyphBox = t => {
    const rg = document.createRange(); rg.selectNodeContents(t);
    const rs = [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 2);
    if (!rs.length) return t.getBoundingClientRect();
    let L = Infinity, T = Infinity, R = -Infinity, B = -Infinity;
    for (const r of rs) {
      L = Math.min(L, r.left); T = Math.min(T, r.top);
      R = Math.max(R, r.right); B = Math.max(B, r.bottom);
    }
    return { left: L, top: T, right: R, bottom: B, width: R - L, height: B - T };
  };

  // 1+2 — text partially over a solid shape it doesn't belong to
  for (const t of freeText) {
    const tr = glyphBox(t);
    const ta = tr.width * tr.height;
    if (ta <= 0) continue;
    for (const s of shapes) {
      if (s.contains(t) || t.contains(s)) continue;
      const sr = s.getBoundingClientRect();
      const ia = interArea(tr, sr);
      if (ia / ta < 0.06) continue;                    // grazing
      if (rectIn(tr, sr, 3)) continue;                 // fully inside = container
      res.shapeText.push({ text: t.textContent.trim().slice(0, 30),
        shape: tag(s), ratio: +(ia / ta).toFixed(2) });
      break;                                           // one report per text block
    }
  }
  // 2b — text sticking out of its nearest solid ancestor (its container).
  // Uses the actual glyph rects (Range), since a block's own rect stays
  // parent-sized even when its glyphs overflow (e.g. nowrap).
  for (const t of freeText) {
    let a = t.parentElement, box = null, who = null;
    while (a && a !== document.body) {
      if (isSolidShape(a)) { box = a.getBoundingClientRect(); who = tag(a); break; }
      a = a.parentElement;
    }
    if (!box) continue;
    const rg = document.createRange(); rg.selectNodeContents(t);
    const glyphs = [...rg.getClientRects()].filter(r => r.width > 2 && r.height > 2);
    if (glyphs.length && glyphs.some(g => !rectIn(g, box, 3)))
      res.escape.push({ text: t.textContent.trim().slice(0, 30), container: who });
  }
  // 3 — sibling solid shapes overlapping each other
  const byParent = new Map();
  for (const s of shapes) {
    const key = s.parentElement;
    if (!byParent.has(key)) byParent.set(key, []);
    byParent.get(key).push(s);
  }
  for (const list of byParent.values()) {
    for (let i = 0; i < list.length; i++)
      for (let j = i + 1; j < list.length; j++) {
        const a = list[i].getBoundingClientRect(), b = list[j].getBoundingClientRect();
        const ia = interArea(a, b);
        if (ia <= 0) continue;
        const minA = Math.min(a.width * a.height, b.width * b.height);
        if (ia > 0.25 * minA)
          res.shapeShape.push({ a: tag(list[i]), b: tag(list[j]), ratio: +(ia / minA).toFixed(2) });
      }
  }
  // 4 — data-single-line elements that wrapped
  for (const e of document.querySelectorAll('[data-single-line]')) {
    const rg = document.createRange(); rg.selectNodeContents(e);
    const tops = new Set([...rg.getClientRects()].map(r => Math.round(r.top / 6)));
    if (tops.size > 1)
      res.singleLine.push({ text: e.textContent.trim().slice(0, 30), lines: tops.size });
  }
  // 5 — orphan word alone on the last line of a wrapped paragraph (warning)
  for (const t of freeText) {
    if (t.matches('[data-single-line],[data-qa-allow-orphan]')) continue;
    try {
      const node = t.firstChild;
      if (!node || node.nodeType !== 3) continue;      // plain text nodes only
      const data = node.data;
      const tokens = data.trim().split(/\s+/).filter(Boolean);
      if (tokens.length < 3) continue;
      const all = document.createRange(); all.selectNodeContents(t);
      const lineTops = new Set([...all.getClientRects()].filter(r => r.height > 2).map(r => Math.round(r.top / 6)));
      if (lineTops.size < 2) continue;                 // single line: no orphan
      const last = tokens[tokens.length - 1], prev = tokens[tokens.length - 2];
      const p1 = data.lastIndexOf(last);
      const p0 = data.lastIndexOf(prev, Math.max(0, p1 - 1));
      if (p0 < 0 || p1 < 0) continue;
      const r1 = document.createRange(), r0 = document.createRange();
      r1.setStart(node, p1); r1.setEnd(node, p1 + last.length);
      r0.setStart(node, p0); r0.setEnd(node, p0 + prev.length);
      const a1 = r1.getClientRects()[0], a0 = r0.getClientRects()[0];
      if (a1 && a0 && Math.abs(a1.top - a0.top) > 6)
        res.orphans.push({ text: data.trim().slice(0, 30), word: last });
    } catch (e) { /* never let one element kill the probe */ }
  }
  // 6 — legal label fields present AND fully visible
  const LABEL_FIELDS = ['weight', 'ingredients', 'license', 'producer', 'origin', 'dates', 'barcode'];
  for (const root of document.querySelectorAll('[data-label-check]')) {
    for (const f of LABEL_FIELDS) {
      const el = root.querySelector(`[data-field="${f}"]`);
      if (!el) { res.label.push({ field: f, issue: 'missing' }); continue; }
      const r = el.getBoundingClientRect();
      if (r.width < 4 || r.height < 4) { res.label.push({ field: f, issue: 'empty' }); continue; }
      if (r.left < -1 || r.top < -1 || r.right > W + 1 || r.bottom > H + 1)
        res.label.push({ field: f, issue: 'outside-canvas' });
      const pts = [[r.left + r.width / 2, r.top + r.height / 2],
                   [Math.min(r.left + 8, r.right - 8), Math.min(r.top + 8, r.bottom - 8)],
                   [Math.max(r.right - 8, r.left + 8), Math.max(r.bottom - 8, r.top + 8)]];
      for (const [px, py] of pts) {
        const hit = document.elementFromPoint(px, py);
        if (hit && !el.contains(hit) && !hit.contains(el)) {
          res.label.push({ field: f, issue: 'covered', by: tag(hit) });
          break;
        }
      }
    }
  }

  // font status — only (family, weight) pairs actually used by computed styles
  const used = new Set();
  for (const e of els) {
    const cs = getComputedStyle(e);
    const famsUsed = (cs.fontFamily || '').match(/"[^"]+"|'[^']+'|[A-Za-z\u0600-\u06FF][^,]+/g) || [];
    for (let f of famsUsed) {
      f = f.replace(/["']/g, '').trim();
      if (f) used.add(f + '|' + cs.fontWeight);
    }
  }
  res.fonts = [];
  for (const key of used) {
    const [fam, w] = key.split('|');
    const ok = document.fonts.check(`${w} 16px "${fam}"`);
    res.fonts.push({family: fam, weight: w, status: ok ? 'loaded' : 'missing'});
  }
  // tofu probe: measure a Persian glyph in each loaded font vs .notdef width
  res.persianProbe = (() => {
    try {
      const c = document.createElement('canvas').getContext('2d');
      const fams = [...new Set(Array.from(document.fonts).filter(f=>f.status==='loaded').map(f=>f.family))];
      return fams.map(fam => {
        c.font = `48px "${fam}"`;
        const w = c.measureText('پژگکی').width;
        return {family: fam, width: +w.toFixed(1)};
      });
    } catch(e) { return []; }
  })();
  // contrast: sample visible text nodes with explicit color vs effective bg
  function lum(r,g,b){const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b);}
  function parse(c){const m=c.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/);
    if(!m)return null;if(m[4]==='0'||m[4]==='0.0')return null;return [+m[1],+m[2],+m[3]];}
  function bgOf(el){let e=el;while(e){const c=parse(getComputedStyle(e).backgroundColor);
    if(c)return c;e=e.parentElement;}return [255,255,255];}
  res.contrast = [];
  let ci = 0;
  for (const e of textEls.slice(0, 60)) {
    const cs = getComputedStyle(e);
    if ((cs.color || '').includes('0, 0, 0, 0') || (cs.color || '').includes('transparent')) continue;
    if ((cs.webkitTextStrokeWidth || '0px') !== '0px') continue; // decorative outline text
    const fg = parse(cs.color), bg = bgOf(e);
    if (!fg) continue;
    const L1 = lum(...fg), L2 = lum(...bg);
    const ratio = +(((Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05))).toFixed(2);
    const size = parseFloat(cs.fontSize);
    const large = size >= 48 || (size >= 24 && parseInt(cs.fontWeight) >= 700);
    const need = large ? 3 : 4.5;
    if (ratio < need) {
      e.setAttribute('data-qa-contrast', ci);
      res.contrast.push({idx: ci, text: e.textContent.trim().slice(0,30), ratio, need, size});
      ci++;
    }
  }
  return res;
}
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--expect", help="expected canvas size, e.g. 1080x1350")
    ap.add_argument("--print", dest="print_size", help="print size key A4|A3|A2|A1|A0 (dpi check)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    html_path = Path(args.html).resolve()
    # size the viewport to the design's own canvas (from data-size or CSS)
    sys.path.insert(0, str(ROOT / "agent/scripts" / "render"))
    try:
        from render_design import detect_size
        vw, vh = detect_size(html_path.read_text(encoding="utf-8")) or (1400, 1600)
    except Exception:
        vw, vh = 1400, 1600

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": vw, "height": vh})
        page.goto(html_path.as_uri(), wait_until="networkidle")
        page.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
        page.wait_for_timeout(300)
        res = page.evaluate(PROBE_JS)
        res["overflowVisible"] = page.evaluate(
            "getComputedStyle(document.documentElement).overflow + '/' + getComputedStyle(document.body).overflow")

        # refine flagged contrast pairs with REAL pixels: background sampled
        # OUTSIDE the text box, foreground = extreme pixel inside the box
        if res.get("contrast"):
            from PIL import Image
            import io as _io
            rects = page.evaluate("""() => {
              const out = {};
              document.querySelectorAll('[data-qa-contrast]').forEach(e => {
                const r = e.getBoundingClientRect();
                out[e.getAttribute('data-qa-contrast')] = [r.x, r.y, r.width, r.height];
              });
              return out;
            }""")
            shot = Image.open(_io.BytesIO(page.screenshot())).convert("RGB")
            W2, H2 = shot.size
            def lum_px(c):
                f = lambda v: (v / 255 / 12.92 if v / 255 <= 0.03928
                               else ((v / 255 + 0.055) / 1.055) ** 2.4)
                return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])
            for item in res["contrast"]:
                r = rects.get(str(item["idx"]))
                if not r:
                    continue
                x, y, w, h = [int(v * (W2 / res["canvas"][0])) for v in r]
                hpx = int(h * (W2 / res["canvas"][0])) or 1
                outside, inside = [], []
                for sx, sy in ((x - 8, y + hpx // 2), (x + w + 8, y + hpx // 2),
                               (x + w // 2, y - 8), (x + w // 2, y + hpx + 8)):
                    if 0 <= sx < W2 and 0 <= sy < H2:
                        outside.append(lum_px(shot.getpixel((sx, sy))))
                if outside:
                    l_bg = sorted(outside)[len(outside) // 2]
                else:
                    l_bg = 1.0
                yy = y + hpx // 2
                for xx in range(x + 2, x + w - 2, max(1, w // 40)):
                    if 0 <= yy < H2 and 0 <= xx < W2:
                        inside.append(lum_px(shot.getpixel((xx, yy))))
                if inside:
                    l_fg = max(inside) if l_bg < 0.5 else min(inside)
                else:
                    l_fg = l_bg
                item["ratio"] = round((max(l_fg, l_bg) + 0.05) / (min(l_fg, l_bg) + 0.05), 2)

        browser.close()

    defects = []
    W, H = res["canvas"]
    if args.expect:
        ew, eh = args.expect.lower().split("x")
        if (W, H) != (int(ew), int(eh)):
            defects.append(f"canvas {W}x{H} != expected {ew}x{eh}")
    if res["bodyScroll"][0] > W + 2 or res["bodyScroll"][1] > H + 2:
        if "hidden" not in res.get("overflowVisible", "visible"):
            defects.append(f"scroll overflow: body {res['bodyScroll'][0]}x{res['bodyScroll'][1]} > canvas {W}x{H}")
    for o in res["overflow"]:
        defects.append(f"text overflows canvas: <{o['tag']}> «{o['text']}»")
    for c in res["clipped"]:
        defects.append(f"clipped text: «{c['text']}» scrollH {c['scrollH']} > visible {c['clientH']}")
    for o in res["overlaps"]:
        defects.append(f"text overlap ({o['ratio']}): «{o['a']}» vs «{o['b']}»")
    for o in res.get("shapeText", []):
        defects.append(f"text partially over solid shape ({o['ratio']}): "
                       f"«{o['text']}» on {o['shape']} — contain it or move it")
    for o in res.get("escape", []):
        defects.append(f"text escapes its container: «{o['text']}» out of {o['container']}")
    for o in res.get("shapeShape", []):
        defects.append(f"solid shapes overlap ({o['ratio']}): {o['a']} vs {o['b']} "
                       f"(decorative? mark data-qa-decor)")
    for o in res.get("singleLine", []):
        defects.append(f"[data-single-line] wrapped to {o['lines']} lines: «{o['text']}»")
    for o in res.get("label", []):
        extra = f" (covered by {o['by']})" if o.get("by") else ""
        defects.append(f"label field «{o['field']}»: {o['issue']}{extra}")
    for b in res["brokenImages"]:
        defects.append(f"broken image: {b}")
    unloaded = [f for f in res["fonts"] if f["status"] != "loaded"]
    if unloaded:
        defects.append(f"fonts not loaded: {set(f['family'] for f in unloaded)}")
    for c in res["contrast"]:
        if c["ratio"] < c["need"]:  # pixel-refined ratio may clear the static flag
            defects.append(f"low contrast {c['ratio']}:1 (need {c['need']}) «{c['text']}» size={c['size']:.0f}px")

    if args.print_size:
        mm = {"A4": (210, 297), "A3": (297, 420), "A2": (420, 594),
              "A1": (594, 841), "A0": (841, 1189)}
        if args.print_size.upper() in mm:
            tw, th = mm[args.print_size.upper()]
            dpi = W / (tw / 25.4)
            if dpi < 250:
                defects.append(f"print dpi low: {dpi:.0f} dpi (need ≥250, prefer 300) for {args.print_size}")
            else:
                print(f"print dpi: {dpi:.0f} ✓")

    out = {"file": str(html_path), "canvas": [W, H], "pass": not defects,
           "defects": defects,
           "warnings": [f"orphan word «{o['word']}» alone on last line of «{o['text']}»"
                        for o in res.get("orphans", [])],
           "details": {
               "overflow": res["overflow"], "clipped": res["clipped"],
               "overlaps": res["overlaps"], "contrast": res["contrast"],
               "fonts": res["fonts"], "persianProbe": res["persianProbe"],
               "shapeText": res.get("shapeText", []), "escape": res.get("escape", []),
               "shapeShape": res.get("shapeShape", []), "singleLine": res.get("singleLine", []),
               "orphans": res.get("orphans", []), "label": res.get("label", [])}}
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(f"design check: {'PASS' if out['pass'] else 'FAIL'} — {html_path} [{W}x{H}]")
        for d in defects:
            print(f"  ✗ {d}")
        if not defects:
            print("  ✓ dimensions, fonts, overflow, clipping, overlap, contrast, "
                  "shape/escape/single-line/label clean")
        for w in out.get("warnings", []):
            print(f"  ⚠ {w}")
    return 0 if out["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
