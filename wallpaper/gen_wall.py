#!/usr/bin/env python3
"""Generate prismatic + anti-prismatic phone wallpapers from the xytp 'A' glyph."""

W, H = 1440, 3120           # matches Galaxy S24 aspect (2.167)
S = 8.2                     # glyph scale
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
  <filter id="ghost" x="-80%" y="-80%" width="260%" height="260%">
    <feGaussianBlur stdDeviation="30"/>
  </filter>
  <filter id="ghost2" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="12"/>
  </filter>
  <radialGradient id="core" gradientUnits="userSpaceOnUse" cx="60" cy="42" r="24">
    <stop offset="0%"   stop-color="#e2f9ec" stop-opacity="0.9"/>
    <stop offset="40%"  stop-color="#8cd4a6" stop-opacity="0.55"/>
    <stop offset="100%" stop-color="#4fb07e" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="ashgrad" gradientUnits="userSpaceOnUse" cx="60" cy="57" r="60">
    <stop offset="0%"   stop-color="#b0aca3"/>
    <stop offset="32%"  stop-color="#8b887f"/>
    <stop offset="66%"  stop-color="#59574f"/>
    <stop offset="100%" stop-color="#302f2a"/>
  </radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#ground)"/>
<g transform="translate({TX:.2f},{TY:.2f}) scale({S})">
  <g filter="url(#ghost)" opacity="0.95">
    {paths("#4fa878", 8.5)}
  </g>
  <g filter="url(#ghost2)" opacity="0.9">
    {paths("#63c48f", 6.4)}
  </g>
  <circle cx="60" cy="42" r="22" fill="url(#core)"/>
  {paths("url(#ashgrad)", 5.4)}
</g>
</svg>'''

open("prismatic.svg","w").write(prismatic)
open("antiprism.svg","w").write(antiprism)
print("wrote prismatic.svg, antiprism.svg")
