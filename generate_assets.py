#!/usr/bin/env python3
"""
GOD ENGINE :: profile asset generator
-------------------------------------
Builds the black + neon-green "root" theme assets:

    assets/banner.svg    terminal hero banner with matrix rain
    assets/hacker.svg    hooded hacker built entirely from 0 and 1
    assets/terminal.svg  live-looking whoami terminal card
    assets/divider.svg   binary divider

Everything is deterministic (seeded) so the repo diff stays clean.
Run:  python generate_assets.py
"""

import os
import random

OUT_DIR = "assets"

# ---------------------------------------------------------------- palette
BG = "#030806"
BLACK = "#000000"
GREEN = "#00ff6a"
GREEN_HI = "#8dffb9"
GREEN_PALE = "#d9ffe8"
GREEN_MID = "#1fc96a"
GREEN_DIM = "#0a6b36"
GREEN_DEEP = "#052e18"
MONO = "Consolas, 'Courier New', monospace"

W, H = 1200, 340


def header(w, h):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img">'
    )


# ---------------------------------------------------------------- defs
DEFS = f"""
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#020604"/>
      <stop offset="0.55" stop-color="#04100a"/>
      <stop offset="1" stop-color="#010403"/>
    </linearGradient>

    <linearGradient id="nameGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#eafff2"/>
      <stop offset="0.45" stop-color="{GREEN}"/>
      <stop offset="1" stop-color="#00b34a"/>
    </linearGradient>

    <linearGradient id="edgeFade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{GREEN}" stop-opacity="0"/>
      <stop offset="0.15" stop-color="{GREEN}" stop-opacity="0.9"/>
      <stop offset="0.85" stop-color="{GREEN}" stop-opacity="0.9"/>
      <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
    </linearGradient>

    <radialGradient id="aura" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{GREEN}" stop-opacity="0.22"/>
      <stop offset="0.55" stop-color="{GREEN}" stop-opacity="0.06"/>
      <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="faceVoid" cx="0.5" cy="0.55" r="0.62">
      <stop offset="0" stop-color="#0b2416"/>
      <stop offset="0.65" stop-color="#040c07"/>
      <stop offset="1" stop-color="#000000"/>
    </radialGradient>

    <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="6" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="4" fill="none"/>
      <rect width="4" height="1" fill="#00ff6a" opacity="0.035"/>
    </pattern>

    <clipPath id="frameClip">
      <rect x="28" y="28" width="1144" height="284" rx="12"/>
    </clipPath>
  </defs>
"""


# ---------------------------------------------------------------- helpers
def matrix_rain(width, height, step=23, fs=13, seed=7):
    """Dim binary rain used as background texture."""
    rnd = random.Random(seed)
    out = []
    for x in range(6, width, step):
        n = rnd.randint(4, 16)
        y0 = rnd.randint(-140, height - 40)
        bright = rnd.random() < 0.18
        color = GREEN if bright else GREEN_DIM
        op = rnd.uniform(0.16, 0.30) if not bright else rnd.uniform(0.28, 0.48)
        chars = "".join(rnd.choice("01") for _ in range(n))
        spans = "".join(
            f'<tspan x="{x}" dy="{0 if i == 0 else fs}">{c}</tspan>'
            for i, c in enumerate(chars)
        )
        out.append(
            f'<text y="{y0}" font-family="{MONO}" font-size="{fs}" '
            f'fill="{color}" opacity="{op:.2f}" xml:space="preserve">{spans}</text>'
        )
    return "\n".join(out)


def grid(width, height, step=40):
    lines = []
    for x in range(0, width, step):
        lines.append(
            f'<line x1="{x}" y1="0" x2="{x}" y2="{height}" stroke="{GREEN}" stroke-opacity="0.045"/>'
        )
    for y in range(0, height, step):
        lines.append(
            f'<line x1="0" y1="{y}" x2="{width}" y2="{y}" stroke="{GREEN}" stroke-opacity="0.045"/>'
        )
    return "\n".join(lines)


