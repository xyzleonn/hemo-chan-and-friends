#!/usr/bin/env python3
"""
Generates the custom "Hemo Bubble" cute vector display font (A-Z, &, !)
and the animated + static "Hemo Chan and Friends" banner using the EXACT
same mathematical 2-tone opaque cel-shading + crisp vector outline tactic
as the Hemo-chan & Friends mascots.
"""
import os
import subprocess
import sys

sys.path.insert(0, "/home/leon/.gemini/antigravity/brain/b6f11238-6be8-483d-a5a1-348b32efd579/scratch")
import build_mascots as bm

REPO = "/home/leon/.gemini/antigravity/brain/b6f11238-6be8-483d-a5a1-348b32efd579/scratch/hemo-chan-and-friends"
FONT_DIR = os.path.join(REPO, "font")
BANNER_DIR = os.path.join(REPO, "banners")
os.makedirs(FONT_DIR, exist_ok=True)
os.makedirs(BANNER_DIR, exist_ok=True)

INK = "#4a1f1c"
# (base_fill, opaque_bottom_shadow, shine_dot) — exact same mascot palette!
PALETTE = [
    ("#ff8f99", "#eb6a78", "#ffd4d9"),  # strawberry pink
    ("#fff4d6", "#edd7a6", "#ffffff"),  # mochi cream
    ("#ffd97d", "#f0b854", "#fff4c9"),  # butter yellow
    ("#9ad0ff", "#72b2ed", "#e3f3ff"),  # sky blue
    ("#b9a8de", "#9a87c7", "#e6dff7"),  # cozy lavender
    ("#ef5b63", "#d1434f", "#ffa8ae"),  # coral crimson
]

# Clean, mathematically balanced bubble skeletons in 0..w x 0..60
# Cap line = 12, midline = 30, baseline = 48. Every letter shares exact height!
# Third element: (shine_x, shine_y) for ONE clean top-left glossy shine dot/pill (zero dashed noise!)
GLYPHS = {
    "A": (50, "M9 48 L20 12 L30 12 L41 48 M14 39 L36 39", (20, 19)),
    "B": (44, "M10 12 L10 48 M10 12 C35 12, 35 29, 10 30 C37 30, 37 48, 10 48", (10, 18)),
    "C": (38, "M30 17 C24 10, 9 12, 9 30 C9 48, 24 50, 30 43", (12, 19)),
    "D": (44, "M10 12 L10 48 M10 12 C38 12, 38 48, 10 48", (10, 18)),
    "E": (36, "M28 12 L10 12 L10 48 L28 48 M10 30 L24 30", (10, 18)),
    "F": (34, "M27 12 L10 12 L10 48 M10 30 L23 30", (10, 18)),
    "G": (42, "M31 17 C25 10, 9 12, 9 30 C9 48, 26 50, 33 41 L33 31 L22 31", (12, 19)),
    "H": (42, "M10 12 L10 48 M32 12 L32 48 M10 30 L32 30", (10, 18)),
    "I": (22, "M11 12 L11 48", (11, 18)),
    "J": (34, "M25 12 L25 38 C25 50, 9 50, 9 41", (25, 18)),
    "K": (40, "M10 12 L10 48 M31 12 L12 30 L31 48", (10, 18)),
    "L": (34, "M10 12 L10 48 L27 48", (10, 18)),
    "M": (48, "M9 48 L9 12 L24 32 L39 12 L39 48", (9, 18)),
    "N": (42, "M10 48 L10 12 L32 48 L32 12", (10, 18)),
    "O": (46, "M23 11 C9 11, 8 20, 8 30 C8 40, 9 49, 23 49 C37 49, 38 40, 38 30 C38 20, 37 11, 23 11 Z", (12, 19)),
    "P": (42, "M10 48 L10 12 C36 12, 36 32, 10 32", (10, 18)),
    "Q": (48, "M23 11 C9 11, 8 20, 8 30 C8 40, 9 49, 23 49 C37 49, 38 40, 38 30 C38 20, 37 11, 23 11 Z M30 40 L39 48", (12, 19)),
    "R": (44, "M10 48 L10 12 C36 12, 36 31, 10 31 M22 31 L34 48", (10, 18)),
    "S": (38, "M29 17 C25 10, 10 11, 10 20 C10 30, 29 29, 29 40 C29 49, 12 50, 9 42", (13, 17)),
    "T": (38, "M7 12 L31 12 M19 12 L19 48", (12, 12)),
    "U": (42, "M10 12 L10 36 C10 50, 32 50, 32 36 L32 12", (10, 18)),
    "V": (42, "M9 12 L21 48 L33 12", (11, 18)),
    "W": (52, "M8 12 L16 48 L26 24 L36 48 L44 12", (10, 18)),
    "X": (40, "M9 12 L31 48 M31 12 L9 48", (11, 17)),
    "Y": (40, "M9 12 L20 29 L31 12 M20 29 L20 48", (11, 17)),
    "Z": (38, "M9 12 L29 12 L9 48 L29 48", (13, 12)),
    "&": (42, "M31 47 L13 24 C8 16, 16 10, 23 13 C28 16, 26 23, 17 28 C7 33, 7 48, 19 48 C26 48, 31 41, 33 34", (15, 16)),
    "!": (22, "M11 12 L11 33 M11 47 L11 48", (11, 18)),
    " ": (20, "", (0, 0)),
}


