# generate_tech_stack_svg.py
import os

OUTPUT_PATH = "assets/tech-arsenal.svg"
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

ROW_1 = [
    ("RUST", "#facc15", "SYSTEMS"),
    ("SOLIDITY", "#c084fc", "EVM"),
    ("TYPESCRIPT", "#38bdf8", "FULL-STACK"),
    ("PYTHON", "#facc15", "AI / ML"),
    ("C++", "#a855f7", "DSA"),
    ("DART", "#38bdf8", "MOBILE"),
]

ROW_2 = [
    ("SOLANA", "#c084fc", "WEB3"),
    ("NEXT.JS", "#e4e4e7", "WEB"),
    ("REACT", "#38bdf8", "UI"),
    ("FLUTTER", "#38bdf8", "APP"),
    ("NODE.JS", "#4ade80", "BACKEND"),
    ("POSTGRESQL", "#38bdf8", "DB"),
    ("RABBITMQ", "#fb923c", "QUEUE"),
    ("AWS", "#facc15", "CLOUD"),
]

PILL_W = 152
PILL_H = 44
GAP = 16
STEP = PILL_W + GAP


def build_track(items, y_pos):
    """Build two identical copies side-by-side for a seamless infinite loop."""
    total_w = len(items) * STEP
    pills = []
    for copy in range(2):
        offset_x = copy * total_w
        for i, (name, color, tag) in enumerate(items):
            x = offset_x + i * STEP
            pills.append(
                f'''    <g transform="translate({x}, {y_pos})">
      <rect width="{PILL_W}" height="{PILL_H}" rx="22" fill="#111118" stroke="{color}" stroke-opacity="0.45" stroke-width="1.2" />
      <circle cx="20" cy="22" r="4.5" fill="{color}" class="pulse-dot" />
      <text x="34" y="21" class="tech-name">{name}</text>
      <text x="34" y="34" class="tech-tag" fill="{color}">{tag}</text>
    </g>'''
            )
    return "\n".join(pills), total_w


row1_markup, row1_w = build_track(ROW_1, 66)
row2_markup, row2_w = build_track(ROW_2, 132)

svg_code = f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="205" viewBox="0 0 880 205">
  <defs>
    <linearGradient id="panelBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#09090d" />
      <stop offset="100%" stop-color="#120c1c" />
    </linearGradient>
    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a855f7" />
      <stop offset="50%" stop-color="#facc15" />
      <stop offset="100%" stop-color="#22c55e" />
    </linearGradient>
    <!-- Soft fade masks on left and right edges -->
    <linearGradient id="fadeLeft" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#09090d" stop-opacity="1" />
      <stop offset="100%" stop-color="#09090d" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="fadeRight" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#120c1c" stop-opacity="0" />
      <stop offset="100%" stop-color="#120c1c" stop-opacity="1" />
    </linearGradient>
    <pattern id="dotGrid" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="#27272a" />
    </pattern>
    <clipPath id="trackClip">
      <rect x="8" y="48" width="864" height="148" rx="10" />
    </clipPath>
  </defs>

  <style>
    .header-text {{
      font-family: 'JetBrains Mono', 'Fira Code', monospace;
      font-size: 12px;
      font-weight: 600;
      fill: #a1a1aa;
      letter-spacing: 1px;
    }}
    .tech-name {{
      font-family: 'JetBrains Mono', 'Fira Code', monospace;
      font-size: 12.5px;
      font-weight: 700;
      fill: #f4f4f5;
      letter-spacing: 0.6px;
    }}
    .tech-tag {{
      font-family: 'JetBrains Mono', 'Fira Code', monospace;
      font-size: 9px;
      font-weight: 600;
      opacity: 0.85;
      letter-spacing: 0.8px;
    }}
    .track-left {{
      animation: scrollLeft 18s linear infinite;
    }}
    .track-right {{
      animation: scrollRight 22s linear infinite;
    }}
    .pulse-dot {{
      animation: pulse 2.2s ease-in-out infinite;
    }}
    @keyframes scrollLeft {{
      0% {{ transform: translateX(0px); }}
      100% {{ transform: translateX(-{row1_w}px); }}
    }}
    @keyframes scrollRight {{
      0% {{ transform: translateX(-{row2_w}px); }}
      100% {{ transform: translateX(0px); }}
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
  </style>

  <!-- Outer Panel -->
  <rect x="2" y="2" width="876" height="201" rx="14" fill="url(#panelBg)" stroke="url(#borderGrad)" stroke-width="1.2" />
  <rect x="4" y="4" width="872" height="197" rx="12" fill="url(#dotGrid)" opacity="0.6" />

  <!-- Header Bar -->
  <circle cx="24" cy="26" r="4" fill="#22c55e" class="pulse-dot" />
  <text x="38" y="30" class="header-text">TECH ARSENAL // ACTIVE MODULES</text>
  <text x="856" y="30" text-anchor="end" class="header-text" fill="#c084fc">[ LIVE STREAM ]</text>
  <line x1="16" y1="44" x2="864" y2="44" stroke="#27272a" stroke-width="1" />

  <!-- Animated Dual-Track Marquee -->
  <g clip-path="url(#trackClip)">
    <g class="track-left">
{row1_markup}
    </g>
    <g class="track-right">
{row2_markup}
    </g>

    <!-- Edge Fade Overlays -->
    <rect x="8" y="48" width="70" height="148" fill="url(#fadeLeft)" />
    <rect x="802" y="48" width="70" height="148" fill="url(#fadeRight)" />
  </g>
</svg>
'''

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(svg_code)

print(f"Generated {OUTPUT_PATH}")