# ---------------------------------------------------------------- banner
def banner():
    rain = matrix_rain(W, H, seed=11)
    g = grid(W, H)
    s = header(W, H) + DEFS + f"""
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <g clip-path="url(#frameClip)">
    {g}
    {rain}
    <rect width="{W}" height="{H}" fill="url(#scan)"/>
    <ellipse cx="330" cy="200" rx="420" ry="220" fill="url(#aura)"/>
  </g>

  <!-- terminal frame -->
  <rect x="28" y="28" width="1144" height="284" rx="12" fill="#000000" fill-opacity="0.42"
        stroke="{GREEN}" stroke-opacity="0.30" stroke-width="1.2"/>
  <path d="M28 70 H1172" stroke="{GREEN}" stroke-opacity="0.18"/>
  <circle cx="56" cy="49" r="4.5" fill="{GREEN}" opacity="0.85"/>
  <circle cx="74" cy="49" r="4.5" fill="{GREEN}" opacity="0.35"/>
  <circle cx="92" cy="49" r="4.5" fill="{GREEN}" opacity="0.18"/>
  <text x="120" y="54" font-family="{MONO}" font-size="13" fill="{GREEN_HI}" opacity="0.75">mhsnamini@github: ~/profile — zsh</text>
  <text x="1080" y="54" font-family="{MONO}" font-size="12" fill="{GREEN}" opacity="0.45" text-anchor="end">[ ENCRYPTED ]</text>

  <!-- glitch ghosts -->
  <g font-family="{MONO}" font-size="82" font-weight="bold" letter-spacing="5" opacity="0.28">
    <text x="61" y="178" fill="#00e5ff">MOHSEN AMINI</text>
    <text x="67" y="178" fill="#ff2d75" opacity="0.6">MOHSEN AMINI</text>
  </g>

  <!-- name -->
  <text x="64" y="178" font-family="{MONO}" font-size="82" font-weight="bold"
        letter-spacing="5" fill="url(#nameGrad)" filter="url(#glow)">MOHSEN AMINI</text>

  <!-- subtitle -->
  <text x="66" y="212" font-family="{MONO}" font-size="17" fill="{GREEN_HI}" opacity="0.92"
        letter-spacing="1.4">&gt; FULL-STACK ENGINEER   //   UI/UX ARCHITECT   //   FOUNDER @ UIXFORGE</text>

  <!-- prompt -->
  <text x="66" y="254" font-family="{MONO}" font-size="15" fill="{GREEN_PALE}" opacity="0.9">
    <tspan fill="{GREEN}">root@mhsnamini</tspan><tspan fill="{GREEN_PALE}">:</tspan><tspan fill="{GREEN_HI}">~</tspan><tspan fill="{GREEN_PALE}">$ </tspan><tspan fill="{GREEN_PALE}" opacity="0.85">./init.sh --status</tspan>
  </text>
  <text x="66" y="280" font-family="{MONO}" font-size="15" fill="{GREEN}" filter="url(#softGlow)">[ OK ] access granted · building the future in 0s and 1s</text>

  <!-- right status panel -->
  <g font-family="{MONO}" font-size="13.5" fill="{GREEN_HI}">
    <rect x="892" y="112" width="244" height="164" rx="8" fill="#000000" fill-opacity="0.55"
          stroke="{GREEN}" stroke-opacity="0.22"/>
    <text x="910" y="138" fill="{GREEN}" font-size="12.5" letter-spacing="2" opacity="0.85">[ SYSTEM STATUS ]</text>
    <g opacity="0.9">
      <text x="910" y="164">ACCESS <tspan fill="{GREEN}" dx="26">ROOT</tspan></text>
      <text x="910" y="186">NODE   <tspan fill="{GREEN}" dx="26">01</tspan></text>
      <text x="910" y="208">BUILD  <tspan fill="{GREEN}" dx="26">PASS</tspan></text>
      <text x="910" y="230">UPTIME <tspan fill="{GREEN}" dx="26">99.9%</tspan></text>
    </g>
    <text x="910" y="258" fill="{GREEN_DIM}" font-size="12">0x01 · 0b01001101</text>
  </g>

  <!-- blinking cursor -->
  <rect x="1148" y="240" width="9" height="16" fill="{GREEN}" opacity="0.9">
    <animate attributeName="opacity" values="0.9;0;0.9" dur="1.1s" repeatCount="indefinite"/>
  </rect>
</svg>
"""
    return s


# ---------------------------------------------------------------- hacker
# hooded silhouette in a 640 x 640 box
HOOD = (
    "M14 620 "
    "C16 560 30 512 60 472 "
    "C90 432 126 412 146 388 "
    "C160 370 170 356 174 330 "
    "C164 292 162 248 166 206 "
    "C174 108 236 40 320 40 "
    "C404 40 466 108 474 206 "
    "C478 248 476 292 466 330 "
    "C470 356 480 370 494 388 "
    "C514 412 550 432 580 472 "
    "C610 512 624 560 626 620 Z"
)

FACE = (
    "M320 148 "
    "C281 148 258 184 256 236 "
    "C254 288 280 330 320 342 "
    "C360 330 386 288 384 236 "
    "C382 184 359 148 320 148 Z"
)


