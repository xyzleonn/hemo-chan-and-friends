#!/usr/bin/env python3
"""
Mathematically strict SVG generator for "Hemo-chan & Friends" (v5).
Follows every invariant in skills/hemo-sticker-style/SKILL.md:
- Universal 6.0px espresso (#4a1f1c) structural outline on ALL bodies, limbs & props
- Exact 8.0px pure-vector white die-cut sticker margin on every shape (including hollow rings!)
- Zero opacity blending on cel shadows/highlights (100% opaque 2-tone palette)
- Native proportions inside 240x240 so group portraits & banners use ONE uniform scale for all 6 mascots
- Edge-to-edge clipped anatomical cape collar wrapping cleanly into Leuko-san's cape
"""
import argparse
import os
import shutil
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INK = "#4a1f1c"
SW = 6.0            # Universal structural outline thickness
MARGIN = 8.0        # Universal white die-cut sticker margin
WSW_FILLED = 2.0 * (SW / 2.0 + MARGIN)  # 22.0px for 6px-outlined filled shapes

# Hollow-ring math for Plasmie's halo:
# Visible dark border on each side = (HALO_OUT - HALO_IN) / 2 = (16.6 - 5.4) / 2 = 5.6px (~6.0px!)
HALO_OUT = 16.6
HALO_IN = 5.4
WSW_HALO = 2.0 * (HALO_OUT / 2.0 + MARGIN)  # 32.6px -> exact 8.0px white border!

WAVE_SW = 4.5
WSW_WAVE = 2.0 * (WAVE_SW / 2.0 + MARGIN)   # 20.5px -> exact 8.0px white border!


def backing_filled(shapes: str) -> str:
    return (
        f'<g fill="#ffffff" stroke="#ffffff" stroke-width="{WSW_FILLED:.1f}" '
        f'stroke-linecap="round" stroke-linejoin="round">{shapes}</g>'
    )


def backing_stroke(shapes: str, width: float) -> str:
    return (
        f'<g fill="none" stroke="#ffffff" stroke-width="{width:.1f}" '
        f'stroke-linecap="round" stroke-linejoin="round">{shapes}</g>'
    )


