# Hemo-chan & Friends

![Hemo-chan & Friends Animated Banner](banners/hemo-chan-and-friends-typing.svg)

A free-to-use collection of cute, crisp **blood-cell mascot vector stickers** and a custom **Hemo Bubble** display font inspired by Sanrio-style character crews and the Blood aesthetic.

> **Free for everyone!** Every SVG, PNG preview, banner, font glyph, generator script, and the art-style skill in this repository is dedicated to the **public domain (CC0 1.0)**. You are free to use, remix, modify, redistribute, and customize them for any project — personal or commercial — no permission or attribution needed.

---

## Hemo Bubble Font

A custom rounded pastel bubble-sticker vector font (`A–Z`, `&`, `!`) designed to match the mascots' thick `#4a1f1c` espresso outlines, white die-cut borders, and glossy shine pills.

![Hemo Bubble Font Specimen](font/hemo-bubble-specimen.png)

- **Font specimen (transparent):** [`font/hemo-bubble-specimen.svg`](font/hemo-bubble-specimen.svg) · [`font/hemo-bubble-specimen.png`](font/hemo-bubble-specimen.png)
- **Animated typing banner:** [`banners/hemo-chan-and-friends-typing.svg`](banners/hemo-chan-and-friends-typing.svg)
- **Static banner:** [`banners/hemo-chan-and-friends.png`](banners/hemo-chan-and-friends.png) · [`banners/hemo-chan-and-friends-static.svg`](banners/hemo-chan-and-friends-static.svg)
- **Generator:** [`scripts/build_banner_and_font.py`](scripts/build_banner_and_font.py) — type any text you want!

---

## Meet the Crew

![Hemo-chan & Friends Group Portrait](previews/group.png)

All mascot SVGs and PNGs have **true transparent RGBA backgrounds** with crisp white die-cut sticker borders, so they look great on both light and dark themes.

| Preview | Name | Role | Color Palette | Description | Files |
| :---: | :--- | :--- | :--- | :--- | :--- |
| <img src="previews/hemo.png" width="96" alt="Hemo-chan" /> | **Hemo-chan** | Hemoglobin | `#e8565a` / `#cc3e49` | Cheerful curved-tip teardrop leader with a happy wave. | [SVG](svgs/hemo.svg) · [PNG](previews/hemo.png) |
| <img src="previews/ery.png" width="96" alt="Ery-chan" /> | **Ery-chan** | Red Blood Cell | `#ef5b63` / `#d1434f` | Soft dimpled mochi cushion with a single cream bow. | [SVG](svgs/ery.svg) · [PNG](previews/ery.png) |
| <img src="previews/leuko.png" width="96" alt="Leuko-san" /> | **Leuko-san** | White Blood Cell | `#fff8f3` / `#82c2f7` | Fluffy cloud guardian with a billowing sky-blue hero cape & gold clasp. | [SVG](svgs/leuko.svg) · [PNG](previews/leuko.png) |
| <img src="previews/thrombo.png" width="96" alt="Thrombo-pip" /> | **Thrombo-pip** | Platelet | `#ffd97d` / `#ffb3c6` | Tiny butter-yellow star blob wearing a pastel band-aid. | [SVG](svgs/thrombo.svg) · [PNG](previews/thrombo.png) |
| <img src="previews/plasmie.png" width="96" alt="Plasmie" /> | **Plasmie** | Blood Plasma | `#ffeaab` / `#ffe175` | Gentle honey-cream droplet with a delicate tilted golden halo. | [SVG](svgs/plasmie.svg) · [PNG](previews/plasmie.png) |
| <img src="previews/makro.png" width="96" alt="Makro-kun" /> | **Makro-kun** | Macrophage | `#b9a8de` / `#9a87c7` | Cozy lavender bear-cell with a simple cream neck bow. | [SVG](svgs/makro.svg) · [PNG](previews/makro.png) |

The full group portrait is available at [`svgs/group.svg`](svgs/group.svg) (transparent background) and [`previews/group.png`](previews/group.png).

---

## Use & Customize the Art-Style Skill (`SKILL.md`)

Want to create **new mascots** in the exact same style (e.g., B-cell, T-cell, Neuron, Plasma-chan, or your own OC) with an AI coding agent?

We included the complete mathematical art-style specification at:

- [`skills/hemo-sticker-style/SKILL.md`](skills/hemo-sticker-style/SKILL.md)

**Everyone is welcome to use and customize it!** It documents:
- The exact `240×240` grid, safe margins, and shared feet baseline (`y = 188`)
- Strict `6px` espresso-brown outline (`#4a1f1c`) rendered **on top** of clipped shadows
- Pure-vector `22px` white die-cut sticker border (zero blurry `<filter>` smears)
- Closed pill arm geometry (no open-path seam artifacts)
- Opaque 2-tone cel-shading palette rules (no muddy `opacity` blending)
- Mandatory `rsvg-convert` visual QA checklist

---

## Regenerating & Tweaking SVGs

The reproducible Python generator script is in [`scripts/build_mascots.py`](scripts/build_mascots.py). You can edit colors, stroke widths, or props and re-render all PNG previews using `rsvg-convert`:

```bash
python3 scripts/build_mascots.py
python3 scripts/build_banner_and_font.py
python3 scripts/audit_svgs.py
```

---

## License

[CC0 1.0 Universal (Public Domain Dedication)](LICENSE) — free to use, modify, and share for everyone!