def binary_field(seed=3):
    """Dense 0/1 grid, two passes: dim base + bright sparks."""
    rnd = random.Random(seed)
    rows = []
    fs = 13.0
    row_h = 15.0
    cols = 85
    cell = 7.6

    def spans(cells, skip_blank=False):
        out = []
        for i, c in enumerate(cells):
            if skip_blank and c == " ":
                continue
            out.append(f'<tspan x="{i * cell:.1f}">{c}</tspan>')
        return "".join(out)

    def row(y, body, fill, opacity):
        return (
            f'<text y="{y:.1f}" font-family="{MONO}" font-size="{fs}" fill="{fill}" '
            f'opacity="{opacity:.2f}">{body}</text>'
        )

    y = 22.0
    while y < 640:
        base = "".join(rnd.choice("01") for _ in range(cols))
        rows.append(row(y, spans(base), GREEN_MID, rnd.uniform(0.24, 0.48)))

        # sparse bright sparks on top of the base field
        spark = [c if rnd.random() < 0.07 else " " for c in base]
        rows.append(row(y, spans(spark, skip_blank=True), GREEN_HI, rnd.uniform(0.5, 0.8)))
        y += row_h
    return "\n".join(rows)


def hacker():
    field = binary_field(seed=5)
    w = h = 640
    return header(w, h) + DEFS + f"""
  <rect width="{w}" height="{h}" fill="none"/>
  <ellipse cx="320" cy="300" rx="310" ry="300" fill="url(#aura)"/>

  <defs>
    <clipPath id="hoodClip"><path d="{HOOD}"/></clipPath>
    <linearGradient id="depth" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#000000" stop-opacity="0"/>
      <stop offset="0.62" stop-color="#000000" stop-opacity="0.05"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0.55"/>
    </linearGradient>
  </defs>

  <!-- body made of 0 and 1 -->
  <g clip-path="url(#hoodClip)">
    <rect width="{w}" height="{h}" fill="#03100a"/>
    {field}
    <rect width="{w}" height="{h}" fill="url(#depth)"/>
    <rect width="{w}" height="{h}" fill="url(#scan)"/>
  </g>

  <!-- hood rim light -->
  <path d="{HOOD}" fill="none" stroke="{GREEN}" stroke-opacity="0.55" stroke-width="2" filter="url(#softGlow)"/>
  <path d="{HOOD}" fill="none" stroke="{GREEN_PALE}" stroke-opacity="0.16" stroke-width="1"/>

  <!-- hood fold -->
  <path d="M206 132 C252 96 388 96 434 132" fill="none"
        stroke="{GREEN}" stroke-opacity="0.22" stroke-width="1.4"/>

  <!-- shoulder seams -->
  <g fill="none" stroke="{GREEN}" stroke-opacity="0.20" stroke-width="1.6">
    <path d="M182 396 C162 436 146 472 138 524"/>
    <path d="M458 396 C478 436 494 472 502 524"/>
    <path d="M150 372 C220 402 420 402 490 372"/>
  </g>

  <!-- the void inside the hood -->
  <path d="{FACE}" fill="url(#faceVoid)" stroke="{GREEN}" stroke-opacity="0.5" stroke-width="1.6"/>

  <!-- glowing eyes -->
  <g filter="url(#glow)">
    <rect x="276" y="238" width="28" height="6" rx="3" fill="{GREEN}"/>
    <rect x="336" y="238" width="28" height="6" rx="3" fill="{GREEN}"/>
  </g>
  <g opacity="0.55" filter="url(#softGlow)">
    <rect x="281" y="239" width="18" height="4" rx="2" fill="{GREEN_PALE}"/>
    <rect x="341" y="239" width="18" height="4" rx="2" fill="{GREEN_PALE}"/>
  </g>

  <!-- hoodie drawstrings -->
  <g stroke="{GREEN}" stroke-opacity="0.6" stroke-width="2.6" fill="none" filter="url(#softGlow)">
    <path d="M300 352 C295 396 292 424 294 470"/>
    <path d="M340 352 C345 396 348 424 346 470"/>
  </g>
  <circle cx="294" cy="473" r="3.6" fill="{GREEN}" opacity="0.85"/>
  <circle cx="346" cy="473" r="3.6" fill="{GREEN}" opacity="0.85"/>
</svg>
"""


