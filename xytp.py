#!/usr/bin/env python3
"""Generate the XYTP glyph as SVG line-art.

The XYTP glyph is an ORIGINAL oriented line-art mark -- it is not an existing
character and has no Unicode codepoint. It is built from five straight strokes:

  * A teepee / 'A' skeleton: an apex point with two legs splaying down and
    outward to a base line (the two legs).
  * A HIGH HORIZONTAL CROSSBAR that crosses both legs and extends a little
    beyond each leg on its outer side.
  * TWO SHORT RAYS rising outward from the two points where the legs meet the
    crossbar. Each ray bisects the upper OBTUSE angle between the outward
    crossbar direction and the upward leg direction, giving the mark its
    distinctive flared "antlers".

Exact parametric model
----------------------
For a glyph whose apex sits at (cx, ay) with an apex->base height H, the five
strokes are:

  1. Left  leg:  (cx, ay)              -> (cx - 0.5*H,  ay + H)
  2. Right leg:  (cx, ay)              -> (cx + 0.5*H,  ay + H)
  3. Crossbar:   (cx - 0.40*H, ay + 0.30*H) -> (cx + 0.40*H, ay + 0.30*H)
  4. Left  ray:  start L = (cx - 0.15*H, ay + 0.30*H), end = L + 0.389*H * Bleft
  5. Right ray:  start R = (cx + 0.15*H, ay + 0.30*H), end = R + 0.389*H * Bright

where Bleft is the UNIT angle-bisector of the outward crossbar unit vector
(-1, 0) and the upward-leg unit vector normalize(apex - L). Bright is the
mirror image: crossbar unit vector (+1, 0) and upward-leg unit vector
normalize(apex - R). Each bisector is computed exactly as

    B = normalize(u + v)

from those two unit vectors -- never hardcoded.

Stroke width defaults to 0.045 * size (rounded to 2 dp). Strokes share their
attributes via a parent <g>, use stroke-linecap="round" and fill="none".
"""

from __future__ import annotations

import argparse
import math
import sys


# Ray length as a fraction of H. The nominal model value is 0.389 (3 s.f.);
# the reference SVGs were generated with ~0.38890, which both presets agree on
# to 4 decimals. Using exactly 0.389 overshoots the avatar ray tips by ~0.025
# user units, just past the 0.02 reproduction tolerance, so we keep the more
# precise 0.3889 here. (Only this scalar is a tuned constant -- the ray
# DIRECTION is always computed from the exact angle-bisector math below.)
RAY_FACTOR = 0.3889


def _normalize(x: float, y: float) -> tuple[float, float]:
    """Return the unit vector pointing along (x, y)."""
    mag = math.hypot(x, y)
    if mag == 0.0:
        return (0.0, 0.0)
    return (x / mag, y / mag)


def compute_strokes(apex_x: float, apex_y: float, H: float):
    """Return the five strokes as ((x1, y1), (x2, y2)) tuples.

    Order: left leg, right leg, crossbar, left ray, right ray.
    The ray endpoints are derived from the exact angle-bisector construction
    described in the module docstring (not hardcoded).
    """
    cx, ay = apex_x, apex_y

    # 1 & 2: the two legs of the teepee / 'A' skeleton.
    left_leg = ((cx, ay), (cx - 0.5 * H, ay + H))
    right_leg = ((cx, ay), (cx + 0.5 * H, ay + H))

    # 3: the high horizontal crossbar, extending beyond both legs.
    bar_y = ay + 0.30 * H
    crossbar = ((cx - 0.40 * H, bar_y), (cx + 0.40 * H, bar_y))

    # 4 & 5: short rays rising from where each leg crosses the crossbar.
    # Left ray start point L and right ray start point R.
    L = (cx - 0.15 * H, bar_y)
    R = (cx + 0.15 * H, bar_y)

    ray_len = RAY_FACTOR * H

    # Left ray: bisect the obtuse angle between the OUTWARD crossbar direction
    # (-1, 0) and the UPWARD leg direction normalize(apex - L).
    u_left = (-1.0, 0.0)
    v_left = _normalize(cx - L[0], ay - L[1])
    b_left = _normalize(u_left[0] + v_left[0], u_left[1] + v_left[1])
    left_ray = (L, (L[0] + ray_len * b_left[0], L[1] + ray_len * b_left[1]))

    # Right ray: mirror image -- outward crossbar direction (+1, 0).
    u_right = (1.0, 0.0)
    v_right = _normalize(cx - R[0], ay - R[1])
    b_right = _normalize(u_right[0] + v_right[0], u_right[1] + v_right[1])
    right_ray = (R, (R[0] + ray_len * b_right[0], R[1] + ray_len * b_right[1]))

    return [left_leg, right_leg, crossbar, left_ray, right_ray]


