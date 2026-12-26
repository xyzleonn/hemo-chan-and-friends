#!/usr/bin/env python3
import os
import subprocess

OUT_DIR = "/home/leon/.gemini/antigravity/brain/b6f11238-6be8-483d-a5a1-348b32efd579/scratch/v4"
os.makedirs(OUT_DIR, exist_ok=True)

INK = "#4a1f1c"
SW = 6.0
WSW = 22.0


def backing(shapes: str) -> str:
    return (
        f'<g fill="#ffffff" stroke="#ffffff" stroke-width="{WSW}" '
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
            f'fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    else:
        m = (
            f'<path d="M{cx - 7.5} {cy + 9} Q{cx} {cy + 15.5} {cx + 7.5} {cy + 9}" '
            f'fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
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


def feet_geo(cx: float, cy: float = 188, gap: float = 22) -> str:
    return (
        f'<ellipse cx="{cx - gap}" cy="{cy}" rx="12" ry="8.5"/>'
        f'<ellipse cx="{cx + gap}" cy="{cy}" rx="12" ry="8.5"/>'
    )


def feet(cx: float, fill: str, cy: float = 188, gap: float = 22) -> str:
    return (
        f'<ellipse cx="{cx - gap}" cy="{cy}" rx="12" ry="8.5" fill="{fill}" stroke="{INK}" stroke-width="{SW}"/>'
        f'<ellipse cx="{cx + gap}" cy="{cy}" rx="12" ry="8.5" fill="{fill}" stroke="{INK}" stroke-width="{SW}"/>'
    )


def arm_pill(cx: float, cy: float, angle: float, fill: str, rx: float = 15, ry: float = 9.5) -> tuple[str, str]:
    geo = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({angle} {cx} {cy})"/>'
    art = (
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({angle} {cx} {cy})" '
        f'fill="{fill}" stroke="{INK}" stroke-width="{SW}"/>'
    )
    return geo, art


def crisp_body(clip_id: str, body_geo: str, base_fill: str, shadow_geo: str, shadow_fill: str,
               shine_geo: str, shine_fill: str, inner_extra: str = "") -> str:
    return f"""
      <defs><clipPath id="{clip_id}">{body_geo}</clipPath></defs>
      <g fill="{base_fill}" stroke="none">{body_geo}</g>
      <g clip-path="url(#{clip_id})">
        <g fill="{shadow_fill}" stroke="none">{shadow_geo}</g>
        {inner_extra}
        <g fill="none" stroke="{shine_fill}" stroke-width="7" stroke-linecap="round">{shine_geo}</g>
      </g>
      <g fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round">{body_geo}</g>
    """


def build_char(cid_name: str, prefix: str = "s") -> tuple[str, str]:
    clip_id = f"clip-{prefix}-{cid_name}"

    if cid_name == "hemo":
        body = '<path d="M120 44 C123 64, 138 76, 156 102 C178 134, 174 186, 120 186 C66 186, 62 134, 88 100 C104 78, 112 60, 120 44 Z"/>'
        aL_g, aL_a = arm_pill(68, 154, 42, "#e8565a", 15, 9.2)
        aR_g, aR_a = arm_pill(170, 128, -42, "#e8565a", 15.5, 9.2)
        w1 = '<path d="M186 112 C192 109, 196 114, 196 120"/>'
        w2 = '<path d="M195 104 C202 101, 207 107, 207 114"/>'
        back = backing(f"{aL_g}{aR_g}{feet_geo(120, 188, 22)}{body}{w1}{w2}")
        art = f"""
          <g fill="none" stroke="{INK}" stroke-width="4.2" stroke-linecap="round">{w1}{w2}</g>
          {aL_a}{aR_a}
          {feet(120, "#cc3e49", 188, 22)}
          {crisp_body(clip_id, body, "#e8565a",
                      '<path d="M40 156 C80 178, 160 178, 200 152 L200 205 L40 205 Z"/>', "#cc3e49",
                      '<path d="M106 86 C96 98, 89 112, 87 124"/>', "#ff9da4")}
          {face(120, 136, 17, "#ff929c", "omega")}
        """
        return back, art

    if cid_name == "ery":
        body = '<ellipse cx="120" cy="136" rx="64" ry="50"/>'
        aL_g, aL_a = arm_pill(60, 154, 46, "#ef5b63", 14.5, 9)
        aR_g, aR_a = arm_pill(180, 154, -46, "#ef5b63", 14.5, 9)
        bow_g = """
          <g transform="translate(158, 92) rotate(22)">
            <path d="M0 0 C-12 -12, -24 -6, -20 4 C-16 12, -5 7, 0 2 Z"/>
            <path d="M0 0 C12 -12, 24 -6, 20 4 C16 12, 5 7, 0 2 Z"/>
            <circle cx="0" cy="1" r="6"/>
          </g>
        """
        back = backing(f"{aL_g}{aR_g}{feet_geo(120, 188, 22)}{body}{bow_g}")
        art = f"""
          {aL_a}{aR_a}
          {feet(120, "#d1434f", 188, 22)}
          {crisp_body(clip_id, body, "#ef5b63",
                      '<path d="M40 156 C80 176, 160 176, 200 156 L200 205 L40 205 Z"/>', "#d1434f",
                      '<path d="M82 106 C92 98, 104 94, 116 94"/>', "#ffa3aa",
                      '<ellipse cx="120" cy="136" rx="40" ry="27" fill="#dc4a56"/><ellipse cx="120" cy="132" rx="34" ry="22" fill="#ef5b63"/>')}
          <g transform="translate(158, 92) rotate(22)">
            <path d="M0 0 C-12 -12, -24 -6, -20 4 C-16 12, -5 7, 0 2 Z" fill="#fff4d6" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>
            <path d="M0 0 C12 -12, 24 -6, 20 4 C16 12, 5 7, 0 2 Z" fill="#fff4d6" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>
            <circle cx="0" cy="1" r="6" fill="#ff9bb0" stroke="{INK}" stroke-width="5"/>
          </g>
          {face(120, 134, 17, "#ff96a0", "smile")}
        """
        return back, art

    if cid_name == "leuko":
        # Fluttering hero cape billowing diagonally behind to the LEFT like a real classic hero cape!
        cape = (
            '<path d="M126 112 C96 106, 62 118, 42 138 '
            'C30 150, 26 168, 38 176 C52 184, 72 178, 96 172 '
            'C134 166, 166 154, 162 126 Z"/>'
        )
        body = (
            '<path d="M76 96 C78 68, 102 60, 120 70 C138 60, 162 68, 164 96 '
            'C186 102, 188 134, 174 148 C180 172, 156 186, 134 182 '
            'C120 190, 104 190, 92 182 C68 184, 54 166, 62 148 '
            'C50 134, 52 102, 76 96 Z"/>'
        )
        # Cute lowered stubby white arms (one cheerfully raised!)
        aL_g, aL_a = arm_pill(64, 156, 42, "#fff8f3", 14, 9)
        aR_g, aR_a = arm_pill(178, 148, -38, "#fff8f3", 14.5, 9)
        back = backing(f"{cape}{aL_g}{aR_g}{feet_geo(120, 188, 22)}{body}")
        art = f"""
          <!-- Flowing fluttering hero cape billowing to the left -->
          <path d="M126 112 C96 106, 62 118, 42 138 C30 150, 26 168, 38 176 C52 184, 72 178, 96 172 C134 166, 166 154, 162 126 Z"
                fill="#82c2f7" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>
          <!-- Cape shadow fold -->
          <path d="M36 160 C42 170, 58 174, 82 168 C64 176, 46 180, 36 172 Z" fill="#5da6e8"/>
          {feet(120, "#e0d8ec", 188, 22)}
          {aL_a}{aR_a}
          {crisp_body(clip_id, body, "#fff8f3",
                      '<path d="M40 158 C80 178, 160 178, 200 158 L200 205 L40 205 Z"/>', "#e0d8ec",
                      '<path d="M88 94 C96 84, 108 80, 118 82"/>', "#ffffff")}
          <!-- Cute sky-blue hero ribbon scarf + tiny golden star clasp tucked under chin -->
          <path d="M88 158 Q120 168 152 158" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
          <path d="M88 158 Q120 168 152 158" fill="none" stroke="#8ec8ff" stroke-width="5" stroke-linecap="round"/>
          <circle cx="120" cy="164" r="6.5" fill="#ffe184" stroke="{INK}" stroke-width="4.5"/>
          {face(120, 132, 17, "#ffb6c1", "smile")}
        """
        return back, art

    if cid_name == "thrombo":
        body = (
            '<path d="M120 82 C132 82, 138 96, 150 100 C166 106, 170 122, 162 136 '
            'C170 150, 162 172, 144 176 C132 186, 108 186, 96 176 '
            'C78 172, 70 150, 78 136 C70 122, 74 106, 90 100 C102 96, 108 82, 120 82 Z"/>'
        )
        aL_g, aL_a = arm_pill(72, 156, 44, "#ffd97d", 13.5, 8.8)
        aR_g, aR_a = arm_pill(168, 156, -44, "#ffd97d", 13.5, 8.8)
        bandaid_g = '<g transform="translate(142, 98) rotate(26)"><rect x="-19" y="-8" width="38" height="16" rx="8"/></g>'
        back = backing(f"{aL_g}{aR_g}{feet_geo(120, 188, 19)}{body}{bandaid_g}")
        art = f"""
          {aL_a}{aR_a}
          {feet(120, "#f0b854", 188, 19)}
          {crisp_body(clip_id, body, "#ffd97d",
                      '<path d="M52 158 C88 176, 152 176, 188 158 L188 205 L52 205 Z"/>', "#f0b854",
                      '<path d="M98 112 C104 104, 112 100, 120 100"/>', "#fff2c2")}
          <g transform="translate(142, 98) rotate(26)">
            <rect x="-19" y="-8" width="38" height="16" rx="8" fill="#ffb3c6" stroke="{INK}" stroke-width="5.2"/>
            <rect x="-7" y="-5.2" width="14" height="10.4" rx="3" fill="#fff4eb"/>
          </g>
          {face(120, 138, 16, "#ff9f85", "omega")}
        """
        return back, art

    if cid_name == "plasmie":
        # Softer, rounder crown so halo sits naturally & snugly above!
        body = (
            '<path d="M120 68 C142 86, 168 112, 168 144 C168 172, 148 186, 120 186 '
            'C92 186, 72 172, 72 144 C72 112, 98 86, 120 68 Z"/>'
        )
        halo_g = '<ellipse cx="120" cy="54" rx="20" ry="6.2" transform="rotate(-5 120 54)"/>'
        aL_g, aL_a = arm_pill(72, 154, 44, "#ffeaab", 14, 9)
        aR_g, aR_a = arm_pill(168, 154, -44, "#ffeaab", 14, 9)
        back = backing(f"{halo_g}{aL_g}{aR_g}{feet_geo(120, 188, 20)}{body}")
        art = f"""
          {aL_a}{aR_a}
          {feet(120, "#f2cd6b", 188, 20)}
          {crisp_body(clip_id, body, "#ffeaab",
                      '<path d="M52 158 C88 178, 152 178, 188 156 L188 205 L52 205 Z"/>', "#f2cd6b",
                      '<path d="M106 96 C96 108, 90 120, 88 132"/>', "#fff9e3")}
          <!-- Delicate tilted golden halo sitting snugly above the crown -->
          <g transform="rotate(-5 120 54)">
            <ellipse cx="120" cy="54" rx="20" ry="6.2" fill="none" stroke="{INK}" stroke-width="8.5"/>
            <ellipse cx="120" cy="54" rx="20" ry="6.2" fill="none" stroke="#ffe175" stroke-width="4.5"/>
            <path d="M105 50.8 A20 6.2 0 0 1 124 47.9" fill="none" stroke="#fff9d6" stroke-width="2" stroke-linecap="round"/>
          </g>
          {face(120, 138, 17, "#ffb599", "smile")}
        """
        return back, art

    # makro
    body = '<ellipse cx="120" cy="136" rx="64" ry="52"/>'
    ear_l = '<circle cx="78" cy="86" r="16"/>'
    ear_r = '<circle cx="162" cy="86" r="16"/>'
    aL_g, aL_a = arm_pill(60, 154, 46, "#b9a8de", 14.5, 9)
    aR_g, aR_a = arm_pill(180, 154, -46, "#b9a8de", 14.5, 9)
    back = backing(f"{ear_l}{ear_r}{aL_g}{aR_g}{feet_geo(120, 188, 24)}{body}")
    art = f"""
      <g fill="#b9a8de" stroke="{INK}" stroke-width="{SW}">{ear_l}{ear_r}</g>
      {aL_a}{aR_a}
      {feet(120, "#9a87c7", 188, 24)}
      {crisp_body(clip_id, body, "#b9a8de",
                  '<path d="M40 156 C80 178, 160 178, 200 156 L200 205 L40 205 Z"/>', "#9a87c7",
                  '<path d="M84 106 C92 98, 104 94, 116 94"/>', "#e0d8f5")}
      <g transform="translate(120, 166)">
        <path d="M0 0 C-10 -8, -18 -4, -15 3 C-12 9, -4 5, 0 2 Z" fill="#fff4d6" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
        <path d="M0 0 C10 -8, 18 -4, 15 3 C12 9, 4 5, 0 2 Z" fill="#fff4d6" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
        <circle cx="0" cy="1" r="4.8" fill="#ffb3c6" stroke="{INK}" stroke-width="4.2"/>
      </g>
      {face(120, 130, 17, "#ffadbc", "smile")}
    """
    return back, art


def write_single(cid_name: str, with_bg: bool = False) -> str:
    b, a = build_char(cid_name, "s")
    bg = '<rect width="240" height="240" fill="#171329"/>' if with_bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" width="240" height="240">{bg}{b}{a}</svg>'


def write_group(with_bg: bool = False) -> str:
    placements = [
        ("plasmie", 20, 32, 0.84),
        ("ery", 168, 36, 0.84),
        ("thrombo", 312, 68, 0.72),
        ("hemo", 422, 16, 0.94),
        ("leuko", 602, 32, 0.86),
        ("makro", 764, 34, 0.86),
    ]
    built = [(p, build_char(p[0], "g")) for p in placements]
    backs = "".join(f'<g transform="translate({p[1]}, {p[2]}) scale({p[3]})">{d[0]}</g>' for p, d in built)
    arts = "".join(f'<g transform="translate({p[1]}, {p[2]}) scale({p[3]})">{d[1]}</g>' for p, d in built)
    sparkles = """
      <g>
        <path d="M166 38 L169 45 L176 48 L169 51 L166 58 L163 51 L156 48 L163 45 Z" fill="#ffb3c6"/>
        <path d="M558 30 L561 36 L567 39 L561 42 L558 48 L555 42 L549 39 L555 36 Z" fill="#ffe184"/>
        <circle cx="932" cy="84" r="4" fill="#ffe184"/>
        <circle cx="34" cy="182" r="4" fill="#ffb3c6"/>
      </g>
    """
    bg = '<rect width="980" height="260" fill="#171329"/>' if with_bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 260" width="980" height="260">{bg}{backs}{arts}{sparkles}</svg>'


names = ["hemo", "ery", "leuko", "thrombo", "plasmie", "makro"]
for n in names:
    svg_preview = os.path.join(OUT_DIR, f"{n}_preview.svg")
    png_preview = os.path.join(OUT_DIR, f"{n}.png")
    with open(svg_preview, "w", encoding="utf-8") as f:
        f.write(write_single(n, with_bg=True))
    subprocess.run(["rsvg-convert", "-w", "420", "-h", "420", svg_preview, "-o", png_preview], check=True)

grp_svg = os.path.join(OUT_DIR, "group_preview.svg")
grp_png = os.path.join(OUT_DIR, "group.png")
with open(grp_svg, "w", encoding="utf-8") as f:
    f.write(write_group(with_bg=True))
subprocess.run(["rsvg-convert", "-w", "980", "-h", "260", grp_svg, "-o", grp_png], check=True)

print("Rendered all v4 PNGs to", OUT_DIR)
