# generate_ascii_svg.py
import html
import os
from PIL import Image, ImageEnhance

IMAGE_PATH = "mann-profile.jpeg"
OUTPUT_PATH = "assets/banner.svg"
ASCII_CHARS = " .,:;i1tfLCG08@"
COLS = 54

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)


def build_ascii_rows(image_path: str, cols: int = COLS):
    img = Image.open(image_path).convert("RGB")
    # Boost contrast & color slightly so the purple neon glow pops on dark bg
    img = ImageEnhance.Contrast(img).enhance(1.25)
    img = ImageEnhance.Color(img).enhance(1.2)

    w, h = img.size
    rows = max(1, int(cols * (h / w) * 0.52))
    img = img.resize((cols, rows), Image.Resampling.LANCZOS)

    svg_rows = []
    for y in range(rows):
        spans = []
        for x in range(cols):
            r, g, b = img.getpixel((x, y))
            lum = int(0.299 * r + 0.587 * g + 0.114 * b)
            char = ASCII_CHARS[lum * (len(ASCII_CHARS) - 1) // 255]
            # Keep dark background subtle, let bright neon pixels shine
            if lum < 18:
                char = " "
            safe_char = html.escape(char)
            spans.append(f'<tspan fill="rgb({r},{g},{b})">{safe_char}</tspan>')
        svg_rows.append("".join(spans))
    return svg_rows


ascii_rows = build_ascii_rows(IMAGE_PATH)
row_count = len(ascii_rows)
line_height = 11.5
top_offset = 62
ascii_height = row_count * line_height
svg_height = max(410, int(top_offset + ascii_height + 30))
svg_width = 880

# Build animated ASCII text rows
ascii_svg_elements = []
for i, row_content in enumerate(ascii_rows):
    y_pos = top_offset + i * line_height
    delay = round(0.15 + i * 0.045, 3)
    ascii_svg_elements.append(
        f'  <text x="24" y="{y_pos:.1f}" class="ascii-row" '
        f'style="animation-delay: {delay}s">{row_content}</text>'
    )

# Right-side terminal info lines (staggered boot)
info_lines = [
    ("mannshah24", "@dev-terminal", "#c084fc", "#f8fafc"),
    ("───────────────────────────────", "", "#3f3f46", ""),
    ("Role      ", "AI & Web3 Builder • CSE @ MSU Baroda", "#a855f7", "#e4e4e7"),
    ("Leading   ", "President @ Code Vimarsh", "#a855f7", "#e4e4e7"),
    ("Intern    ", "Computer Centre, MSU Baroda (ClassLens)", "#a855f7", "#e4e4e7"),
    ("Focus     ", "Autonomous Agents • ZK/TEE • Solana • EVM", "#a855f7", "#e4e4e7"),
    ("Core Stack", "Rust • Solidity • TypeScript • Python • Flutter", "#a855f7", "#e4e4e7"),
    ("Shipped   ", "Obligor • VendingAgent • AgentInvoice • AuraMesh", "#a855f7", "#e4e4e7"),
    ("Status    ", "Building deterministic rails for AI agents", "#facc15", "#fef08a"),
]

info_svg_elements = []
base_info_y = 86
for idx, (label, value, l_col, v_col) in enumerate(info_lines):
    y_pos = base_info_y + idx * 28
    delay = round(0.45 + idx * 0.12, 2)
    if idx == 0:
        line_markup = (
            f'<tspan fill="{l_col}" font-weight="700">{html.escape(label)}</tspan>'
            f'<tspan fill="{v_col}" font-weight="700">{html.escape(value)}</tspan>'
        )
    elif idx == 1:
        line_markup = f'<tspan fill="{l_col}">{html.escape(label)}</tspan>'
    else:
        line_markup = (
            f'<tspan fill="{l_col}" font-weight="600">{html.escape(label)}</tspan>'
            f'<tspan fill="#71717a"> : </tspan>'
            f'<tspan fill="{v_col}">{html.escape(value)}</tspan>'
        )
    info_svg_elements.append(
        f'  <text x="405" y="{y_pos}" class="info-row" '
        f'style="animation-delay: {delay}s">{line_markup}</text>'
    )

scan_end_y = int(ascii_height)
scan_duration = round(row_count * 0.045 + 0.3, 2)

svg_code = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{svg_width}" height="{svg_height}" viewBox="0 0 {svg_width} {svg_height}">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#09090d" />
      <stop offset="100%" stop-color="#120c1c" />
    </linearGradient>
    <linearGradient id="borderGlow" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a855f7" />
      <stop offset="50%" stop-color="#ec4899" />
      <stop offset="100%" stop-color="#facc15" />
    </linearGradient>
    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#a855f7" stop-opacity="0" />
      <stop offset="50%" stop-color="#c084fc" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.95" />
    </linearGradient>
    <filter id="neonGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>

  <style>
    .terminal-bg {{ fill: url(#bgGrad); stroke: url(#borderGlow); stroke-width: 1.5; }}
    .title-text {{ font-family: 'JetBrains Mono', 'Fira Code', monospace; font-size: 12px; fill: #a1a1aa; }}
    .ascii-row {{
      font-family: 'JetBrains Mono', 'Fira Code', 'Courier New', monospace;
      font-size: 10px;
      white-space: pre;
      opacity: 0;
      animation: scanReveal 0.45s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }}
    .info-row {{
      font-family: 'JetBrains Mono', 'Fira Code', monospace;
      font-size: 13px;
      opacity: 0;
      animation: slideFade 0.5s ease-out forwards;
    }}
    .scan-beam {{
      fill: url(#scanGrad);
      opacity: 0;
      animation: beamSweep {scan_duration}s linear 0.15s forwards;
    }}
    .cursor {{
      fill: #c084fc;
      animation: blink 1s step-end infinite;
    }}
    @keyframes scanReveal {{
      0% {{ opacity: 0; filter: brightness(2.8); }}
      60% {{ opacity: 1; filter: brightness(1.4); }}
      100% {{ opacity: 1; filter: brightness(1); }}
    }}
    @keyframes beamSweep {{
      0% {{ transform: translateY(0px); opacity: 0.9; }}
      90% {{ transform: translateY({scan_end_y}px); opacity: 0.9; }}
      100% {{ transform: translateY({scan_end_y + 8}px); opacity: 0; }}
    }}
    @keyframes slideFade {{
      0% {{ opacity: 0; transform: translateX(12px); }}
      100% {{ opacity: 1; transform: translateX(0); }}
    }}
    @keyframes blink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0; }}
    }}
  </style>

  <!-- Terminal Window -->
  <rect x="2" y="2" width="{svg_width - 4}" height="{svg_height - 4}" rx="14" class="terminal-bg" />

  <!-- Top Bar -->
  <path d="M 2 16 Q 2 2 16 2 L {svg_width - 16} 2 Q {svg_width - 2} 2 {svg_width - 2} 16 L {svg_width - 2} 36 L 2 36 Z" fill="#18181f" />
  <circle cx="24" cy="19" r="5.5" fill="#ef4444" />
  <circle cx="44" cy="19" r="5.5" fill="#eab308" />
  <circle cx="64" cy="19" r="5.5" fill="#22c55e" />
  <text x="{svg_width // 2}" y="23" text-anchor="middle" class="title-text">mannshah24 — neofetch --ascii-render --neon</text>

  <!-- Vertical Divider -->
  <line x1="378" y1="54" x2="378" y2="{svg_height - 24}" stroke="#27272a" stroke-width="1" stroke-dasharray="4 4" />

  <!-- Animated ASCII Portrait -->
  <g xml:space="preserve">
{chr(10).join(ascii_svg_elements)}
  </g>

  <!-- Holographic Scanline Beam -->
  <rect x="20" y="{top_offset - 10}" width="340" height="6" rx="3" class="scan-beam" filter="url(#neonGlow)" />

  <!-- Right-Side Info -->
{chr(10).join(info_svg_elements)}

  <!-- Color Palette Swatches + Blinking Prompt -->
  <g transform="translate(405, {base_info_y + len(info_lines) * 28 + 10})">
    <rect x="0" y="0" width="22" height="12" rx="3" fill="#09090d" stroke="#3f3f46" />
    <rect x="28" y="0" width="22" height="12" rx="3" fill="#a855f7" />
    <rect x="56" y="0" width="22" height="12" rx="3" fill="#c084fc" />
    <rect x="84" y="0" width="22" height="12" rx="3" fill="#ec4899" />
    <rect x="112" y="0" width="22" height="12" rx="3" fill="#facc15" />
    <rect x="140" y="0" width="22" height="12" rx="3" fill="#e4e4e7" />
    <text x="0" y="38" class="title-text" fill="#c084fc">$ ./ship_fast.sh --ai --web3</text>
    <rect x="218" y="27" width="8" height="14" class="cursor" />
  </g>
</svg>
'''

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(svg_code)

print(f"Generated {OUTPUT_PATH} ({COLS}x{row_count} ASCII grid, {svg_width}x{svg_height}px)")