# Playful Sanrio-sticker bounce & tilt pattern per letter: (dy, rotation_deg)
BOUNCES = [(-3.5, -5.5), (2.5, 4.0), (-2.0, -3.0), (3.0, 5.5), (-3.0, -2.0), (2.0, -4.5), (-1.5, 3.5)]


def render_word(text: str, y: float, canvas_w: float, scale: float = 1.0,
                tracking: float = 10.0, animate_start: float | None = None,
                step_s: float = 0.09, color_offset: int = 0, uid: str = "w",
                playful: bool = True, visual_outline_px: float = 3.8,
                visual_white_margin_px: float = 5.0) -> tuple[str, float]:
    total_w = sum((GLYPHS.get(ch.upper(), GLYPHS[" "])[0] + tracking) * scale for ch in text) - tracking * scale
    x = (canvas_w - total_w) / 2
    backs, outlines, fills, shadows, shines = [], [], [], [], []
    defs = []
    t = animate_start if animate_start is not None else 0.0
    c_idx = color_offset

    # Mathematically compensate stroke widths by `scale` so line 1 (large) and line 2 (smaller)
    # have 100% IDENTICAL visual dark outline & white sticker border thickness in pixels!
    fill_sw = 10.0
    ink_sw = fill_sw + 2.0 * (visual_outline_px / scale)
    white_sw = ink_sw + 2.0 * (visual_white_margin_px / scale)

    for i, ch in enumerate(text):
        gw, d, (sx, sy) = GLYPHS.get(ch.upper(), GLYPHS[" "])
        if ch != " " and d:
            fill, shadow, shine = PALETTE[c_idx % len(PALETTE)]
            clip_id = f"fc-{uid}-{i}"
            dy, rot = BOUNCES[(i + color_offset) % len(BOUNCES)] if playful else (0.0, 0.0)
            tx, ty = x, y + dy
            cx_g, cy_g = gw / 2, 30

            defs.append(f'<clipPath id="{clip_id}"><rect x="-16" y="37" width="{gw + 32}" height="32"/></clipPath>')

            if animate_start is not None:
                p_in = min(max((t / 7.0) * 100, 1.0), 65.0)
                anim_style = (
                    f'@keyframes pop-{uid}-{i} {{ '
                    f'0%, {max(p_in - 1.0, 0.0):.1f}% {{ opacity: 0; transform: translateY(8px); }} '
                    f'{p_in + 1.5:.1f}% {{ opacity: 1; transform: translateY(-4px); }} '
                    f'{p_in + 4.0:.1f}%, 88% {{ opacity: 1; transform: translateY(0px); }} '
                    f'95%, 100% {{ opacity: 0; transform: translateY(0px); }} '
                    f'}} '
                    f'.ltr-{uid}-{i} {{ opacity: 0; animation: pop-{uid}-{i} 7s ease-out infinite; }}'
                )
                defs.append(f'<style>{anim_style}</style>')
                backs.append(
                    f'<g transform="translate({tx:.1f} {ty:.1f}) rotate({rot:.1f} {cx_g * scale:.1f} {cy_g * scale:.1f}) scale({scale:.3f})">'
                    f'<g class="ltr-{uid}-{i}">'
                    f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{white_sw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
                    f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{ink_sw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
                    f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{fill_sw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
                    f'<path d="{d}" fill="none" stroke="{shadow}" stroke-width="{fill_sw:.2f}" stroke-linecap="round" stroke-linejoin="round" clip-path="url(#{clip_id})"/>'
                    f'<circle cx="{sx}" cy="{sy}" r="2.6" fill="{shine}"/>'
                    f'</g></g>'
                )
            else:
                tr = f'transform="translate({tx:.1f} {ty:.1f}) rotate({rot:.1f} {cx_g * scale:.1f} {cy_g * scale:.1f}) scale({scale:.3f})"'
                backs.append(f'<path {tr} d="{d}" fill="none" stroke="#ffffff" stroke-width="{white_sw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
                outlines.append(f'<path {tr} d="{d}" fill="none" stroke="{INK}" stroke-width="{ink_sw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
                fills.append(f'<path {tr} d="{d}" fill="none" stroke="{fill}" stroke-width="{fill_sw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
                shadows.append(f'<g {tr}><path d="{d}" fill="none" stroke="{shadow}" stroke-width="{fill_sw:.2f}" stroke-linecap="round" stroke-linejoin="round" clip-path="url(#{clip_id})"/></g>')
                shines.append(f'<g {tr}><circle cx="{sx}" cy="{sy}" r="2.6" fill="{shine}"/></g>')
            t += step_s
            c_idx += 1
        x += (gw + tracking) * scale

    defs_str = f'<defs>{"".join(defs)}</defs>' if defs else ""
    if animate_start is not None:
        return f'{defs_str}{"".join(backs)}', t
    return f'{defs_str}{"".join(backs)}{"".join(outlines)}{"".join(fills)}{"".join(shadows)}{"".join(shines)}', t


def build_font_specimen(with_bg: bool = False) -> str:
    w, h = 980, 350
    bg = '<rect width="980" height="350" fill="#171329"/>' if with_bg else ""
    r1, _ = render_word("ABCDEFGHI", 40, w, scale=1.08, tracking=14, color_offset=0, uid="r1")
    r2, _ = render_word("JKLMNOPQR", 136, w, scale=1.08, tracking=14, color_offset=2, uid="r2")
    r3, _ = render_word("STUVWXYZ&!", 232, w, scale=1.08, tracking=12, color_offset=4, uid="r3")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{bg}{r1}{r2}{r3}</svg>'


def build_banner(animated: bool = True, with_bg: bool = True) -> str:
    w, h = 980, 340
    bg = (
        '<defs>'
        '<radialGradient id="bsky" cx="50%" cy="35%" r="75%">'
        '<stop offset="0%" stop-color="#2a214d"/><stop offset="100%" stop-color="#171329"/>'
        '</radialGradient>'
        '<radialGradient id="glow1" cx="20%" cy="30%" r="40%">'
        '<stop offset="0%" stop-color="#ff8fb8" stop-opacity="0.22"/>'
        '<stop offset="100%" stop-color="#ff8fb8" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="glow2" cx="82%" cy="65%" r="42%">'
        '<stop offset="0%" stop-color="#8ec8ff" stop-opacity="0.20"/>'
        '<stop offset="100%" stop-color="#8ec8ff" stop-opacity="0"/>'
        '</radialGradient>'
        '</defs>'
        '<rect width="980" height="340" rx="28" fill="url(#bsky)"/>'
        '<rect width="980" height="340" rx="28" fill="url(#glow1)"/>'
        '<rect width="980" height="340" rx="28" fill="url(#glow2)"/>'
    ) if with_bg else ""

    t1, next_t = render_word("HEMO CHAN", 34, w, scale=1.22, tracking=14,
                             animate_start=(0.15 if animated else None), step_s=0.10, color_offset=0, uid="t1")
    t2, _ = render_word("AND FRIENDS", 118, w, scale=0.86, tracking=12,
                        animate_start=(next_t + 0.12 if animated else None), step_s=0.08, color_offset=2, uid="t2")

    # STRICT UNIFORM SCALE (0.56) for ALL 6 mascots -> 100% identical pixel outline width across the banner!
    S = 0.56
    placements = [
        ("plasmie", 82, 196, S),
        ("ery", 210, 196, S),
        ("thrombo", 330, 196, S),
        ("hemo", 442, 196, S),
        ("leuko", 580, 196, S),
        ("makro", 726, 196, S),
    ]
    built = [(p, bm.build_char(p[0], "bn")) for p in placements]
    backs = "".join(f'<g transform="translate({p[1]}, {p[2]}) scale({p[3]})">{d[0]}</g>' for p, d in built)
    arts = "".join(f'<g transform="translate({p[1]}, {p[2]}) scale({p[3]})">{d[1]}</g>' for p, d in built)

    sparkles = """
      <style>
        @keyframes twinkle { 0%, 100% { opacity: 1; transform: scale(1); } 50% { opacity: 0.45; transform: scale(0.85); } }
        .tw1 { transform-box: fill-box; transform-origin: center; animation: twinkle 2.4s ease-in-out infinite; }
        .tw2 { transform-box: fill-box; transform-origin: center; animation: twinkle 2.9s ease-in-out 0.8s infinite; }
        .tw3 { transform-box: fill-box; transform-origin: center; animation: twinkle 2.1s ease-in-out 0.4s infinite; }
      </style>
      <g>
        <path class="tw1" d="M96 64 L101 76 L113 81 L101 86 L96 98 L91 86 L79 81 L91 76 Z" fill="#ffb3c6"/>
        <path class="tw2" d="M880 56 L885 68 L897 73 L885 78 L880 90 L875 78 L863 73 L875 68 Z" fill="#ffe184"/>
        <path class="tw3" d="M824 148 L828 156 L836 160 L828 164 L824 172 L820 164 L812 160 L820 156 Z" fill="#9ad0ff"/>
        <path class="tw1" d="M150 152 C143 145, 143 138, 149 138 C153 138, 153 142, 153 142 C153 142, 153 138, 157 138 C163 138, 163 145, 156 152 Z" fill="#ff9bb0"/>
        <circle class="tw2" cx="62" cy="186" r="4.5" fill="#ffe184"/>
        <circle class="tw3" cx="916" cy="204" r="5" fill="#ffb3c6"/>
        <circle class="tw1" cx="932" cy="128" r="3.5" fill="#9ad0ff"/>
        <circle class="tw2" cx="48" cy="118" r="3.5" fill="#b9a8de"/>
      </g>
    """
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{bg}{sparkles}{backs}{arts}{t1}{t2}</svg>'


# Write transparent font specimen
spec_svg = os.path.join(FONT_DIR, "hemo-bubble-specimen.svg")
spec_png = os.path.join(FONT_DIR, "hemo-bubble-specimen.png")
with open(spec_svg, "w", encoding="utf-8") as f:
    f.write(build_font_specimen(with_bg=False))
subprocess.run(["rsvg-convert", "-w", "980", "-h", "350", spec_svg, "-o", spec_png], check=True)

# Write animated typing banner SVG + crisp static PNG banner
anim_svg = os.path.join(BANNER_DIR, "hemo-chan-and-friends-typing.svg")
stat_svg = os.path.join(BANNER_DIR, "hemo-chan-and-friends-static.svg")
stat_png = os.path.join(BANNER_DIR, "hemo-chan-and-friends.png")
with open(anim_svg, "w", encoding="utf-8") as f:
    f.write(build_banner(animated=True, with_bg=True))
with open(stat_svg, "w", encoding="utf-8") as f:
    f.write(build_banner(animated=False, with_bg=True))
subprocess.run(["rsvg-convert", "-w", "980", "-h", "340", stat_svg, "-o", stat_png], check=True)

print("Generated v2 mascot-consistent font & banners!")
