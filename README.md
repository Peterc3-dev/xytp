# XYTP

An original oriented line-art brand glyph, published as SVG/PNG assets and a stdlib-only parametric generator.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="xytp-logo-white.svg">
  <img src="xytp-logo.svg" alt="XYTP" width="120" height="120">
</picture>

The mark is embedded with a `<picture>` element rather than a bare `<img>` because GitHub serves an SVG as a replaced image, where `currentColor` resolves to black and the mark disappears on dark backgrounds. The `<picture>` swaps in the white variant under `prefers-color-scheme: dark`, so the glyph stays visible in both GitHub themes.

## The glyph

XYTP is an **original oriented mark**, not a typographic character. It has **no Unicode codepoint**.

It is built from a teepee / 'A' skeleton: an apex with two legs splaying down to a base. A **high horizontal crossbar** sits across the upper part of the skeleton and extends past both legs on each side. At each of the two points where a leg crosses the crossbar, a **short ray** rises outward; each ray bisects the upper obtuse angle between the outward crossbar direction and the upward leg direction.

The result is five strokes: two legs, one crossbar, and two outward rays.

## Geometry

The glyph is fully parametric. For an apex at `(cx, ay)` and an apex-to-base height `H`:

- **Legs** descend from the apex at a 2:1 vertical-to-horizontal ratio (`tan(half-angle) = 0.5`):
  - Left leg: `(cx, ay) → (cx − 0.5·H, ay + H)`
  - Right leg: `(cx, ay) → (cx + 0.5·H, ay + H)`
- **Crossbar** sits `0.30·H` below the apex with half-width `0.40·H`:
  - `(cx − 0.40·H, ay + 0.30·H) → (cx + 0.40·H, ay + 0.30·H)`
- **Rays** start where the legs cross the crossbar, at `±0.15·H` from center on the crossbar line (`y = ay + 0.30·H`), and run a length of `0.389·H` along the exact angle bisector of two unit vectors: the outward crossbar direction and the upward leg direction.
  - Left ray start `L = (cx − 0.15·H, ay + 0.30·H)`; direction `= normalize( (−1, 0) + normalize(apex − L) )`
  - Right ray start `R = (cx + 0.15·H, ay + 0.30·H)`; direction `= normalize( (+1, 0) + normalize(apex − R) )`

The bisector is computed as `normalize(u + v)` from the two unit vectors; it is not hardcoded.

- **Stroke**: `stroke-width = 0.045·size` (rounded to 2 dp), `stroke-linecap="round"`, `fill="none"`, shared on the stroke group.

### Reference presets

These are reproduced exactly (≤ 0.02 absolute error on every coordinate):

**LOGO** — `size=120`, apex `(60, 17.13)`, `H=88.47`, `color="currentColor"`, stroke-width `5.40`

```
(60,17.13)    → (15.76,105.60)
(60,17.13)    → (104.24,105.60)
(24.61,43.67) → (95.39,43.67)
(46.73,43.67) → (28.64,14.40)
(73.27,43.67) → (91.36,14.40)
```

**WHITE** — identical to LOGO but `color="#ffffff"`.

**AVATAR** — `size=400`, apex `(200, 87.17)`, `H=232.83`, `color="#111111"`, stroke-width `18.00`

```
(200,87.17)    → (83.59,320.00)
(200,87.17)    → (316.41,320.00)
(106.87,157.02)→ (293.13,157.02)
(165.08,157.02)→ (117.47,80.00)
(234.92,157.02)→ (282.53,80.00)
```

## Generator (xytp.py)

`xytp.py` is a single-file, standard-library-only generator that emits each variant from the parametric model.

```
python3 xytp.py logo|white|avatar [--size N] [--color C] [-o out.svg]
```

- `logo` — 120×120, `currentColor` stroke.
- `white` — 120×120, white stroke.
- `avatar` — 400×400, `#111111` stroke on a padded square.
- `--size N` overrides the viewBox size; stroke-width scales as `0.045·size`.
- `--color C` overrides the stroke color.
- `-o out.svg` writes to a file; otherwise the SVG is written to stdout.

## Files

| File | Purpose |
| --- | --- |
| `xytp-logo.svg` | 120×120, `stroke="currentColor"` — follows surrounding text color (theme-adaptive on surfaces that propagate color). |
| `xytp-logo-white.svg` | 120×120, white stroke, for dark backgrounds. |
| `xytp-avatar.svg` | 400×400, dark (`#111111`) stroke, padded square avatar source. |
| `xytp-avatar.png` | 1024×1024 raster of the avatar on a white background — used as the GitHub profile picture (GitHub avatars must be raster). |
| `xytp.py` | Stdlib-only parametric generator that emits the logo / white / avatar variants. |

## Provenance

This repository publishes the XYTP mark and its exact construction. The first public commit of this repository establishes a timestamped, publicly visible record of the mark and its parametric definition, authored by Peter C (GitHub [@Peterc3-dev](https://github.com/Peterc3-dev)).
