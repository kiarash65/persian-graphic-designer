#!/usr/bin/env python3
"""vector_edit.py — The agent's direct SVG manipulation tool (ElementTree).

Operations: translate, scale, rotate (wraps content in a <g transform>),
recolor (fill/stroke by selector), replace-text, insert-svg (paste another SVG
into a group), extract (keep only chosen element ids), viewBox set.

  python3 vector_edit.py in.svg out.svg --translate 100,0 --scale 1.2 \
      --rotate 5 --recolor "#B3402A" --replace-text "متن قبلی=متن جدید" \
      --insert patch.svg --viewbox 0,0,1080,1350
"""
import argparse
import re
import sys
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--translate")
    ap.add_argument("--scale")
    ap.add_argument("--rotate")
    ap.add_argument("--recolor", help="hex applied as fill+stroke to all shapes")
    ap.add_argument("--replace-text", action="append", default=[],
                    help="old=new (replaces exact <text> content)")
    ap.add_argument("--insert", help="append another SVG's children into a new <g>")
    ap.add_argument("--viewbox")
    args = ap.parse_args()

    tree = ET.parse(args.input)
    root = tree.getroot()

    transforms = []
    if args.translate:
        transforms.append(f"translate({args.translate})")
    if args.scale:
        transforms.append(f"scale({args.scale})")
    if args.rotate:
        cx, cy = root.get("width", "1080"), root.get("height", "1350")
        transforms.append(f"rotate({args.rotate} {cx.split('.')[0].split('px')[0] if 'px' in cx else cx} "
                          f"{cy.split('.')[0].split('px')[0] if 'px' in cy else cy})")
    if transforms:
        g = ET.SubElement(root, f"{{{SVG_NS}}}g", {"transform": " ".join(transforms)})
        children = list(root)
        for ch in children:
            if ch is not g:
                root.remove(ch)
                g.append(ch)

    if args.recolor:
        for el in root.iter():
            tag = el.tag.rsplit("}", 1)[-1]
            if tag in ("rect", "circle", "ellipse", "path", "polygon", "polyline", "text", "line"):
                if el.get("fill") not in ("none", None):
                    el.set("fill", args.recolor)
                if el.get("stroke") not in ("none", None):
                    el.set("stroke", args.recolor)

    for rep in args.replace_text:
        old, _, new = rep.partition("=")
        for el in root.iter(f"{{{SVG_NS}}}text"):
            if el.text and old in el.text:
                el.text = el.text.replace(old, new)
            for t in el.iter(f"{{{SVG_NS}}}tspan"):
                if t.text and old in t.text:
                    t.text = t.text.replace(old, new)

    if args.insert:
        sub = ET.parse(args.insert).getroot()
        g = ET.SubElement(root, f"{{{SVG_NS}}}g", {"id": "inserted"})
        for ch in list(sub):
            g.append(ch)

    if args.viewbox:
        root.set("viewBox", args.viewbox.replace(",", " "))

    tree.write(args.output, encoding="utf-8", xml_declaration=True)
    ops = [k for k, v in vars(args).items() if v and k not in ("input", "output")]
    print(f"saved {args.output}; ops: {', '.join(ops)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