def make_svg(size: float, apex_x: float, apex_y: float, H: float,
             color: str, stroke_width: float | None = None) -> str:
    """Build the XYTP glyph SVG string.

    Parameters
    ----------
    size : overall square viewBox/width/height in user units.
    apex_x, apex_y : the apex point of the teepee.
    H : apex->base height; all other features scale off this.
    color : stroke color (e.g. "currentColor", "#ffffff", "#111111").
    stroke_width : explicit stroke width; if None, uses 0.045 * size.
    """
    if stroke_width is None:
        stroke_width = 0.045 * size

    strokes = compute_strokes(apex_x, apex_y, H)

    lines = []
    for (x1, y1), (x2, y2) in strokes:
        lines.append(
            '<line x1="{:.2f}" y1="{:.2f}" x2="{:.2f}" y2="{:.2f}"/>'.format(
                x1, y1, x2, y2
            )
        )

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="{size:g}" height="{size:g}" '
        'viewBox="0 0 {size:g} {size:g}">\n'
        '<g fill="none" stroke="{color}" stroke-width="{sw:.2f}" '
        'stroke-linecap="round">\n'
        '{lines}\n'
        '</g></svg>'
    ).format(
        size=size,
        color=color,
        sw=stroke_width,
        lines="\n".join(lines),
    )


# --- Built-in presets ------------------------------------------------------
#
# apex_y and H differ between the 120 logo and the 400 avatar because the
# avatar is padded more for a square profile picture; the avatar is NOT a pure
# scale of the logo.
PRESETS = {
    "logo": dict(size=120, apex_x=60.0, apex_y=17.13, H=88.47,
                 color="currentColor"),
    "white": dict(size=120, apex_x=60.0, apex_y=17.13, H=88.47,
                  color="#ffffff"),
    "avatar": dict(size=400, apex_x=200.0, apex_y=87.17, H=232.83,
                   color="#111111"),
}


def preset_svg(name: str, size: float | None = None,
               color: str | None = None) -> str:
    """Render a built-in preset by name, optionally overriding size/color.

    When `size` is overridden the apex, height and stroke width are scaled
    proportionally from the preset so the glyph keeps its shape.
    """
    cfg = dict(PRESETS[name])
    base_size = cfg["size"]
    if color is not None:
        cfg["color"] = color
    if size is not None and size != base_size:
        scale = size / base_size
        cfg["apex_x"] *= scale
        cfg["apex_y"] *= scale
        cfg["H"] *= scale
        cfg["size"] = size
    return make_svg(
        size=cfg["size"],
        apex_x=cfg["apex_x"],
        apex_y=cfg["apex_y"],
        H=cfg["H"],
        color=cfg["color"],
    )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="xytp.py",
        description=(
            "Generate the XYTP glyph as SVG. The XYTP glyph is an original "
            "oriented line-art mark (a teepee/'A' skeleton with a high "
            "crossbar and two outward-flaring rays); it is not a Unicode "
            "character."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "examples:\n"
            "  python3 xytp.py logo\n"
            "  python3 xytp.py avatar -o avatar.svg\n"
            "  python3 xytp.py white --size 256 --color '#00ff88'\n"
        ),
    )
    parser.add_argument(
        "preset",
        choices=sorted(PRESETS.keys()),
        help="which built-in preset to render (logo, white, avatar)",
    )
    parser.add_argument(
        "--size", type=float, default=None,
        help="override the square canvas size (glyph scales to match)",
    )
    parser.add_argument(
        "--color", type=str, default=None,
        help="override the stroke color (e.g. '#ff0000' or 'currentColor')",
    )
    parser.add_argument(
        "-o", "--output", metavar="FILE", default=None,
        help="write SVG to FILE instead of stdout",
    )
    args = parser.parse_args(argv)

    svg = preset_svg(args.preset, size=args.size, color=args.color)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(svg + "\n")
    else:
        sys.stdout.write(svg + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
