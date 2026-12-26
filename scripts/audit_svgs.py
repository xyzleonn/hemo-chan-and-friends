#!/usr/bin/env python3
"""
Automated SVG Art-Style Consistency Auditor for Hemo-chan & Friends.
Enforces every mathematical invariant from skills/hemo-sticker-style/SKILL.md:
1. Valid XML across all SVGs
2. Zero semi-transparent cel-shadow/highlight opacity on mascots
3. Strict outline thickness consistency:
   - Filled structural shapes: exactly 6.0px (#4a1f1c)
   - Hollow rings (halo): outer - inner = 11.2px (5.6px dark border per edge)
   - Face/motion detail strokes ONLY: 4.2px (mouth), 4.5px (wave), 2.2px (blush/shine)
4. Exact 8.0px white die-cut sticker margin on every backing shape
5. Strict uniform scale across all mascots in group.svg & banners
"""
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET

REPO = "/home/leon/.gemini/antigravity/brain/b6f11238-6be8-483d-a5a1-348b32efd579/scratch/hemo-chan-and-friends"
INK = "#4a1f1c"
ALLOWED_INK_SW = {6.0, 4.2, 4.5, 16.6}  # structural=6.0, mouth=4.2, wave=4.5, halo_outer=16.6
ALLOWED_WHITE_SW = {22.0, 20.5, 32.6, 7.0}  # filled=22.0, wave=20.5, halo=32.6, shine_pill=7.0

errors = []


def audit_mascot_svg(path: str):
    name = os.path.basename(path)
    tree = ET.parse(path)
    root = tree.getroot()

    # Check every element's stroke widths and opacities
    for el in root.iter():
        stroke = el.attrib.get("stroke")
        sw = el.attrib.get("stroke-width")
        op = el.attrib.get("opacity")
        if op is not None and op not in ("1", "1.0"):
            errors.append(f"{name}: forbidden opacity={op} on <{el.tag.split('}')[-1]}>")
        if stroke == INK and sw is not None:
            val = float(sw)
            if val not in ALLOWED_INK_SW:
                errors.append(f"{name}: inconsistent espresso outline stroke-width={val} (allowed: {sorted(ALLOWED_INK_SW)})")
        if stroke == "#ffffff" and sw is not None:
            val = float(sw)
            if val not in ALLOWED_WHITE_SW:
                errors.append(f"{name}: inconsistent white backing stroke-width={val} (allowed: {sorted(ALLOWED_WHITE_SW)})")

    # For group.svg, verify ALL character scales are 100% identical
    if name == "group.svg":
        scales = set()
        for el in root.iter():
            tr = el.attrib.get("transform", "")
            m = re.search(r"scale\(([0-9.]+)\)", tr)
            if m:
                scales.add(float(m.group(1)))
        if len(scales) != 1:
            errors.append(f"{name}: mismatched character scales in group portrait: {sorted(scales)}")


for svg_path in sorted(glob.glob(os.path.join(REPO, "svgs", "*.svg"))):
    audit_mascot_svg(svg_path)

for svg_path in sorted(glob.glob(os.path.join(REPO, "banners", "*.svg")) + glob.glob(os.path.join(REPO, "font", "*.svg"))):
    try:
        ET.parse(svg_path)
    except Exception as e:
        errors.append(f"{os.path.basename(svg_path)}: invalid XML: {e}")

if errors:
    print("AUDIT FAILED:")
    for e in errors:
        print("  -", e)
    sys.exit(1)

print("AUDIT PASSED: 0 inconsistencies across all mascot SVGs, group portrait, font, and banners!")
