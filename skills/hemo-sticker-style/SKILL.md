---
name: hemo-sticker-style
description: Strict mathematical vector art-style specification, automated SVG consistency linter, and visual QA workflow for "Hemo-chan & Friends" die-cut kawaii SVG stickers (uniform 6px outlines across all bodies and props, uniform 8px white sticker margin formula, edge-to-edge prop wrapping, uniform group scale, opaque 2-tone cel shading, and mandatory rsvg-convert pixel inspection).
---

# Hemo-chan & Friends — Strict Mathematical Sticker Style Guide (v2)

Every single rule below is **non-negotiable**. Violating even one creates subtle visual inconsistencies (thin halos, mismatched prop outlines, floating collars, uneven sticker rims) that immediately break the Sanrio-grade polish.

---

## 1. Canvas, Baseline & Native Proportions
- **Single Sticker ViewBox**: `0 0 240 240` (horizontal center `cx = 120`, feet baseline `cy = 188`, feet bottom `y = 196.5`).
- **Safe Margin**: Keep all painted geometry + white die-cut border strictly inside `12..228` on both axes so nothing ever clips.
- **Native Sizing Rule (CRITICAL for Group Shots)**:
  - Never resize a smaller character by applying a different `scale()` in a group composition — SVG scales `stroke-width` proportionally, which makes smaller characters have thinner outlines than their neighbors!
  - Instead, draw inherently smaller characters (like `thrombo`) **natively smaller inside the `240×240` viewBox** while keeping the **exact same `SW = 6.0` outline** and feet baseline `y = 188`.
  - In any group portrait or banner, render **all 6 mascots with the EXACT SAME `scale` factor**.

---

## 2. The Mathematical Outline & White-Border Laws

### Law A — Universal `6.0px` Structural Outline (`SW = 6.0`)
- **Ink Color**: `#4a1f1c` (warm dark espresso brown — never `#000000`).
- **Filled Shapes** (bodies, arms, feet, ears, capes, collars, clasps, bows, band-aids):
  - MUST use `stroke="#4a1f1c" stroke-width="6.0" stroke-linecap="round" stroke-linejoin="round"`.
  - **No exceptions**: bows, knots, clasps, and band-aids may NEVER silently drop to `4.5px` or `5.0px`! If a prop feels crowded at `6.0px`, scale the prop geometry slightly larger instead of thinning its outline.
