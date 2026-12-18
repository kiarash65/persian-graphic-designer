#!/usr/bin/env python3
"""build_assets.py — Curate, download and catalog non-AI graphic assets.

Downloads verified-license SVG sets (icons, illustrations, patterns) into
resources/assets/<category>/<source>/ and writes resources/metadata/assets.json
with bilingual tags + license/attribution for every asset. Failures skip; the
report prints counts per source."""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path("/home/z/my-project/persian-graphic-designer")
ASSETS = ROOT / "resources/assets"
META = ROOT / "resources/metadata"
UA = {"User-Agent": "persian-graphic-designer/0.1"}

# keyword → Persian tags used for automatic tagging
FA = {
    "heart": "قلب", "star": "ستاره", "arrow": "فلش", "flower": "گل", "leaf": "برگ",
    "wave": "موج", "calendar": "تقویم", "camera": "دوربین", "clock": "ساعت",
    "mail": "نامه", "user": "کاربر", "lock": "قفل", "search": "جستجو",
    "settings": "تنظیمات", "sun": "خورشید", "moon": "ماه", "plant": "گیاه",
    "cat": "گربه", "dog": "سگ", "frame": "قاب", "pattern": "الگو",
    "texture": "بافت", "blob": "لکه", "badge": "نشان", "sticker": "برچسب",
    "geometric": "هندسی", "abstract": "انتزاعی", "organic": "ارگانیک",
    "circle": "دایره", "dots": "نقطه", "line": "خط", "grid": "شبکه",
    "diagonal": "مورب", "vertical": "عمودی", "horizontal": "افقی",
    "check": "تیک", "edit": "ویرایش", "download": "دانلود", "chart": "نمودار",
    "photo": "عکس", "pin": "سنجاق", "map": "نقشه", "music": "موسیقی",
    "book": "کتاب", "flag": "پرچم", "gift": "هدیه", "cloud": "ابر",
    "fire": "آتش", "snow": "برف", "tree": "درخت", "compass": "قطب‌نما",
    "feather": "پَر", "anchor": "لنگر", "cross": "صلیب", "zigzag": "زیگزاگ",
    "plus": "به‌علاوه", "eye": "چشم", "home": "خانه", "key": "کلید",
    "bell": "زنگ", "bolt": "برق", "crown": "تاج", "diamond": "الماس",
    "speaker": "بلندگو", "sparkles": "درخشش", "square": "مربع", "triangle": "مثلث",
}


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def jsdelivr_tree(user, repo, branch):
    url = f"https://data.jsdelivr.com/v1/packages/gh/{user}/{repo}@{branch}?structure=flat"
    try:
        data = json.loads(fetch(url).decode("utf-8"))
        return [f["name"] for f in data.get("files", []) if f.get("type") == "file"]
    except Exception as ex:
        print(f"  ! tree {user}/{repo}: {ex}")
        return []


def tag_for(name: str, extra: list[str]) -> list[str]:
    tags = set(extra)
    for k, v in FA.items():
        if k in name.lower():
            tags.update({k, v})
    return sorted(tags)


ASSETS_DB = []


def save(category, source, name, blob, name_en, name_fa, license, attribution,
         source_url, extra_tags, vector=True):
    d = ASSETS / category / source
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_bytes(blob)
    ASSETS_DB.append({
        "id": f"{source}:{name[:-4]}" if name.endswith(".svg") else f"{source}:{name}",
        "name_en": name_en, "name_fa": name_fa,
        "category": category, "file": f"{category}/{source}/{name}",
        "format": "svg", "vector": vector, "source": source_url,
        "license": license, "attribution": attribution,
        "tags": tag_for(name.lower() + " " + name_en.lower(), extra_tags),
    })


def fa_name(name_en):
    for k, v in FA.items():
        if k in name_en.lower():
            return v
    return name_en


