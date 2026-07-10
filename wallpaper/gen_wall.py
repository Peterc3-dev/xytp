#!/usr/bin/env python3
"""Generate prismatic + anti-prismatic phone wallpapers from the xytp 'A' glyph."""

import os
W = int(os.environ.get("WP_W", 1440))   # default = Galaxy S24 aspect (2.167)
H = int(os.environ.get("WP_H", 3120))
S = float(os.environ.get("WP_S", 8.2))  # glyph scale
# glyph native center ~ (60, 60) in 120x120 viewBox
CX = 60 * S
CY = 60 * S
TX = W/2 - CX
TY = H*0.40 - CY            # sit slightly above vertical center

# original glyph lines (x1,y1,x2,y2)
LINES = [
    (60.00, 17.13, 15.76, 105.60),   # left leg
    (60.00, 17.13, 104.24, 105.60),  # right leg
    (24.61, 43.67, 95.39, 43.67),    # crossbar
    (46.73, 43.67, 28.64, 14.40),    # left small peak
    (73.27, 43.67, 91.36, 14.40),    # right small peak
]

def paths(stroke, width, extra=""):
    out = []
    for x1,y1,x2,y2 in LINES:
        out.append(
          f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
          f'stroke="{stroke}" stroke-width="{width}" '
          f'stroke-linecap="round" {extra}/>')
    return "\n".join(out)

# ---------------- PRISMATIC ----------------
prismatic = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <radialGradient id="halo" cx="50%" cy="40%" r="55%">
    <stop offset="0%"  stop-color="#1a1030" stop-opacity="0.9"/>
    <stop offset="45%" stop-color="#0a0616" stop-opacity="0.85"/>
    <stop offset="100%" stop-color="#000000" stop-opacity="1"/>
  </radialGradient>
  <linearGradient id="spectrum" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%"   stop-color="#ff2d2d"/>
    <stop offset="16%"  stop-color="#ff8c00"/>
    <stop offset="33%"  stop-color="#ffe000"/>
    <stop offset="50%"  stop-color="#37ff6b"/>
    <stop offset="66%"  stop-color="#00e5ff"/>
    <stop offset="83%"  stop-color="#4066ff"/>
    <stop offset="100%" stop-color="#b04cff"/>
  </linearGradient>
  <filter id="bloom" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="26" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="b"/></feMerge>
  </filter>
</defs>
<rect width="{W}" height="{H}" fill="#000000"/>
<rect width="{W}" height="{H}" fill="url(#halo)"/>
<g transform="translate({TX:.2f},{TY:.2f}) scale({S})">
  <g filter="url(#bloom)" opacity="0.85">
    {paths("url(#spectrum)", 6.4)}
  </g>
  {paths("url(#spectrum)", 5.4)}
</g>
</svg>'''

# ---------------- ANTI-PRISMATIC ----------------
# void ground, warm-ash glyph, dim teal ghost-bloom (crushed chroma)
antiprism = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <radialGradient id="ground" cx="50%" cy="40%" r="60%">
    <stop offset="0%"  stop-color="#141020"/>
    <stop offset="55%" stop-color="#0d0a15"/>
    <stop offset="100%" stop-color="#08060e"/>
  </radialGradient>
  <filter id="ghost" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="15"/>
  </filter>
  <filter id="ghost2" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="7"/>
  </filter>
  <radialGradient id="ashgrad" gradientUnits="userSpaceOnUse" cx="60" cy="57" r="60">
    <stop offset="0%"   stop-color="#b0aca3"/>
    <stop offset="32%"  stop-color="#8b887f"/>
    <stop offset="66%"  stop-color="#59574f"/>
    <stop offset="100%" stop-color="#302f2a"/>
  </radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#ground)"/>
<g transform="translate({TX:.2f},{TY:.2f}) scale({S})">
  <g filter="url(#ghost)" opacity="0.5">
    {paths("#4fa878", 7.0)}
  </g>
  <g filter="url(#ghost2)" opacity="0.6">
    {paths("#63c48f", 6.0)}
  </g>
  {paths("url(#ashgrad)", 5.4)}
</g>
</svg>'''

# ---------------- PRISMATIC DREAM (dark refraction) ----------------
# muted spectral chromatic-aberration fringing on the glyph, on near-black.
# no glow orb, no bright hues — light bent through glass, dream-staircase.
def csplit(color, ox, oy, blur, op):
    # screen blend so dispersed hues ADD like refracted light, not muddy
    return (f'<g transform="translate({ox},{oy})" filter="url(#b{blur})" '
            f'opacity="{op}" style="mix-blend-mode:screen">\n{paths(color, 5.0)}\n</g>')

dream = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <radialGradient id="dground" cx="50%" cy="40%" r="62%">
    <stop offset="0%"  stop-color="#131118"/>
    <stop offset="55%" stop-color="#0b0a11"/>
    <stop offset="100%" stop-color="#060509"/>
  </radialGradient>
  <filter id="b2" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2"/></filter>
  <filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
  <filter id="b4" x="-55%" y="-55%" width="210%" height="210%"><feGaussianBlur stdDeviation="4"/></filter>
  <filter id="b5" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>
  <radialGradient id="dashgrad" gradientUnits="userSpaceOnUse" cx="60" cy="57" r="60">
    <stop offset="0%"   stop-color="#b7b3c0"/>
    <stop offset="34%"  stop-color="#8d8a97"/>
    <stop offset="68%"  stop-color="#59565f"/>
    <stop offset="100%" stop-color="#2f2e34"/>
  </radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#dground)"/>
<g transform="translate({TX:.2f},{TY:.2f}) scale({S})">
  {csplit("#c0446e", -3.4,  2.6,  4, 0.72)}
  {csplit("#b05038", -2.2,  3.4,  4, 0.5)}
  {csplit("#4fae74",  0.1,  0.4,  3, 0.6)}
  {csplit("#22b0c0",  2.8, -1.4,  4, 0.72)}
  {csplit("#4f6fd8",  3.8, -2.8,  4, 0.55)}
  {csplit("#9a5fd8",  4.6, -3.8,  5, 0.42)}
  {paths("url(#dashgrad)", 5.0)}
</g>
</svg>'''

open("prismatic.svg","w").write(prismatic)
open("antiprism.svg","w").write(antiprism)
open("dream.svg","w").write(dream)
print("wrote prismatic.svg, antiprism.svg, dream.svg")
