---
name: hemo-sticker-style
description: Mathematical vector art-style specification and visual QA workflow for "Hemo-chan & Friends" die-cut kawaii SVG stickers (uniform outlines, closed limb geometry, opaque 2-tone cel shading, strict face ratios, and mandatory rsvg-convert pixel inspection).
---

# Hemo-chan & Friends — Sticker Art Style Specification

## 1. Canvas & Grid Tokens
- **Single Sticker ViewBox**: `0 0 240 240` (center `cx = 120`, body visual center `cy = 128`).
- **Safe Margin**: Minimum `24px` inside every edge so the white die-cut border never clips.
- **Feet Baseline**: Every mascot's feet bottom sits strictly at `y = 196` (foot ellipses `rx = 12, ry = 8.5`, centered at `cy = 188`, horizontal offset `±22` from `cx`).
- **Body Bounding Target**: Width `~116–128px`, height `~116–134px` (except `thrombo`, intentionally compact `~0.85×`).

## 2. Exact Outline & Border System (NO Exceptions)
- **Ink Color**: `#4a1f1c` (warm dark espresso brown — never pure `#000000`).
- **Primary Outline Stroke**: `6px` (`stroke-linecap="round" stroke-linejoin="round"`) on **every** body, arm, foot, ear, halo, bow, cape, and band-aid.
- **Face Detail Stroke**: `4px` (`stroke-linecap="round" stroke-linejoin="round"`) for mouths only.
- **Blush Hatch Stroke**: `2.2px` (`#fff8f8`) for exactly **3** diagonal hatch lines per cheek.
- **White Die-Cut Sticker Border**: Pure vector geometry behind the character (`fill="#ffffff" stroke="#ffffff" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"`). **Never** use SVG `<filter>` `feMorphology` or `feGaussianBlur` for sticker borders — they smear anti-aliased edges.
- **Layer Order (strictly bottom → top)**:
  1. Pure-vector white die-cut backing of *all* shapes
  2. Back props (e.g., cape tail, ears behind head)
  3. Stubby feet (`fill` + `#4a1f1c` `6px` stroke)
  4. Arms — **closed rounded pill shapes** (`<path>` or `<ellipse>` rotated cleanly behind/merged at shoulder, never open stroked arcs with weird blunt ends)
  5. **Body 3-pass renderer**:
     - Pass A: Solid 100% opaque base fill (`stroke="none"`)
     - Pass B: Clipped (`<clipPath>`) 100% opaque shadow crescent + inner markings (like RBC dimple) + opaque rounded shine pill (`stroke-width="7"`)
     - Pass C: Body `#4a1f1c` `6px` outline (`fill="none"`) drawn **last, strictly on top**
  6. Front props (bow, band-aid, cape collar clasp, halo)
  7. Unified Hemo-chan face (blush ovals → 3 hatch lines each → pure `#4a1f1c` dot eyes `r="5.6"` → mouth)

## 3. Opaque 2-Tone Cel Palette (Zero `opacity` Blending!)
Never use `opacity` on shadows, highlights, or blush. Always use exact solid hex colors:

| Mascot | Role | Base Fill | Shadow Fill | Shine Pill | Feet Fill | Blush Fill | Single Prop |
|---|---|---|---|---|---|---|---|
| `hemo` | Hemoglobin | `#e8565a` | `#cc3e49` | `#ff9da4` | `#cc3e49` | `#ff929c` | Wave lines |
| `ery` | Red Blood Cell | `#ef5b63` | `#d1434f` | `#ffa3aa` | `#d1434f` | `#ff96a0` | Cream hair bow (`#fff4d6` / `#ff9bb0`) |
| `leuko` | White Blood Cell | `#fff8f3` | `#e0d8ec` | `#ffffff` | `#e0d8ec` | `#ffb6c1` | Flowing sky-blue hero cape (`#8ec8ff` / `#6eb0f0`) + gold clasp (`#ffe184`) |
| `thrombo` | Platelet | `#ffd97d` | `#f0b854` | `#fff2c2` | `#f0b854` | `#ff9f85` | Pastel-pink band-aid (`#ffb3c6` / `#fff4eb`) |
| `plasmie` | Blood Plasma | `#ffeaab` | `#f2cd6b` | `#fff9e3` | `#f2cd6b` | `#ffb599` | Tilted golden halo (`#ffe175` / `#fff4c4`) |
| `makro` | Macrophage | `#b9a8de` | `#9a87c7` | `#e0d8f5` | `#9a87c7` | `#ffadbc` | Simple cream neck bow (`#fff4d6` / `#ffb3c6`) |

## 4. Mandatory Visual QA Checklist
Before showing any SVG change to the user, ALWAYS:
1. Render every SVG to PNG with `rsvg-convert -w 480 -h 480 <in.svg> -o <out.png>`.
2. Open the rendered PNGs with `read_file` and inspect closely for:
   - Washed-out or clipped outlines / sticker borders
   - Awkward prop placement (no floating detached halos, no chopped "T-rex" capes)
   - Consistent eye size, cheek hatch count (`3`), and feet baseline across all characters
   - Zero open-path arm seams or stray stroke width mismatches
3. Fix any visual flaw, re-render, and re-inspect before delivering.