def main() -> int:
    META.mkdir(parents=True, exist_ok=True)

    # ---- Tabler icons (MIT) — curated set ----
    tabler = {
        "heart": "قلب", "star": "ستاره", "calendar": "تقویم", "camera": "دوربین",
        "clock": "ساعت", "mail": "نامه", "map-pin": "سنجاق نقشه", "phone": "تلفن",
        "search": "جستجو", "settings": "تنظیمات", "sun": "خورشید", "moon": "ماه",
        "home": "خانه", "lock": "قفل", "eye": "چشم", "pencil": "مداد",
        "photo": "عکس", "palette": "پالت", "trash": "سطل", "download": "دانلود",
        "share": "هم‌رسانی", "layers-linked": "لایه‌ها", "layout-grid": "شبکه‌بندی",
        "chart-bar": "نمودار", "check": "تیک", "plus": "به‌علاوه", "minus": "منها",
        "x": "ضربدر", "arrow-right": "فلش راست", "arrow-left": "فلش چپ",
        "arrow-up-right": "فلش بالا-راست", "chevron-down": "چرون پایین",
        "sparkles": "درخشش", "wand": "چوب‌جادو", "gift": "هدیه", "bell": "زنگ",
        "bolt": "برق", "cloud": "ابر", "feather": "پَر", "flag": "پرچم",
        "music": "موسیقی", "book": "کتاب", "info-circle": "اطلاعات",
        "users-group": "کاربران", "world": "جهان", "target-arrow": "هدف",
        "quote": "گیومه", "brush": "قلم‌مو", "crop": "برش", "rotate": "چرخش",
    }
    ok = 0
    for name, fa in tabler.items():
        try:
            blob = fetch(f"https://raw.githubusercontent.com/tabler/tabler-icons/main/icons/outline/{name}.svg")
            save("icons", "tabler", f"{name}.svg", blob, name.replace("-", " "), fa,
                 "MIT", "Tabler Icons © Paweł Kuna", "https://github.com/tabler/tabler-icons",
                 ["icon", "آیکن"])
            ok += 1
        except Exception as ex:
            print(f"  ! tabler/{name}: {ex}")
    print(f"tabler: {ok}/{len(tabler)}")

    # ---- Lucide (ISC) — curated ----
    lucide = ["flower-2", "leaf", "waves", "compass", "gem", "hexagon", "shapes",
              "badge-check", "crown", "diamond", "flame", "sparkle", "cloud-sun",
              "bird", "rabbit", "fish", "snail", "mountain", "tree-pine", "cherry",
              "rocket", "umbrella", "coffee", "pizza", "cake", "guitar", "palette",
              "pen-tool", "ruler", "scissors", "stamp", "shapes", "trending-up"]
    ok = 0
    for name in lucide:
        try:
            blob = fetch(f"https://raw.githubusercontent.com/lucide-icons/lucide/main/icons/{name}.svg")
            save("icons", "lucide", f"{name}.svg", blob, name.replace("-", " "),
                 fa_name(name.replace("-", " ")), "ISC",
                 "Lucide Icons — ISC License", "https://github.com/lucide-icons/lucide",
                 ["icon", "آیکن"])
            ok += 1
        except Exception as ex:
            print(f"  ! lucide/{name}: {ex}")
    print(f"lucide: {ok}/{len(lucide)}")

    # ---- Feather (MIT) — curated ----
    feather = ["activity", "airplay", "anchor", "aperture", "award", "bookmark",
               "box", "briefcase", "camera", "cast", "circle", "clipboard",
               "cloud-drizzle", "code", "columns", "credit-card", "crop", "dollar-sign",
               "droplet", "edit-2", "external-link", "film", "filter", "folder",
               "gift", "globe", "grid", "hash", "headphones", "inbox", "key",
               "layers", "life-buoy", "link", "list", "lock", "map", "maximize",
               "mic", "monitor", "moon", "move", "navigation", "paperclip",
               "pen-tool", "phone", "pie-chart", "play", "plus-square", "printer",
               "radio", "repeat", "rotate-ccw", "save", "scissors", "send",
               "settings", "sliders", "speaker", "square", "sun", "tag", "target",
               "thermometer", "thumbs-up", "trash-2", "trending-up", "truck",
               "tv", "umbrella", "video", "voicemail", "wifi", "wind", "zoom-in"]
    ok = 0
    for name in feather:
        try:
            blob = fetch(f"https://raw.githubusercontent.com/feathericons/feather/main/icons/{name}.svg")
            save("icons", "feather", f"{name}.svg", blob, name.replace("-", " "),
                 fa_name(name.replace("-", " ")), "MIT",
                 "Feather Icons © Cole Bemis", "https://github.com/feathericons/feather",
                 ["icon", "آیکن"])
            ok += 1
        except Exception as ex:
            print(f"  ! feather/{name}: {ex}")
    print(f"feather: {ok}/{len(feather)}")

    # ---- OpenMoji (CC BY-SA 4.0) — curated color emoji ----
    openmoji = {"2764": "قلب سرخ", "2B50": "ستاره", "1F338": "گل شکوفه",
                "1F33F": "سبزی خوردن", "1F342": "برگ‌های باد", "1F30A": "موج دریا",
                "1F3A8": "پالت نقاشی", "1F3B5": "نت موسیقی", "1F431": "گربه",
                "1F415": "سگ", "1F426": "پرنده", "1F41A": "حلزون", "1F334": "نخل",
                "1F384": "درخت کریسمس", "2600": "خورشید", "1F319": "هلال ماه",
                "26C4": "آدم برفی", "1F525": "آتش", "1F4A7": "قطره", "1F308": "رنگین‌کمان",
                "1F3C6": "جام قهرمانی", "1F381": "هدیه", "270B": "دست", "1F44D": "پسند",
                "1F4AC": "حباب گفتگو", "1F4C5": "تقویم", "23F0": "راس ساعت",
                "1F4F7": "دوربین", "1F3B7": "ساکسوفون", "1F9F8": "عروسک"}
    ok = 0
    for code, fa in openmoji.items():
        try:
            blob = fetch(f"https://raw.githubusercontent.com/hfg-gmuend/openmoji/master/color/svg/{code}.svg")
            save("icons", "openmoji", f"{code}.svg", blob, fa, fa, "CC BY-SA 4.0",
                 "OpenMoji — CC BY-SA 4.0", "https://github.com/hfg-gmuend/openmoji",
                 ["emoji", "شکلک", "color"], vector=True)
            ok += 1
        except Exception as ex:
            print(f"  ! openmoji/{code}: {ex}")
    print(f"openmoji: {ok}/{len(openmoji)}")

    # ---- Open Doodles (CC0) — S3 ----
    doodles = ["levitate", "sitting-reading", "loving", "plant", "swinging",
               "ballet", "coffee", "doggie", "laying", "meditating", "messy",
               "mopping", "running", "selfie", "strolling", "unboxing", "zombieing",
               "browsing", "chilling", "dancing", "jumping", "reading", "sleek",
               "swimming", "sprinting", "rolling", "floating", "petting", "shuffling"]
    ok = 0
    for name in doodles:
        try:
            blob = fetch(f"https://opendoodles.s3-us-west-1.amazonaws.com/{name}.svg")
            save("illustrations", "open-doodles", f"{name}.svg", blob,
                 name.replace("-", " "), fa_name(name.replace("-", " ")), "CC0 1.0",
                 "Open Doodles by Pablo Stanley — CC0", "https://www.opendoodles.com",
                 ["illustration", "تصویرسازی", "people", "آدم"])
            ok += 1
        except Exception as ex:
            print(f"  ! doodle/{name}: {ex}")
    print(f"open-doodles: {ok}/{len(doodles)}")

    # ---- Humaaans (CC BY 4.0) — Calinou mirror ----
    tree = jsdelivr_tree("Calinou", "humaaans", "master")
    huma = [p for p in tree if "/Humaaans/" in p and p.endswith(".svg")]
    if not huma:
        huma = [p for p in tree if "Single Pieces" in p and p.endswith(".svg")]
    huma = huma[:24]
    ok = 0
    for p in huma:
        name = Path(p).name
        try:
            blob = fetch(f"https://cdn.jsdelivr.net/gh/Calinou/humaaans@master{p}")
            save("illustrations", "humaaans", name, blob, Path(name).stem,
                 fa_name(Path(name).stem), "CC BY 4.0",
                 "Humaaans © Pablo Stanley — CC BY 4.0", "https://github.com/Calinou/humaaans",
                 ["illustration", "تصویرسازی", "people", "آدم"])
            ok += 1
        except Exception as ex:
            print(f"  ! humaaans/{name}: {ex}")
    print(f"humaaans: {ok}/{len(huma)}")

    # ---- Flowbite illustrations (MIT) ----
    tree = jsdelivr_tree("themesberg", "flowbite-illustrations", "main")
    fl = [p for p in tree if "/3d/light/" in p and p.endswith(".svg")][:16]
    ok = 0
    for p in fl:
        name = Path(p).name
        try:
            blob = fetch(f"https://cdn.jsdelivr.net/gh/themesberg/flowbite-illustrations@main{p}")
            save("illustrations", "flowbite", name, blob, Path(name).stem.replace("-", " "),
                 fa_name(Path(name).stem), "MIT",
                 "Flowbite Illustrations © Themesberg — MIT", "https://github.com/themesberg/flowbite-illustrations",
                 ["illustration", "تصویرسازی", "3d"])
            ok += 1
        except Exception as ex:
            print(f"  ! flowbite/{name}: {ex}")
    print(f"flowbite: {ok}/{len(fl)}")

    # ---- PatternFills (MIT) ----
    tree = jsdelivr_tree("iros", "patternfills", "master")
    pf = [p for p in tree if "/src/patterns/" in p and p.endswith(".svg")]
    pf = [p for p in pf if re.search(r"/(1-circles|2-diagonal-stripe|3-dots|4-horizontal-stripe|5-vertical-stripe)/", p)][:20]
    ok = 0
    for p in pf:
        name = Path(p).name
        try:
            blob = fetch(f"https://cdn.jsdelivr.net/gh/iros/patternfills@master{p}")
            save("patterns", "patternfills", name, blob, Path(name).stem.replace("-", " "),
                 fa_name(Path(name).stem), "MIT",
                 "PatternFills © Irene Ros — MIT", "https://github.com/iros/patternfills",
                 ["pattern", "الگو", "fill"])
            ok += 1
        except Exception as ex:
            print(f"  ! patternfills/{name}: {ex}")
    print(f"patternfills: {ok}/{len(pf)}")

    # ---- Hero Patterns (CC BY 4.0 per heropatterns.com) ----
    tree = jsdelivr_tree("sschoger", "hero-patterns", "master")
    hp = [p for p in tree if p.startswith("/svg/") and p.endswith(".svg")][:16]
    ok = 0
    for p in hp:
        name = Path(p).name
        try:
            blob = fetch(f"https://cdn.jsdelivr.net/gh/sschoger/hero-patterns@master{p}")
            save("patterns", "hero-patterns", name, blob, Path(name).stem.replace("-", " "),
                 fa_name(Path(name).stem), "CC BY 4.0",
                 "Hero Patterns © Steve Schoger — CC BY 4.0", "https://heropatterns.com",
                 ["pattern", "الگو", "background"])
            ok += 1
        except Exception as ex:
            print(f"  ! hero/{name}: {ex}")
    print(f"hero-patterns: {ok}/{len(hp)}")

    META.mkdir(parents=True, exist_ok=True)
    (META / "assets.json").write_text(json.dumps(
        {"count": len(ASSETS_DB), "assets": ASSETS_DB}, ensure_ascii=False, indent=1))
    print(f"\nassets.json: {len(ASSETS_DB)} assets")
    return 0


if __name__ == "__main__":
    sys.exit(main())
