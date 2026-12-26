#!/usr/bin/env python3
"""
Generates the custom "Hemo Bubble" cute vector display font (A-Z, &, !)
and the animated + static "Hemo Chan and Friends" banner matching the
Hemo-chan & Friends sticker art style.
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
PALETTE = [
    ("#ff8f99", "#ffd6db"),  # strawberry pink
    ("#fff4d6", "#ffffff"),  # mochi cream
    ("#ffd97d", "#fff5cc"),  # butter yellow
    ("#9ad0ff", "#e0f2ff"),  # sky blue
    ("#b9a8de", "#eae3f8"),  # cozy lavender
    ("#ef5b63", "#ffb3b8"),  # coral crimson
]

# Hand-tuned chunky single-stroke skeleton glyphs in a 0..44 x 0..56 box.
# Rendered with thick round-capped/round-joined stacked strokes for smooth
# bubble-sticker Sanrio lettering!
GLYPHS = {
    "A": (44, "M8 50 L22 10 L36 50 M13 36 L31 36"),
    "B": (42, "M10 10 L10 50 M10 10 C32 8, 34 28, 10 29 C36 29, 36 52, 10 50"),
    "C": (40, "M34 17 C24 4, 8 10, 8 30 C8 50, 24 56, 34 43"),
    "D": (42, "M10 10 L10 50 M10 10 C36 8, 36 52, 10 50"),
    "E": (38, "M32 10 L10 10 L10 50 L32 50 M10 30 L28 30"),
    "F": (36, "M31 10 L10 10 L10 50 M10 30 L27 30"),
    "G": (44, "M35 17 C25 4, 8 10, 8 30 C8 50, 26 56, 36 42 L36 30 L24 30"),
    "H": (44, "M10 10 L10 50 M34 10 L34 50 M10 30 L34 30"),
    "I": (24, "M12 10 L12 50"),
    "J": (36, "M28 10 L28 39 C28 53, 8 54, 8 42"),
    "K": (42, "M10 10 L10 50 M33 11 L12 31 L34 50"),
    "L": (36, "M10 10 L10 50 L31 50"),
    "M": (50, "M9 50 L9 10 L25 32 L41 10 L41 50"),
    "N": (44, "M10 50 L10 10 L34 50 L34 10"),
    "O": (44, "M22 9 C8 9, 6 20, 6 30 C6 40, 8 51, 22 51 C36 51, 38 40, 38 30 C38 20, 36 9, 22 9 Z"),
    "P": (40, "M10 50 L10 10 C34 8, 34 32, 10 31"),
    "Q": (46, "M22 9 C8 9, 6 20, 6 30 C6 40, 8 51, 22 51 C36 51, 38 40, 38 30 C38 20, 36 9, 22 9 Z M28 40 L39 51"),
    "R": (42, "M10 50 L10 10 C34 8, 34 30, 10 30 M20 30 L34 50"),
    "S": (40, "M32 16 C28 7, 10 8, 10 19 C10 31, 32 28, 32 41 C32 52, 12 53, 8 43"),
    "T": (40, "M6 10 L34 10 M20 10 L20 50"),
    "U": (44, "M10 10 L10 36 C10 54, 34 54, 34 36 L34 10"),
    "V": (44, "M8 10 L22 50 L36 10"),
    "W": (54, "M7 10 L16 50 L27 24 L38 50 L47 10"),
    "X": (42, "M9 10 L33 50 M33 10 L9 50"),
    "Y": (42, "M8 10 L21 29 L34 10 M21 29 L21 50"),
    "Z": (40, "M9 10 L31 10 L9 50 L31 50"),
    "&": (44, "M34 49 L14 23 C8 14, 17 6, 25 10 C31 13, 28 22, 18 27 C6 33, 6 50, 20 50 C28 50, 34 42, 36 33"),
    "!": (24, "M12 10 L12 34 M12 49 L12 50"),
    " ": (22, ""),
}

# Subtle playful vertical bounce / rotation per character index
BOUNCES = [(-2, -3), (1, 2), (-1, -2), (2, 3), (-2, -1), (1, -3), (-1, 2)]


def render_glyph(ch: str, fill: str, shine: str, delay_s: float | None = None,
                 scale: float = 1.0, rot: float = 0.0, tx: float = 0.0, ty: float = 0.0) -> str:
    w, d = GLYPHS.get(ch.upper(), GLYPHS[" "])
    if not d:
        return ""
    # 4-pass stacked round-stroke bubble letter (white sticker -> dark espresso -> pastel fill -> tiny top shine)
    if delay_s is not None:
        cx_g, cy_g = w / 2, 30
        anim_block = (
            f'<animate attributeName="opacity" from="0" to="1" begin="{delay_s:.2f}s" dur="0.06s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="{cx_g:.1f} {cy_g:.1f};{cx_g:.1f} {cy_g - 6:.1f};{cx_g:.1f} {cy_g:.1f}" '
            f'begin="{delay_s:.2f}s" dur="0.24s" fill="freeze"/>'
        )
        inner_open = f'<g opacity="0">{anim_block}<g transform="translate({-cx_g:.1f} {-cy_g:.1f})">'
        inner_close = '</g></g>'
    else:
        inner_open = '<g>'
        inner_close = '</g>'

    return (
        f'<g transform="translate({tx:.1f} {ty:.1f}) rotate({rot:.1f} {w/2:.1f} 30) scale({scale:.2f})">'
        f'{inner_open}'
        f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="11.5" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{d}" fill="none" stroke="{shine}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" '
        f'transform="translate(-1.6 -2.2)" stroke-dasharray="10 18"/>'
        f'{inner_close}'
        f'</g>'
    )


def render_word(text: str, y: float, canvas_w: float, scale: float = 1.0,
                tracking: float = 6.0, animate_start: float | None = None,
                step_s: float = 0.11, color_offset: int = 0) -> tuple[str, float]:
    total_w = sum((GLYPHS.get(ch.upper(), GLYPHS[" "])[0] + tracking) * scale for ch in text) - tracking * scale
    x = (canvas_w - total_w) / 2
    out = []
    t = animate_start if animate_start is not None else 0.0
    c_idx = color_offset
    for i, ch in enumerate(text):
        gw = GLYPHS.get(ch.upper(), GLYPHS[" "])[0]
        if ch != " ":
            fill, shine = PALETTE[c_idx % len(PALETTE)]
            dy, rot = BOUNCES[i % len(BOUNCES)]
            delay = t if animate_start is not None else None
            out.append(render_glyph(ch, fill, shine, delay_s=delay, scale=scale, rot=rot, tx=x, ty=y + dy))
            t += step_s
            c_idx += 1
        x += (gw + tracking) * scale
    return "".join(out), t


def build_font_specimen(with_bg: bool = True) -> str:
    w, h = 980, 390
    bg = (
        '<defs><radialGradient id="sky" cx="50%" cy="40%" r="75%">'
        '<stop offset="0%" stop-color="#271f47"/><stop offset="100%" stop-color="#171329"/>'
        '</radialGradient></defs><rect width="980" height="390" fill="url(#sky)"/>'
    ) if with_bg else ""
    r1, _ = render_word("ABCDEFGHI", 48, w, scale=1.08, tracking=14, color_offset=0)
    r2, _ = render_word("JKLMNOPQR", 150, w, scale=1.08, tracking=14, color_offset=2)
    r3, _ = render_word("STUVWXYZ&!", 252, w, scale=1.08, tracking=12, color_offset=4)
    sparkles = """
      <g>
        <path d="M58 64 L62 74 L72 78 L62 82 L58 92 L54 82 L44 78 L54 74 Z" fill="#ffb3c6"/>
        <path d="M922 290 L926 298 L934 302 L926 306 L922 314 L918 306 L910 302 L918 298 Z" fill="#ffe184"/>
        <circle cx="912" cy="70" r="5" fill="#9ad0ff"/>
        <circle cx="66" cy="312" r="5" fill="#ffe184"/>
      </g>
    """
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{bg}{r1}{r2}{r3}{sparkles}</svg>'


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

    t1, next_t = render_word("HEMO CHAN", 36, w, scale=1.22, tracking=14,
                             animate_start=(0.15 if animated else None), step_s=0.10, color_offset=0)
    t2, _ = render_word("AND FRIENDS", 118, w, scale=0.86, tracking=12,
                        animate_start=(next_t + 0.12 if animated else None), step_s=0.08, color_offset=2)

    # Mascot parade neatly tucked along the bottom of the banner
    placements = [
        ("plasmie", 88, 198, 0.54),
        ("ery", 216, 200, 0.55),
        ("thrombo", 342, 212, 0.48),
        ("hemo", 434, 186, 0.61),
        ("leuko", 584, 198, 0.55),
        ("makro", 726, 200, 0.55),
    ]
    built = [(p, bm.build_char(p[0], "bn")) for p in placements]
    backs = "".join(f'<g transform="translate({p[1]}, {p[2]}) scale({p[3]})">{d[0]}</g>' for p, d in built)
    arts = "".join(f'<g transform="translate({p[1]}, {p[2]}) scale({p[3]})">{d[1]}</g>' for p, d in built)

    sparkles = """
      <g>
        <path d="M96 64 L101 76 L113 81 L101 86 L96 98 L91 86 L79 81 L91 76 Z" fill="#ffb3c6"/>
        <path d="M880 56 L885 68 L897 73 L885 78 L880 90 L875 78 L863 73 L875 68 Z" fill="#ffe184"/>
        <path d="M824 148 L828 156 L836 160 L828 164 L824 172 L820 164 L812 160 L820 156 Z" fill="#9ad0ff"/>
        <path d="M150 152 C143 145, 143 138, 149 138 C153 138, 153 142, 153 142 C153 142, 153 138, 157 138 C163 138, 163 145, 156 152 Z" fill="#ff9bb0"/>
        <circle cx="62" cy="186" r="4.5" fill="#ffe184"/>
        <circle cx="916" cy="204" r="5" fill="#ffb3c6"/>
        <circle cx="932" cy="128" r="3.5" fill="#9ad0ff"/>
        <circle cx="48" cy="118" r="3.5" fill="#b9a8de"/>
      </g>
    """
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{bg}{sparkles}{backs}{arts}{t1}{t2}</svg>'


# Write transparent font specimen (adapts to light & dark themes)
spec_svg = os.path.join(FONT_DIR, "hemo-bubble-specimen.svg")
spec_png = os.path.join(FONT_DIR, "hemo-bubble-specimen.png")
with open(spec_svg, "w", encoding="utf-8") as f:
    f.write(build_font_specimen(with_bg=False))
subprocess.run(["rsvg-convert", "-w", "980", "-h", "390", spec_svg, "-o", spec_png], check=True)

# Write animated typing banner SVG + crisp static PNG banner
anim_svg = os.path.join(BANNER_DIR, "hemo-chan-and-friends-typing.svg")
stat_svg = os.path.join(BANNER_DIR, "hemo-chan-and-friends-static.svg")
stat_png = os.path.join(BANNER_DIR, "hemo-chan-and-friends.png")
with open(anim_svg, "w", encoding="utf-8") as f:
    f.write(build_banner(animated=True, with_bg=True))
with open(stat_svg, "w", encoding="utf-8") as f:
    f.write(build_banner(animated=False, with_bg=True))
subprocess.run(["rsvg-convert", "-w", "980", "-h", "340", stat_svg, "-o", stat_png], check=True)

print("Generated font specimen and banners successfully!")
