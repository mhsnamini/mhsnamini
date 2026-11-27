#!/usr/bin/env python3
"""
Profile asset generator — minimal black + neon-green "root" theme.

    assets/hero.svg                  animated binary rain + hooded hacker
    assets/project-daneshjooyar.svg  featured project card

Deterministic (seeded) so the repo diff stays clean.
Run:  python generate_assets.py
"""

import os
import random

OUT_DIR = "assets"

# ---------------------------------------------------------------- palette
BG = "#020604"
GREEN = "#00ff6a"
GREEN_HI = "#8dffb9"
GREEN_PALE = "#d9ffe8"
GREEN_DIM = "#0a6b36"
GREEN_DEEP = "#052e18"
MONO = "Consolas, 'Courier New', monospace"


def header(w, h):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img">'
    )


# ---------------------------------------------------------------- rain
def rain_layer(width, height, step, cell, seed, dim, bright,
               opacity=(0.12, 0.30), bright_ratio=0.15,
               dur=(8.0, 16.0), prefix="r"):
    """Falling 0/1 columns.

    Each column is a single text run, duplicated once and translated by one
    full run height. Because both copies are identical, the SMIL loop is
    seamless.
    """
    rnd = random.Random(seed)
    defs = []
    groups = []
    idx = 0

    for x in range(step // 2, width, step):
        n = int(height / cell) + 2
        chars = [rnd.choice("01") for _ in range(n)]
        is_bright = rnd.random() < bright_ratio
        color = bright if is_bright else dim
        op = rnd.uniform(*opacity) * (1.3 if is_bright else 1.0)
        op = min(op, 0.92)

        spans = "".join(
            f'<tspan dy="{0 if i == 0 else cell}">{c}</tspan>'
            for i, c in enumerate(chars)
        )
        cid = f"{prefix}{idx}"
        defs.append(
            f'<text id="{cid}" x="{x}" y="0" font-family="{MONO}" '
            f'font-size="{cell * 0.86:.1f}" fill="{color}" '
            f'xml:space="preserve">{spans}</text>'
        )

        d = rnd.uniform(*dur)
        begin = -rnd.uniform(0, d)
        groups.append(
            f'<g opacity="{op:.2f}">'
            f'<animateTransform attributeName="transform" type="translate" '
            f'from="0 {-height}" to="0 0" dur="{d:.1f}s" begin="{begin:.1f}s" '
            f'repeatCount="indefinite"/>'
            f'<use href="#{cid}"/><use href="#{cid}" y="{height}"/></g>'
        )
        idx += 1

    return f'<defs>{"".join(defs)}</defs>' + "".join(groups)


# ---------------------------------------------------------------- hooded figure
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


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1200, 460

    bg_rain = rain_layer(
        W, H, step=26, cell=16, seed=11,
        dim=GREEN_DIM, bright=GREEN,
        opacity=(0.13, 0.30), bright_ratio=0.18,
        dur=(7.0, 14.0), prefix="b",
    )

    figure_rain = rain_layer(
        640, 640, step=13, cell=15, seed=5,
        dim="#0fbf5a", bright=GREEN_HI,
        opacity=(0.30, 0.62), bright_ratio=0.28,
        dur=(5.0, 11.0), prefix="f",
    )

    return header(W, H) + f"""
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#010403"/>
      <stop offset="0.5" stop-color="#04100a"/>
      <stop offset="1" stop-color="#010302"/>
    </linearGradient>

    <linearGradient id="nameGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#f2fff7"/>
      <stop offset="0.42" stop-color="{GREEN}"/>
      <stop offset="1" stop-color="#00a844"/>
    </linearGradient>

    <linearGradient id="rainFade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.18" stop-color="#fff" stop-opacity="1"/>
      <stop offset="0.82" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>

    <radialGradient id="aura" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{GREEN}" stop-opacity="0.20"/>
      <stop offset="0.6" stop-color="{GREEN}" stop-opacity="0.05"/>
      <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="faceVoid" cx="0.5" cy="0.55" r="0.62">
      <stop offset="0" stop-color="#0b2416"/>
      <stop offset="0.7" stop-color="#040c07"/>
      <stop offset="1" stop-color="#000000"/>
    </radialGradient>

    <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="6" result="b"/>
      <feMerge>
        <feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>

    <mask id="fade">
      <rect width="{W}" height="{H}" fill="url(#rainFade)"/>
    </mask>

    <clipPath id="hoodClip"><path d="{HOOD}"/></clipPath>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#bg)"/>

  <!-- background rain -->
  <g mask="url(#fade)">
    {bg_rain}
  </g>

  <!-- figure aura -->
  <ellipse cx="952" cy="250" rx="250" ry="240" fill="url(#aura)"/>

  <!-- ============ hooded hacker filled with live 0/1 rain ============ -->
  <g transform="translate(742,18) scale(0.66)">
    <!-- dark separation halo -->
    <path d="{HOOD}" fill="none" stroke="#000000" stroke-opacity="0.85" stroke-width="16"/>

    <g clip-path="url(#hoodClip)">
      <rect width="640" height="640" fill="#02100a"/>
      {figure_rain}
      <rect width="640" height="640" fill="#000000" opacity="0.18"/>
    </g>

    <path d="{HOOD}" fill="none" stroke="{GREEN}" stroke-opacity="0.75"
          stroke-width="2.4" filter="url(#softGlow)"/>

    <!-- hood fold -->
    <path d="M206 132 C252 96 388 96 434 132" fill="none"
          stroke="{GREEN}" stroke-opacity="0.20" stroke-width="1.6"/>

    <!-- face void -->
    <path d="{FACE}" fill="url(#faceVoid)" stroke="{GREEN}"
          stroke-opacity="0.55" stroke-width="1.8"/>

    <!-- eyes -->
    <g filter="url(#glow)">
      <rect x="276" y="238" width="28" height="6" rx="3" fill="{GREEN}"/>
      <rect x="336" y="238" width="28" height="6" rx="3" fill="{GREEN}"/>
    </g>
    <g opacity="0.6">
      <rect x="281" y="239" width="18" height="4" rx="2" fill="{GREEN_PALE}"/>
      <rect x="341" y="239" width="18" height="4" rx="2" fill="{GREEN_PALE}"/>
    </g>

    <!-- drawstrings -->
    <g stroke="{GREEN}" stroke-opacity="0.55" stroke-width="2.6" fill="none">
      <path d="M300 352 C295 396 292 424 294 470"/>
      <path d="M340 352 C345 396 348 424 346 470"/>
    </g>
  </g>

  <!-- ============ name block ============ -->
  <text x="72" y="112" font-family="{MONO}" font-size="13" fill="{GREEN}"
        opacity="0.55" letter-spacing="2">[ root@mhsnamini ]</text>

  <g font-family="{MONO}" font-size="80" font-weight="bold" letter-spacing="4">
    <text x="69" y="200" fill="#00e5ff" opacity="0.20">MOHSEN AMINI</text>
    <text x="75" y="200" fill="#ff2d75" opacity="0.16">MOHSEN AMINI</text>
    <text x="72" y="200" fill="url(#nameGrad)" filter="url(#glow)">MOHSEN AMINI</text>
  </g>

  <text x="74" y="240" font-family="{MONO}" font-size="16" fill="{GREEN_HI}"
        letter-spacing="1.2">&gt; FULL-STACK ENGINEER · UI/UX ARCHITECT</text>
  <text x="74" y="266" font-family="{MONO}" font-size="16" fill="{GREEN}"
        opacity="0.62" letter-spacing="1.2">&gt; FOUNDER @ UIXFORGE</text>

  <line x1="74" y1="300" x2="620" y2="300" stroke="{GREEN}" stroke-opacity="0.18"/>

  <g font-family="{MONO}" font-size="12.5" fill="{GREEN_HI}" opacity="0.72">
    <circle cx="80" cy="329" r="4" fill="{GREEN}" filter="url(#softGlow)">
      <animate attributeName="opacity" values="1;0.15;1" dur="2s" repeatCount="indefinite"/>
    </circle>
    <text x="96" y="334" letter-spacing="1.6">SYS.ONLINE · URMIA, IR</text>
    <text x="330" y="334" letter-spacing="1.6" opacity="0.65">0x01 · 0b01001101</text>
  </g>
</svg>
"""


# ---------------------------------------------------------------- project card
def project_card():
    W, H = 900, 252
    tags = ["JavaScript", "PWA", "Android", "RTL"]
    tag_els = []
    x = 42
    for t in tags:
        w = len(t) * 7.4 + 26
        tag_els.append(
            f'<rect x="{x:.1f}" y="178" width="{w:.1f}" height="26" rx="13" '
            f'fill="{GREEN}" fill-opacity="0.06" stroke="{GREEN}" stroke-opacity="0.28"/>'
            f'<text x="{x + w / 2:.1f}" y="195.5" text-anchor="middle" '
            f'font-family="{MONO}" font-size="11.5" fill="{GREEN_HI}" '
            f'letter-spacing="0.8">{t}</text>'
        )
        x += w + 9

    return header(W, H) + f"""
  <defs>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#eafff2"/>
      <stop offset="1" stop-color="{GREEN}"/>
    </linearGradient>
    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="card"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  </defs>

  <rect width="{W}" height="{H}" rx="14" fill="#000000" fill-opacity="0.55"
        stroke="{GREEN}" stroke-opacity="0.26"/>
  <g clip-path="url(#card)">
    <rect width="{W}" height="{H}" fill="#00ff6a" opacity="0.012"/>
    <g opacity="0.07" font-family="{MONO}" font-size="11" fill="{GREEN}">
      <text x="452" y="96">0101 0011 0100</text>
      <text x="470" y="118">1100 1011 0010</text>
      <text x="452" y="140">0011 0100 1010</text>
    </g>
  </g>

  <!-- window chrome -->
  <path d="M0 48 H{W}" stroke="{GREEN}" stroke-opacity="0.14"/>
  <circle cx="26" cy="24" r="4.5" fill="{GREEN}" opacity="0.8"/>
  <circle cx="44" cy="24" r="4.5" fill="{GREEN}" opacity="0.3"/>
  <circle cx="62" cy="24" r="4.5" fill="{GREEN}" opacity="0.15"/>
  <text x="84" y="28" font-family="{MONO}" font-size="12" fill="{GREEN_HI}"
        opacity="0.6">~/projects/daneshjooyar</text>

  <!-- live status -->
  <g>
    <circle cx="770" cy="24" r="4.5" fill="{GREEN}" filter="url(#softGlow)">
      <animate attributeName="opacity" values="1;0.15;1" dur="1.6s" repeatCount="indefinite"/>
    </circle>
    <text x="784" y="28" font-family="{MONO}" font-size="11.5" fill="{GREEN}"
          letter-spacing="1.6">LIVE</text>
  </g>

  <!-- title -->
  <text x="42" y="118" font-family="{MONO}" font-size="38" font-weight="bold"
        letter-spacing="2" fill="url(#titleGrad)" filter="url(#softGlow)">DANESHJOOYAR</text>
  <text x="42" y="148" font-family="{MONO}" font-size="14" fill="{GREEN_PALE}"
        opacity="0.85">Persian student-life platform — Android app + installable PWA.</text>

  {''.join(tag_els)}

  <!-- right meta -->
  <g font-family="{MONO}" text-anchor="end">
    <text x="858" y="118" font-size="11.5" fill="{GREEN}" opacity="0.55"
          letter-spacing="1.2">mhsnamini.github.io</text>
    <text x="858" y="140" font-size="13" fill="{GREEN_HI}"
          letter-spacing="1.2">/daneshjooyar</text>
    <text x="858" y="196" font-size="11.5" fill="{GREEN}" opacity="0.45"
          letter-spacing="1.2">↗ open live demo</text>
  </g>
</svg>
"""


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    assets = {
        "hero.svg": hero(),
        "project-daneshjooyar.svg": project_card(),
    }
    for name, svg in assets.items():
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
        print(f"  + {path}  ({len(svg) / 1024:.1f} KB)")
    print("done.")


if __name__ == "__main__":
    main()