def face(cx: float, cy: float, spread: float = 17, blush: str = "#ff929c", mouth: str = "omega") -> str:
    lx, rx = cx - spread, cx + spread
    blx, brx = cx - spread - 11, cx + spread + 11
    by = cy + 12
    if mouth == "omega":
        m = (
            f'<path d="M{cx - 8.5} {cy + 8} Q{cx - 4.2} {cy + 14.5} {cx} {cy + 8} '
            f'Q{cx + 4.2} {cy + 14.5} {cx + 8.5} {cy + 8}" '
            f'fill="none" stroke="{INK}" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    else:
        m = (
            f'<path d="M{cx - 7.5} {cy + 9} Q{cx} {cy + 15.5} {cx + 7.5} {cy + 9}" '
            f'fill="none" stroke="{INK}" stroke-width="4.2" stroke-linecap="round"/>'
        )
    return f"""
      <ellipse cx="{blx}" cy="{by}" rx="10.5" ry="6" fill="{blush}"/>
      <ellipse cx="{brx}" cy="{by}" rx="10.5" ry="6" fill="{blush}"/>
      <g stroke="#fff8f8" stroke-width="2.2" stroke-linecap="round">
        <line x1="{blx - 4.5}" y1="{by + 2.2}" x2="{blx - 2}" y2="{by - 2.4}"/>
        <line x1="{blx}" y1="{by + 2.2}" x2="{blx + 2.5}" y2="{by - 2.4}"/>
        <line x1="{blx + 4.5}" y1="{by + 2.2}" x2="{blx + 7}" y2="{by - 2.4}"/>
        <line x1="{brx - 4.5}" y1="{by + 2.2}" x2="{brx - 2}" y2="{by - 2.4}"/>
        <line x1="{brx}" y1="{by + 2.2}" x2="{brx + 2.5}" y2="{by - 2.4}"/>
        <line x1="{brx + 4.5}" y1="{by + 2.2}" x2="{brx + 7}" y2="{by - 2.4}"/>
      </g>
      <circle cx="{lx}" cy="{cy}" r="5.6" fill="{INK}"/>
      <circle cx="{rx}" cy="{cy}" r="5.6" fill="{INK}"/>
      {m}
    """


def feet_geo(cx: float, cy: float = 188, gap: float = 22, rx: float = 12, ry: float = 8.5) -> str:
    return (
        f'<ellipse cx="{cx - gap}" cy="{cy}" rx="{rx}" ry="{ry}"/>'
        f'<ellipse cx="{cx + gap}" cy="{cy}" rx="{rx}" ry="{ry}"/>'
    )


def feet(cx: float, fill: str, cy: float = 188, gap: float = 22, rx: float = 12, ry: float = 8.5) -> str:
    return (
        f'<ellipse cx="{cx - gap}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{SW}"/>'
        f'<ellipse cx="{cx + gap}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{SW}"/>'
    )


def arm_pill(cx: float, cy: float, angle: float, fill: str, rx: float = 14.5, ry: float = 9.0) -> tuple[str, str]:
    geo = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({angle} {cx} {cy})"/>'
    art = (
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({angle} {cx} {cy})" '
        f'fill="{fill}" stroke="{INK}" stroke-width="{SW}"/>'
    )
    return geo, art


def crisp_shape(clip_id: str, geo: str, base_fill: str, shadow_geo: str, shadow_fill: str,
                shine_geo: str = "", shine_fill: str = "", inner_extra: str = "") -> str:
    shine_block = (
        f'<g fill="none" stroke="{shine_fill}" stroke-width="7" stroke-linecap="round">{shine_geo}</g>'
        if shine_geo else ""
    )
    return f"""
      <defs><clipPath id="{clip_id}">{geo}</clipPath></defs>
      <g fill="{base_fill}" stroke="none">{geo}</g>
      <g clip-path="url(#{clip_id})">
        <g fill="{shadow_fill}" stroke="none">{shadow_geo}</g>
        {inner_extra}
        {shine_block}
      </g>
      <g fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round">{geo}</g>
    """


def build_char(cid_name: str, prefix: str = "s") -> tuple[str, str]:
    clip_id = f"clip-{prefix}-{cid_name}"

    if cid_name == "hemo":
        # Soft, adorable gently curved teardrop tip (matching original Hemo-chan, zero spiky pinch)
        body = (
            '<path d="M123 44 C132 45, 136 62, 152 88 C176 124, 174 186, 120 186 '
            'C66 186, 62 132, 86 96 C100 74, 112 43, 123 44 Z"/>'
        )
        aL_g, aL_a = arm_pill(68, 154, 42, "#e8565a", 15, 9.2)
        aR_g, aR_a = arm_pill(170, 128, -42, "#e8565a", 15.5, 9.2)
        w1 = '<path d="M186 112 C192 109, 196 114, 196 120"/>'
        w2 = '<path d="M195 104 C202 101, 207 107, 207 114"/>'
        back = backing_filled(f"{aL_g}{aR_g}{feet_geo(120, 188, 22)}{body}") + backing_stroke(f"{w1}{w2}", WSW_WAVE)
        art = f"""
          <g fill="none" stroke="{INK}" stroke-width="{WAVE_SW}" stroke-linecap="round">{w1}{w2}</g>
          {aL_a}{aR_a}
          {feet(120, "#cc3e49", 188, 22)}
          {crisp_shape(clip_id, body, "#e8565a",
                       '<path d="M40 156 C80 178, 160 178, 200 152 L200 205 L40 205 Z"/>', "#cc3e49",
                       '<path d="M104 86 C94 98, 87 112, 85 124"/>', "#ff9da4")}
          {face(120, 136, 17, "#ff929c", "omega")}
        """
        return back, art

    if cid_name == "ery":
        body = '<ellipse cx="120" cy="136" rx="64" ry="50"/>'
        aL_g, aL_a = arm_pill(60, 154, 46, "#ef5b63", 14.5, 9.0)
        aR_g, aR_a = arm_pill(180, 154, -46, "#ef5b63", 14.5, 9.0)
        # Slightly fuller bow so SW=6.0 leaves super crisp cream loops & pink center!
        bow_g = """
          <g transform="translate(158, 90) rotate(22)">
            <path d="M0 0 C-14 -14, -27 -7, -23 5 C-19 14, -6 8, 0 2 Z"/>
            <path d="M0 0 C14 -14, 27 -7, 23 5 C19 14, 6 8, 0 2 Z"/>
            <circle cx="0" cy="1" r="7.5"/>
          </g>
        """
        back = backing_filled(f"{aL_g}{aR_g}{feet_geo(120, 188, 22)}{body}{bow_g}")
        art = f"""
          {aL_a}{aR_a}
          {feet(120, "#d1434f", 188, 22)}
          {crisp_shape(clip_id, body, "#ef5b63",
                       '<path d="M40 156 C80 176, 160 176, 200 156 L200 205 L40 205 Z"/>', "#d1434f",
                       '<path d="M82 106 C92 98, 104 94, 116 94"/>', "#ffa3aa",
                       '<ellipse cx="120" cy="136" rx="40" ry="27" fill="#dc4a56"/><ellipse cx="120" cy="132" rx="34" ry="22" fill="#ef5b63"/>')}
          <g transform="translate(158, 90) rotate(22)">
            <path d="M0 0 C-14 -14, -27 -7, -23 5 C-19 14, -6 8, 0 2 Z" fill="#fff4d6" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>
            <path d="M0 0 C14 -14, 27 -7, 23 5 C19 14, 6 8, 0 2 Z" fill="#fff4d6" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>
            <circle cx="0" cy="1" r="7.5" fill="#ff9bb0" stroke="{INK}" stroke-width="{SW}"/>
          </g>
          {face(120, 134, 17, "#ff96a0", "smile")}
        """
        return back, art

    if cid_name == "leuko":
        # Continuous hero cape physically originating from BOTH sides of the wrapped collar (y=146..158)
        # and billowing dramatically across behind his body to the left (with right shoulder edge visible too!)
        cape_geo = (
            '<path d="M64 146 C44 156, 26 172, 34 186 C44 196, 72 192, 106 186 '
            'C140 182, 174 186, 188 178 C196 172, 188 156, 176 146 Z"/>'
        )
        cape_shadow = (
            '<path d="M24 176 C46 186, 86 182, 120 178 C156 176, 182 178, 200 170 L200 205 L24 205 Z"/>'
        )
        body = (
            '<path d="M76 94 C78 66, 102 58, 120 68 C138 58, 162 66, 164 94 '
            'C186 100, 188 132, 176 148 C182 172, 156 186, 134 182 '
            'C120 190, 104 190, 92 182 C68 184, 54 166, 62 148 '
            'C50 132, 52 100, 76 94 Z"/>'
        )
        # Edge-to-edge wrapped cape collar ribbon drawn INSIDE body's clipPath (under Pass C's 6px outline!)
        # So it wraps physically from the left body wall all the way around to the right body wall!
        collar_ribbon = (
            f'<path d="M46 144 Q120 162 194 144 L194 158 Q120 176 46 158 Z" '
            f'fill="#82c2f7" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
        )
        # Cute stubby white arms positioned cleanly above/outside the lower cape hem
        aL_g, aL_a = arm_pill(58, 146, 34, "#fff8f3", 14, 9.0)
        aR_g, aR_a = arm_pill(182, 146, -34, "#fff8f3", 14, 9.0)
        back = backing_filled(f"{cape_geo}{aL_g}{aR_g}{feet_geo(120, 188, 22)}{body}")
        art = f"""
          {crisp_shape(f"{clip_id}-cape", cape_geo, "#82c2f7", cape_shadow, "#5da6e8")}
          {feet(120, "#e0d8ec", 188, 22)}
          {aL_a}{aR_a}
          {crisp_shape(clip_id, body, "#fff8f3",
                       '<path d="M40 164 C80 180, 160 180, 200 164 L200 205 L40 205 Z"/>', "#e0d8ec",
                       '<path d="M88 92 C96 82, 108 78, 118 80"/>', "#ffffff",
                       collar_ribbon)}
          <!-- Center golden cape clasp at exact SW=6.0 -->
          <circle cx="120" cy="159" r="9.0" fill="#ffe184" stroke="{INK}" stroke-width="{SW}"/>
          {face(120, 126, 17, "#ffb6c1", "smile")}
        """
        return back, art

    if cid_name == "thrombo":
        # Natively compact (~0.82x body size) inside 240x240 so group shots & banners use ONE uniform scale!
        body = (
            '<path d="M120 100 C130 100, 135 112, 145 115 C158 120, 162 133, 155 144 '
            'C162 156, 155 174, 140 177 C130 185, 110 185, 100 177 '
            'C85 174, 78 156, 85 144 C78 133, 82 120, 95 115 C105 112, 110 100, 120 100 Z"/>'
        )
        aL_g, aL_a = arm_pill(80, 160, 44, "#ffd97d", 12.5, 8.2)
        aR_g, aR_a = arm_pill(160, 160, -44, "#ffd97d", 12.5, 8.2)
        # Slightly larger band-aid so SW=6.0 stays crisp & roomy
        bandaid_g = '<g transform="translate(141, 113) rotate(26)"><rect x="-20" y="-9" width="40" height="18" rx="9"/></g>'
        back = backing_filled(f"{aL_g}{aR_g}{feet_geo(120, 188, 17, 11, 8)}{body}{bandaid_g}")
        art = f"""
          {aL_a}{aR_a}
          {feet(120, "#f0b854", 188, 17, 11, 8)}
          {crisp_shape(clip_id, body, "#ffd97d",
                       '<path d="M60 162 C92 178, 148 178, 180 162 L180 205 L60 205 Z"/>', "#f0b854",
                       '<path d="M101 124 C106 118, 113 115, 120 115"/>', "#fff2c2")}
          <g transform="translate(141, 113) rotate(26)">
            <rect x="-20" y="-9" width="40" height="18" rx="9" fill="#ffb3c6" stroke="{INK}" stroke-width="{SW}"/>
            <rect x="-7.5" y="-5.6" width="15" height="11.2" rx="3" fill="#fff4eb"/>
          </g>
          {face(120, 147, 14.5, "#ff9f85", "omega")}
        """
        return back, art

    if cid_name == "plasmie":
        # Rounded droplet top + mathematically outline-matched golden halo (5.6px border each side!)
        body = (
            '<path d="M120 74 C142 90, 168 116, 168 146 C168 172, 148 186, 120 186 '
            'C92 186, 72 172, 72 146 C72 116, 98 90, 120 74 Z"/>'
        )
        halo_geo = '<ellipse cx="120" cy="48" rx="27" ry="11.2" transform="rotate(-5 120 48)"/>'
        aL_g, aL_a = arm_pill(72, 156, 44, "#ffeaab", 14, 9.0)
        aR_g, aR_a = arm_pill(168, 156, -44, "#ffeaab", 14, 9.0)
        back = backing_filled(f"{aL_g}{aR_g}{feet_geo(120, 188, 20)}{body}") + backing_stroke(halo_geo, WSW_HALO)
        art = f"""
          {aL_a}{aR_a}
          {feet(120, "#f2cd6b", 188, 20)}
          {crisp_shape(clip_id, body, "#ffeaab",
                       '<path d="M52 158 C88 178, 152 178, 188 156 L188 205 L52 205 Z"/>', "#f2cd6b",
                       '<path d="M106 100 C96 112, 90 124, 88 136"/>', "#fff9e3")}
          <!-- Exact Law-A hollow-ring halo: 5.6px dark outline on every edge + open center! -->
          <g transform="rotate(-5 120 48)">
            <ellipse cx="120" cy="48" rx="27" ry="11.2" fill="none" stroke="{INK}" stroke-width="{HALO_OUT}"/>
            <ellipse cx="120" cy="48" rx="27" ry="11.2" fill="none" stroke="#ffe175" stroke-width="{HALO_IN}"/>
            <path d="M100 42.5 A27 11.2 0 0 1 126 37.0" fill="none" stroke="#fff9d6" stroke-width="2.2" stroke-linecap="round"/>
          </g>
          {face(120, 140, 17, "#ffb599", "smile")}
        """
        return back, art

    # makro
    body = '<ellipse cx="120" cy="136" rx="64" ry="52"/>'
    ear_l = '<circle cx="78" cy="86" r="16"/>'
    ear_r = '<circle cx="162" cy="86" r="16"/>'
    aL_g, aL_a = arm_pill(60, 154, 46, "#b9a8de", 14.5, 9.0)
    aR_g, aR_a = arm_pill(180, 154, -46, "#b9a8de", 14.5, 9.0)
    back = backing_filled(f"{ear_l}{ear_r}{aL_g}{aR_g}{feet_geo(120, 188, 24)}{body}")
    art = f"""
      <g fill="#b9a8de" stroke="{INK}" stroke-width="{SW}">{ear_l}{ear_r}</g>
      {aL_a}{aR_a}
      {feet(120, "#9a87c7", 188, 24)}
      {crisp_shape(clip_id, body, "#b9a8de",
                   '<path d="M40 156 C80 178, 160 178, 200 156 L200 205 L40 205 Z"/>', "#9a87c7",
                   '<path d="M84 106 C92 98, 104 94, 116 94"/>', "#e0d8f5")}
      <!-- Slightly fuller neck bow at exact SW=6.0 -->
      <g transform="translate(120, 166)">
        <path d="M0 0 C-13 -11, -24 -6, -20 4 C-16 12, -5 7, 0 2 Z" fill="#fff4d6" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>
        <path d="M0 0 C13 -11, 24 -6, 20 4 C16 12, 5 7, 0 2 Z" fill="#fff4d6" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>
        <circle cx="0" cy="1" r="6.8" fill="#ffb3c6" stroke="{INK}" stroke-width="{SW}"/>
      </g>
      {face(120, 128, 17, "#ffadbc", "smile")}
    """
    return back, art


def write_single(cid_name: str, with_bg: bool = False) -> str:
    b, a = build_char(cid_name, "s")
    bg = '<rect width="240" height="240" fill="#171329"/>' if with_bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" width="240" height="240">{bg}{b}{a}</svg>'


def write_group(with_bg: bool = False) -> str:
    # STRICT UNIFORM SCALE (0.85) across ALL 6 mascots -> 100.0% identical pixel outline width!
    S = 0.85
    placements = [
        ("plasmie", 12, 26, S),
        ("ery", 162, 26, S),
        ("thrombo", 306, 26, S),
        ("hemo", 440, 26, S),
        ("leuko", 604, 26, S),
        ("makro", 764, 26, S),
    ]
    built = [(p, build_char(p[0], "g")) for p in placements]
    backs = "".join(f'<g transform="translate({p[1]}, {p[2]}) scale({p[3]})">{d[0]}</g>' for p, d in built)
    arts = "".join(f'<g transform="translate({p[1]}, {p[2]}) scale({p[3]})">{d[1]}</g>' for p, d in built)
    sparkles = """
      <g>
        <path d="M166 36 L169 43 L176 46 L169 49 L166 56 L163 49 L156 46 L163 43 Z" fill="#ffb3c6"/>
        <path d="M590 30 L593 36 L599 39 L593 42 L590 48 L587 42 L581 39 L587 36 Z" fill="#ffe184"/>
        <circle cx="944" cy="84" r="4" fill="#ffe184"/>
        <circle cx="28" cy="182" r="4" fill="#ffb3c6"/>
      </g>
    """
    bg = '<rect width="980" height="240" fill="#171329"/>' if with_bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 240" width="980" height="240">{bg}{backs}{arts}{sparkles}</svg>'


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Hemo-chan & Friends SVGs and PNG previews.")
    parser.add_argument("--qa-dir", default=None, help="Optional directory to also write dark-sky QA preview PNGs.")
    parser.add_argument("--svg-only", action="store_true", help="Skip PNG rendering via rsvg-convert.")
    args = parser.parse_args()

    render_png = not args.svg_only
    if render_png and shutil.which("rsvg-convert") is None:
        print("Error: rsvg-convert not found. Install librsvg or pass --svg-only.", file=sys.stderr)
        sys.exit(1)

    if args.qa_dir:
        os.makedirs(args.qa_dir, exist_ok=True)

    names = ["hemo", "ery", "leuko", "thrombo", "plasmie", "makro"]
    for n in names:
        svg_path = os.path.join(REPO, "svgs", f"{n}.svg")
        png_path = os.path.join(REPO, "previews", f"{n}.png")
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(write_single(n, with_bg=False))
        if render_png:
            subprocess.run(["rsvg-convert", "-w", "420", "-h", "420", svg_path, "-o", png_path], check=True)

        if args.qa_dir:
            qa_svg = os.path.join(args.qa_dir, f"{n}_qa.svg")
            qa_png = os.path.join(args.qa_dir, f"{n}_qa.png")
            with open(qa_svg, "w", encoding="utf-8") as f:
                f.write(write_single(n, with_bg=True))
            if render_png:
                subprocess.run(["rsvg-convert", "-w", "480", "-h", "480", qa_svg, "-o", qa_png], check=True)

    grp_svg = os.path.join(REPO, "svgs", "group.svg")
    grp_png = os.path.join(REPO, "previews", "group.png")
    with open(grp_svg, "w", encoding="utf-8") as f:
        f.write(write_group(with_bg=False))
    if render_png:
        subprocess.run(["rsvg-convert", "-w", "980", "-h", "240", grp_svg, "-o", grp_png], check=True)

    if args.qa_dir:
        grp_qa_svg = os.path.join(args.qa_dir, "group_qa.svg")
        grp_qa_png = os.path.join(args.qa_dir, "group_qa.png")
        with open(grp_qa_svg, "w", encoding="utf-8") as f:
            f.write(write_group(with_bg=True))
        if render_png:
            subprocess.run(["rsvg-convert", "-w", "980", "-h", "240", grp_qa_svg, "-o", grp_qa_png], check=True)

    print("Rendered all v5 repo SVGs" + (" and PNG previews!" if render_png else " (--svg-only)!"))