- **Hollow Ring / Double-Stroked Shapes** (like Plasmie's halo):
  - When simulating an outlined ring via two concentric strokes (`W_out` in `#4a1f1c`, `W_in` in fill color), the visible dark border thickness on each side is `(W_out - W_in) / 2`.
  - To match the solid `6.0px` outline visually, you MUST satisfy:
    $$W_{\text{out}} = W_{\text{in}} + 2 \times \text{SW}_{\text{ring}}$$
    with $\text{SW}_{\text{ring}} \in [5.5, 6.0]$. Implemented values for Plasmie's halo: `W_in = 5.4`, `W_out = 16.6` (`5.6px` visible border on each edge — visually indistinguishable from `6.0px`).
- **Face Detail Strokes ONLY**:
  - Eyes: solid `#4a1f1c` circles `r = 5.6` (no white specular dots).
  - Mouth: `stroke="#4a1f1c" stroke-width="4.2" stroke-linecap="round"`.
  - Motion accents (wave lines): `stroke="#4a1f1c" stroke-width="4.5" stroke-linecap="round"`.
  - Blush hatch marks: exactly **3** diagonal `#fff8f8` lines per cheek (`stroke-width="2.2"`).

### Law B — Constant `8.0px` White Die-Cut Sticker Margin (`MARGIN = 8.0`)
- Never use SVG `<filter>` (`feMorphology` / `feGaussianBlur`) — they rasterize and smear edges.
- Always render a **pure-vector white backing layer** behind the character using exact radius math:
  - Let $R_{\text{ink}}$ be how far the dark `#4a1f1c` ink extends outward from a shape's path centerline.
  - The backing stroke width for that shape MUST be:
    $$W_{\text{white}} = 2 \times (R_{\text{ink}} + 8.0)$$
  - For filled `6.0px`-stroked shapes ($R_{\text{ink}} = 3.0$): **`stroke-width="22.0"`** (`fill="#ffffff"`).
  - For hollow double-stroked shapes like the halo ($W_{\text{out}} = 16.6 \Rightarrow R_{\text{ink}} = 8.3$): **`stroke-width="32.6"`** (`fill="none"`).
  - For open motion strokes ($W = 4.5 \Rightarrow R_{\text{ink}} = 2.25$): **`stroke-width="20.5"`** (`fill="none"`).

---

## 3. Strict Layer Order & Anatomical Prop Rules

1. **White Die-Cut Backing** (pure vector, exact Law B widths per element)
2. **Back Props** (cape body behind shoulders, bear ears behind head)
3. **Feet** (default `cy = 188`, `rx = 12`, `ry = 8.5`, `SW = 6.0`; compact exception: `thrombo` uses `rx = 11`, `ry = 8`)
4. **Arms** — **closed rounded pill ellipses** tucked cleanly behind the body outline, default lowered (`cy = 152..156`) and angled downward (`±42°..46°`) so they read as cute stubby arms (exceptions: `hemo` right waving arm `cy = 128`, `leuko` cape clearance `cy = 146, ±34°`, `thrombo` compact `cy = 160`)
5. **Body 3-Pass Renderer (`crisp_shape`)**:
   - **Pass A**: 100% opaque base fill (`stroke="none"`)
   - **Pass B** *(inside `<clipPath>`)*: 100% opaque cel-shadow crescent + internal body features (RBC dimple, **edge-to-edge wrapping cape collar**) + 100% opaque top-left shine pill (`stroke-width="7"`)
   - **Pass C**: `#4a1f1c` `6.0px` body outline (`fill="none"`) drawn **strictly LAST on top** so shadows and wrapped collars never bleed over or wash out the outline!
6. **Front Props** (clasp, hair bow, neck bow, band-aid, halo) — all at `SW = 6.0`
7. **Unified Face** (blush ovals → 3 hatch lines each → dot eyes → mouth)

### Anatomical Wrapping Rule (Capes, Scarves, Collars)
- Any prop that wraps *around* the character (like **Leuko-san's cape collar**) MUST extend completely past the left and right body edges **inside the body `<clipPath>`** (drawn in Pass B, *before* Pass C's body outline!).
- Where the collar meets the left and right body boundary, the cape silhouette behind the body MUST visually originate from those exact contact points — never floating as a disconnected strap in the middle of the belly!

---

## 4. Opaque 2-Tone Cel Palette (Zero `opacity` Blending!)
Never use `opacity` on shadows, highlights, or blush. Always use exact solid hex values:

| Mascot | Role | Base Fill | Shadow Fill | Shine Pill | Feet Fill | Blush Fill | Single Prop |
|---|---|---|---|---|---|---|---|
| `hemo` | Hemoglobin | `#e8565a` | `#cc3e49` | `#ff9da4` | `#cc3e49` | `#ff929c` | Curved wave motion lines |
| `ery` | Red Blood Cell | `#ef5b63` | `#d1434f` | `#ffa3aa` | `#d1434f` | `#ff96a0` | Cream hair bow (`#fff4d6` / `#ff9bb0`) |
| `leuko` | White Blood Cell | `#fff8f3` | `#e0d8ec` | `#ffffff` | `#e0d8ec` | `#ffb6c1` | Edge-to-edge sky-blue hero cape (`#82c2f7` / `#5da6e8`) + wrapped collar + gold clasp (`#ffe184`) |
| `thrombo` | Platelet | `#ffd97d` | `#f0b854` | `#fff2c2` | `#f0b854` | `#ff9f85` | Pastel-pink band-aid (`#ffb3c6` / `#fff4eb`) |
| `plasmie` | Blood Plasma | `#ffeaab` | `#f2cd6b` | `#fff9e3` | `#f2cd6b` | `#ffb599` | Tilted golden halo (`#ffe175` / `#fff9d6`, Law A ring width) |
| `makro` | Macrophage | `#b9a8de` | `#9a87c7` | `#e0d8f5` | `#9a87c7` | `#ffadbc` | Cream neck bow (`#fff4d6` / `#ffb3c6`) |

---

## 5. Typography Consistency ("Hemo Bubble")
- Every glyph shares the `#4a1f1c` espresso outline, pure-vector white die-cut backing, opaque 2-tone bottom cel-shadow, and single top-left gloss dot (`visual_outline_px = 3.8`, `visual_white_margin_px = 5.0` by default).
- Counter rule: Closed counters (`A`, `B`, `D`, `O`, `P`, `Q`, `R`, `&`) must leave clear negative space inside the outline stroke — never pinch shut.
- Multi-line banner rule: Compensate stroke widths by line scale (`fill_sw + 2 * (visual / scale)`) so a larger headline line and a smaller subtitle line exhibit the **exact same visual outline thickness in pixels**.

---

## 6. Mandatory Automated Lint + Visual QA Workflow
Before shipping ANY edit:
1. Run `python3 scripts/audit_svgs.py` — must exit `0` with **zero warnings** (checks stroke consistency, zero shadow opacity, uniform group scales, white margin math, and valid XML).
2. Render every SVG to high-res PNG (`rsvg-convert -w 480 -h 480`).
3. Visually inspect **every single mascot + zoomed close-ups of tricky details** (Plasmie's halo, Leuko-san's cape & collar seam, bows, band-aid, `A` counter, group shot, and banner) via `read_file`.
4. Fix any flaw found, re-run the auditor, re-render, and re-inspect before committing.
