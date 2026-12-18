#!/usr/bin/env python3
"""build_assets_zips.py — Fetch illustration/pattern sources via codeload zips
(data.jsdelivr rejects the script UA), extract the relevant SVGs and append to
resources/metadata/assets.json."""
import io
import json
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path("/home/z/my-project/persian-graphic-designer")
ASSETS = ROOT / "resources/assets"
META = ROOT / "resources/metadata/assets.json"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) persian-graphic-designer/0.1"}

FA = {
    "heart": "قلب", "star": "ستاره", "arrow": "فلش", "flower": "گل", "leaf": "برگ",
    "wave": "موج", "people": "آدم", "geometric": "هندسی", "abstract": "انتزاعی",
    "circle": "دایره", "dots": "نقطه", "line": "خط", "grid": "شبکه",
    "diagonal": "مورب", "vertical": "عمودی", "horizontal": "افقی", "zigzag": "زیگزاگ",
    "anchor": "لنگر", "cross": "صلیب", "signal": "سیگنال", "spiral": "مارپیچ",
    "bubbles": "حباب", "charlie": "چارلی", "circuit": "مدار", "banks": "بانک",
    "beats": "ضرب", "bricks": "آجر", "bubbles": "حباب", "cage": "قفس",
    "cc": "سی‌سی", "circles": "دایره‌ها", "clover": "پاسداشت", "concentric": "هم‌مرکز",
    "death-star": "ستاره", "diagonals": "مورب‌ها", "donuts": "دونات",
    "double-triangles": "دو مثلث", "floor-tile": "کف‌سازی", "glyph": "نشانه",
    "graph-paper": "کاغذ شطرنجی", "happy": "شاد", "hooks": "قلاب",
    "intersections": "تقاطع", "jupiter": "مشتری", "overload": "انبوه",
    "plaits": "افشان", "plus": "به‌علاوه", "rain": "باران", "rounds": "دورها",
    "squares": "مربع‌ها", "stamp": "تمبر", "tapestry": "تابلو", "tick-mark": "تیک",
    "topography": "توپوگرافی", "triangles": "مثلث‌ها", "wiggle": "لرزش", "x": "ایکس",
}


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def fa_name(name_en):
    low = name_en.lower()
    for k, v in FA.items():
        if k in low:
            return v
    return name_en


def tag_for(name, extra):
    tags = set(extra)
    for k, v in FA.items():
        if k in name.lower():
            tags.update({k, v})
    return sorted(tags)


def load_db():
    return json.loads(META.read_text())["assets"] if META.exists() else []


def save_db(db):
    META.parent.mkdir(parents=True, exist_ok=True)
    META.write_text(json.dumps({"count": len(db), "assets": db},
                               ensure_ascii=False, indent=1))


def zip_svgs(url, prefix_filter, limit=None):
    blob = fetch(url)
    zf = zipfile.ZipFile(io.BytesIO(blob))
    out = []
    for zi in zf.infolist():
        if zi.is_dir():
            continue
        p = zi.filename
        if prefix_filter(p) and p.lower().endswith(".svg"):
            out.append((p, zf.read(zi)))
            if limit and len(out) >= limit:
                break
    return out


def main() -> int:
    db = load_db()
    have = {a["id"] for a in db}

    def add(category, source, name, blob, name_en, license, attribution,
            source_url, extra):
        fid = f"{source}:{Path(name).stem}"
        if fid in have:
            return False
        d = ASSETS / category / source
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_bytes(blob)
        db.append({"id": fid, "name_en": name_en, "name_fa": fa_name(name_en),
                   "category": category, "file": f"{category}/{source}/{name}",
                   "format": "svg", "vector": True, "source": source_url,
                   "license": license, "attribution": attribution,
                   "tags": tag_for(name + " " + name_en, extra)})
        have.add(fid)
        return True

    # Humaaans (CC BY 4.0)
    items = zip_svgs("https://codeload.github.com/Calinou/humaaans/zip/refs/heads/master",
                     lambda p: "/Flat Assets/Humaaans/" in p or "Single Pieces/Body" in p, 20)
    n = sum(add("illustrations", "humaaans", Path(p).name, b, Path(p).stem,
                "CC BY 4.0", "Humaaans © Pablo Stanley — CC BY 4.0",
                "https://github.com/Calinou/humaaans",
                ["illustration", "تصویرسازی", "people", "آدم"]) for p, b in items)
    print(f"humaaans: {n}")

    # Flowbite illustrations (MIT)
    items = zip_svgs("https://codeload.github.com/themesberg/flowbite-illustrations/zip/refs/heads/main",
                     lambda p: "/3d/light/" in p, 16)
    n = sum(add("illustrations", "flowbite", Path(p).name, b,
                Path(p).stem.replace("-", " "), "MIT",
                "Flowbite Illustrations © Themesberg — MIT",
                "https://github.com/themesberg/flowbite-illustrations",
                ["illustration", "تصویرسازی", "3d"]) for p, b in items)
    print(f"flowbite: {n}")

    # PatternFills (MIT)
    items = zip_svgs("https://codeload.github.com/iros/patternfills/zip/refs/heads/master",
                     lambda p: re.search(r"/src/patterns/(1-circles|2-diagonal-stripe|3-dots|4-horizontal-stripe|5-vertical-stripe)/", p), 24)
    n = sum(add("patterns", "patternfills", Path(p).name, b,
                Path(p).stem.replace("-", " "), "MIT",
                "PatternFills © Irene Ros — MIT",
                "https://github.com/iros/patternfills",
                ["pattern", "الگو", "fill"]) for p, b in items)
    print(f"patternfills: {n}")

    # Hero Patterns (CC BY 4.0 — license stated on heropatterns.com)
    items = zip_svgs("https://codeload.github.com/sschoger/hero-patterns/zip/refs/heads/master",
                     lambda p: "/svg/" in p, 18)
    n = sum(add("patterns", "hero-patterns", Path(p).name, b,
                Path(p).stem.replace("-", " "), "CC BY 4.0 (per heropatterns.com)",
                "Hero Patterns © Steve Schoger — CC BY 4.0",
                "https://heropatterns.com",
                ["pattern", "الگو", "background"]) for p, b in items)
    print(f"hero-patterns: {n}")

    save_db(db)
    print(f"assets.json total: {len(db)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
