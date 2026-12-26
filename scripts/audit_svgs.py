#!/usr/bin/env python3
"""
Automated SVG Art-Style Consistency Auditor for Hemo-chan & Friends.
Checks mathematical invariants from skills/hemo-sticker-style/SKILL.md:
1. Valid XML across all SVGs (rejecting DOCTYPE/ENTITY declarations)
2. Zero semi-transparent opacity/fill-opacity/stroke-opacity on mascot SVGs
3. Strict outline thickness consistency on mascot SVGs:
   - Filled structural shapes: exactly 6.0px (#4a1f1c)
   - Hollow rings (halo): outer=16.6px, inner=5.4px (5.6px dark border per edge)
   - Face/motion detail strokes: 4.2px (mouth), 4.5px (wave)
4. Exact 8.0px white die-cut sticker margin on backing shapes (22.0, 20.5, 32.6)
   separated from clipped white shine pills (7.0)
5. Strict uniform scale across all mascots in group.svg & banners/*.svg
"""
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK = "#4a1f1c"
ALLOWED_INK_SW = {6.0, 4.2, 4.5, 16.6}  # structural=6.0, mouth=4.2, wave=4.5, halo_outer=16.6
ALLOWED_WHITE_BACKING_SW = {22.0, 20.5, 32.6}  # filled=22.0, wave=20.5, halo=32.6
ALLOWED_WHITE_SHINE_SW = {7.0}
EXPECTED_HALO_OUT = 16.6
EXPECTED_HALO_IN = 5.4
EXPECTED_MASCOT_COUNT = 6

errors = []


def parse_svg_safe(path: str) -> ET.ElementTree:
    with open(path, "r", encoding="utf-8") as f:
        data = f.read()
    if "<!DOCTYPE" in data or "<!ENTITY" in data:
        raise ValueError("DOCTYPE/ENTITY declarations are not allowed in SVG files")
    return ET.ElementTree(ET.fromstring(data))


def check_element(el: ET.Element, name: str, inside_clip: bool):
    tag = el.tag.split("}")[-1]
    stroke = el.attrib.get("stroke")
    sw = el.attrib.get("stroke-width")

    for attr in ("opacity", "fill-opacity", "stroke-opacity"):
        op = el.attrib.get(attr)
        if op is not None and op not in ("1", "1.0"):
            errors.append(f"{name}: forbidden {attr}={op} on <{tag}>")

    style = el.attrib.get("style", "")
    if re.search(r"(?:fill-|stroke-)?opacity\s*:\s*(?!1(?:\.0+)?(?:\s*;|\s*$))", style):
        errors.append(f"{name}: forbidden opacity in style='{style}' on <{tag}>")

    if stroke == INK and sw is not None:
        val = float(sw)
        if val not in ALLOWED_INK_SW:
            errors.append(f"{name}: inconsistent espresso outline stroke-width={val} (allowed: {sorted(ALLOWED_INK_SW)})")

    if stroke == "#ffffff" and sw is not None:
        val = float(sw)
        allowed = ALLOWED_WHITE_SHINE_SW if inside_clip else ALLOWED_WHITE_BACKING_SW
        kind = "white shine pill" if inside_clip else "white backing"
        if val not in allowed:
            errors.append(f"{name}: inconsistent {kind} stroke-width={val} (allowed: {sorted(allowed)})")


def walk(el: ET.Element, name: str, inside_clip: bool = False):
    now_clipped = inside_clip or ("clip-path" in el.attrib)
    check_element(el, name, now_clipped)
    for child in el:
        walk(child, name, now_clipped)


def check_uniform_scales(root: ET.Element, name: str):
    scales = []
    for el in root:
        if el.tag.split("}")[-1] != "g":
            continue
        tr = el.attrib.get("transform", "")
        if "translate(" not in tr or "rotate(" in tr:
            continue
        m = re.search(r"scale\(([0-9.]+)\)", tr)
        scales.append(float(m.group(1)) if m else 1.0)
    if not scales:
        return
    if len(scales) != EXPECTED_MASCOT_COUNT * 2:
        errors.append(f"{name}: expected {EXPECTED_MASCOT_COUNT * 2} mascot layer groups (backs+arts), found {len(scales)}")
    unique = sorted(set(scales))
    if len(unique) != 1:
        errors.append(f"{name}: mismatched character scales: {unique}")


def audit_mascot_svg(path: str):
    name = os.path.basename(path)
    tree = parse_svg_safe(path)
    root = tree.getroot()
    walk(root, name)

    halo_outer = None
    halo_inner = None
    for el in root.iter():
        if el.attrib.get("stroke-width") and el.attrib.get("stroke") == INK and float(el.attrib["stroke-width"]) == EXPECTED_HALO_OUT:
            halo_outer = float(el.attrib["stroke-width"])
        if el.attrib.get("stroke-width") and el.attrib.get("stroke") == "#ffe175":
            halo_inner = float(el.attrib["stroke-width"])
    if (halo_outer is not None or halo_inner is not None) and (halo_outer != EXPECTED_HALO_OUT or halo_inner != EXPECTED_HALO_IN):
        errors.append(
            f"{name}: halo ring widths mismatch (outer={halo_outer}, inner={halo_inner}; expected {EXPECTED_HALO_OUT}/{EXPECTED_HALO_IN})"
        )

    if name == "group.svg":
        check_uniform_scales(root, name)


mascot_svgs = sorted(glob.glob(os.path.join(REPO, "svgs", "*.svg")))
banner_svgs = sorted(glob.glob(os.path.join(REPO, "banners", "*.svg")))
font_svgs = sorted(glob.glob(os.path.join(REPO, "font", "*.svg")))

if not mascot_svgs:
    errors.append(f"No mascot SVGs found in {os.path.join(REPO, 'svgs')}")
if not banner_svgs:
    errors.append(f"No banner SVGs found in {os.path.join(REPO, 'banners')}")
if not font_svgs:
    errors.append(f"No font SVGs found in {os.path.join(REPO, 'font')}")

for svg_path in mascot_svgs:
    try:
        audit_mascot_svg(svg_path)
    except Exception as e:
        errors.append(f"{os.path.basename(svg_path)}: failed to parse/audit: {e}")

for svg_path in banner_svgs:
    try:
        tree = parse_svg_safe(svg_path)
        check_uniform_scales(tree.getroot(), os.path.basename(svg_path))
    except Exception as e:
        errors.append(f"{os.path.basename(svg_path)}: invalid XML: {e}")

for svg_path in font_svgs:
    try:
        parse_svg_safe(svg_path)
    except Exception as e:
        errors.append(f"{os.path.basename(svg_path)}: invalid XML: {e}")

if errors:
    print("AUDIT FAILED:")
    for e in errors:
        print("  -", e)
    sys.exit(1)

print(
    f"AUDIT PASSED: 0 inconsistencies across {len(mascot_svgs)} mascot SVGs, "
    f"{len(banner_svgs)} banners, and {len(font_svgs)} font specimen(s)!"
)