# ---------------------------------------------------------------- terminal
def terminal():
    w, h = 900, 340
    lines = [
        ("cmd", "root@mhsnamini:~$", " whoami"),
        ("out", "mohsen amini :: full-stack engineer + ui architect", ""),
        ("cmd", "root@mhsnamini:~$", " cat ./stack.json"),
        ("out", '{ "core"  : ["python", "django", "javascript", "react"],', ""),
        ("out", '  "design": ["figma", "design-systems", "motion"],', ""),
        ("out", '  "infra" : ["docker", "postgres", "redis", "git"] }', ""),
        ("cmd", "root@mhsnamini:~$", " ./mission.sh --status"),
        ("ok", "[ OK ] uixforge :: premium ui systems :: v1.x", ""),
    ]
    body = []
    y = 112
    for kind, a, b in lines:
        if kind == "cmd":
            body.append(
                f'<text x="56" y="{y}" font-family="{MONO}" font-size="15.5">'
                f'<tspan fill="{GREEN}">{a}</tspan><tspan fill="{GREEN_PALE}">{b}</tspan></text>'
            )
        elif kind == "ok":
            body.append(
                f'<text x="56" y="{y}" font-family="{MONO}" font-size="15.5" '
                f'fill="{GREEN}" filter="url(#softGlow)">{a}</text>'
            )
        else:
            body.append(
                f'<text x="56" y="{y}" font-family="{MONO}" font-size="15.5" '
                f'fill="{GREEN_HI}" opacity="0.8">{a}</text>'
            )
        y += 28

    return header(w, h) + DEFS + f"""
  <rect width="{w}" height="{h}" rx="14" fill="#000000" fill-opacity="0.55"
        stroke="{GREEN}" stroke-opacity="0.28"/>
  <g clip-path="url(#termClip)">
    <rect width="{w}" height="{h}" fill="url(#scan)"/>
  </g>
  <defs>
    <clipPath id="termClip"><rect width="{w}" height="{h}" rx="14"/></clipPath>
  </defs>

  <path d="M0 58 H{w}" stroke="{GREEN}" stroke-opacity="0.16"/>
  <circle cx="28" cy="29" r="5" fill="{GREEN}" opacity="0.8"/>
  <circle cx="48" cy="29" r="5" fill="{GREEN}" opacity="0.3"/>
  <circle cx="68" cy="29" r="5" fill="{GREEN}" opacity="0.15"/>
  <text x="96" y="34" font-family="{MONO}" font-size="13" fill="{GREEN_HI}" opacity="0.7">/bin/zsh — mhsnamini — 120x34</text>
  <text x="{w - 28}" y="34" font-family="{MONO}" font-size="12" fill="{GREEN}" opacity="0.4" text-anchor="end">0x01</text>

  {''.join(body)}

  <rect x="56" y="{y - 16}" width="9" height="17" fill="{GREEN}" opacity="0.9">
    <animate attributeName="opacity" values="0.9;0;0.9" dur="1.05s" repeatCount="indefinite"/>
  </rect>
</svg>
"""


# ---------------------------------------------------------------- status strip
def status_strip():
    w, h = 1100, 44
    fs = 12.5
    items = [
        ("SYS.ONLINE", True),
        ("FULL-STACK ENGINEER", False),
        ("UI / UX ARCHITECT", False),
        ("FOUNDER @ UIXFORGE", False),
        ("URMIA · IR", False),
    ]
    char_w = fs * 0.63 + 1.6
    gap = 12
    widths = [
        len(label) * char_w + (48 if dot else 34) for label, dot in items
    ]
    total = sum(widths) + gap * (len(items) - 1)
    x = (w - total) / 2
    pills = []
    for (label, dot), pw in zip(items, widths):
        pills.append(
            f'<rect x="{x:.1f}" y="7" width="{pw:.1f}" height="30" rx="15" '
            f'fill="{GREEN}" fill-opacity="0.05" stroke="{GREEN}" stroke-opacity="0.32"/>'
        )
        tx = x + pw / 2 + (7 if dot else 0)
        if dot:
            pills.append(
                f'<circle cx="{x + 19:.1f}" cy="22" r="3.4" fill="{GREEN}" filter="url(#softGlow)"/>'
            )
        pills.append(
            f'<text x="{tx:.1f}" y="26.5" text-anchor="middle" font-family="{MONO}" '
            f'font-size="{fs}" fill="{GREEN_HI}" letter-spacing="1.6">{label}</text>'
        )
        x += pw + gap

    return header(w, h) + DEFS + f"""
  <g>{''.join(pills)}</g>
</svg>
"""


# ---------------------------------------------------------------- divider
def divider():
    w, h = 1200, 46
    return header(w, h) + f"""
  <line x1="0" y1="23" x2="1200" y2="23" stroke="url(#edgeFade)" stroke-width="1"/>
  <rect x="452" y="14" width="296" height="18" fill="#030806"/>
  <g font-family="{MONO}" font-size="13" fill="{GREEN}" letter-spacing="7" text-anchor="middle">
    <text x="600" y="28" opacity="0.9">0 1 0 1 1 0 1 0</text>
  </g>
  <rect x="452" y="14" width="296" height="18" fill="none" stroke="{GREEN}" stroke-opacity="0.14"/>
</svg>
"""


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    assets = {
        "banner.svg": banner(),
        "hacker.svg": hacker(),
        "terminal.svg": terminal(),
        "status.svg": status_strip(),
        "divider.svg": divider(),
    }
    for name, svg in assets.items():
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
        print(f"  + {path}  ({len(svg) / 1024:.1f} KB)")
    print("done.")


if __name__ == "__main__":
    main()
