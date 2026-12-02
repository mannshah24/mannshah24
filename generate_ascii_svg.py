# generate_ascii_svg.py
import html
import os
import random
from PIL import Image, ImageEnhance

IMAGE_PATH = "mann-profile.jpeg"
OUTPUT_PATH = "assets/banner.svg"
ASCII_CHARS = " .,:;i1tfLCG08@"
RAIN_GLYPHS = "01アイウエオカキクケコサシスセソタチツテトナニヌネノ"
COLS = 54

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
random.seed(24)  # Deterministic stagger pattern


def build_ascii_columns(image_path: str, cols: int = COLS):
    img = Image.open(image_path).convert("RGB")
    img = ImageEnhance.Contrast(img).enhance(1.25)
    img = ImageEnhance.Color(img).enhance(1.2)

    w, h = img.size
    rows = max(1, int(cols * (h / w) * 0.52))
    img = img.resize((cols, rows), Image.Resampling.LANCZOS)

    columns = []
    for x in range(cols):
        col_cells = []
        for y in range(rows):
            r, g, b = img.getpixel((x, y))
            lum = int(0.299 * r + 0.587 * g + 0.114 * b)
            char = ASCII_CHARS[lum * (len(ASCII_CHARS) - 1) // 255]
            if lum < 18:
                char = " "
            col_cells.append((html.escape(char), f"rgb({r},{g},{b})"))
        columns.append(col_cells)
    return columns, rows


ascii_columns, row_count = build_ascii_columns(IMAGE_PATH)
char_width = 6.2
line_height = 11.5
left_offset = 24
top_offset = 62
ascii_height = row_count * line_height
svg_height = max(410, int(top_offset + ascii_height + 30))
svg_width = 880

# Build portrait columns, initial bright streaks, and continuous background rain
col_svg_elements = []
streak_svg_elements = []
bg_rain_elements = []

for x_idx, col_cells in enumerate(ascii_columns):
    x_pos = left_offset + x_idx * char_width
    delay = round(0.1 + (x_idx % 9) * 0.11 + random.uniform(0.0, 0.35), 3)

    tspans = []
    for y_idx, (char, color) in enumerate(col_cells):
        dy = "0" if y_idx == 0 else f"{line_height}"
        tspans.append(f'<tspan x="{x_pos:.1f}" dy="{dy}" fill="{color}">{char}</tspan>')

    col_svg_elements.append(
        f'  <text x="{x_pos:.1f}" y="{top_offset}" class="ascii-col" '
        f'style="animation-delay: {delay}s">{"".join(tspans)}</text>'
    )

    # Initial bright drop-in streak (every 3rd column)
    if x_idx % 3 == 0:
        glyph_stream = "".join(
            f'<tspan x="{x_pos:.1f}" dy="{0 if i == 0 else 11.5}">'
            f'{random.choice(RAIN_GLYPHS)}</tspan>'
            for i in range(6)
        )
        streak_delay = max(0.0, round(delay - 0.18, 3))
        streak_svg_elements.append(
            f'  <text x="{x_pos:.1f}" y="{top_offset - 50}" class="rain-streak" '
            f'style="animation-delay: {streak_delay}s">{glyph_stream}</text>'
        )

    # Continuous faint background Matrix rain (every 2nd column)
    if x_idx % 2 == 0:
        stream_len = random.randint(7, 13)
        bg_glyphs = "".join(
            f'<tspan x="{x_pos:.1f}" dy="{0 if i == 0 else 11.5}">'
            f'{random.choice(RAIN_GLYPHS)}</tspan>'
            for i in range(stream_len)
        )
        loop_dur = round(random.uniform(3.2, 6.0), 2)
        loop_delay = round(random.uniform(1.1, 4.8), 2)
        bg_rain_elements.append(
            f'  <text x="{x_pos:.1f}" y="{top_offset - 90}" class="bg-rain" '
            f'style="animation-duration: {loop_dur}s; animation-delay: {loop_delay}s">'
            f'{bg_glyphs}</text>'
        )

# Right-side terminal info lines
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

drop_distance = int(ascii_height + 110)

svg_code = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{svg_width}" height="{svg_height}" viewBox="0 0 {svg_width} {svg_height}">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#09090d" />
      <stop offset="100%" stop-color="#120c1c" />
    </linearGradient>
    <linearGradient id="borderGlow" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22c55e" />
      <stop offset="50%" stop-color="#a855f7" />
      <stop offset="100%" stop-color="#facc15" />
    </linearGradient>
    <clipPath id="portraitClip">
      <rect x="16" y="46" width="352" height="{svg_height - 60}" rx="8" />
    </clipPath>
  </defs>

  <style>
    .terminal-bg {{ fill: url(#bgGrad); stroke: url(#borderGlow); stroke-width: 1.5; }}
    .title-text {{ font-family: 'JetBrains Mono', 'Fira Code', monospace; font-size: 12px; fill: #a1a1aa; }}
    .bg-rain {{
      font-family: 'JetBrains Mono', 'Fira Code', monospace;
      font-size: 10px;
      fill: #22c55e;
      opacity: 0;
      animation-name: bgRainLoop;
      animation-timing-function: linear;
      animation-iteration-count: infinite;
    }}
    .ascii-col {{
      font-family: 'JetBrains Mono', 'Fira Code', 'Courier New', monospace;
      font-size: 10px;
      white-space: pre;
      opacity: 0;
      animation: matrixDrop 0.85s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }}
    .rain-streak {{
      font-family: 'JetBrains Mono', 'Fira Code', monospace;
      font-size: 10px;
      fill: #4ade80;
      opacity: 0;
      animation: rainFall 0.95s linear forwards;
    }}
    .info-row {{
      font-family: 'JetBrains Mono', 'Fira Code', monospace;
      font-size: 13px;
      opacity: 0;
      animation: slideFade 0.5s ease-out forwards;
    }}
    .cursor {{
      fill: #4ade80;
      animation: blink 1s step-end infinite;
    }}
    @keyframes bgRainLoop {{
      0% {{
        opacity: 0;
        transform: translateY(0px);
      }}
      15% {{
        opacity: 0.22;
      }}
      80% {{
        opacity: 0.14;
      }}
      100% {{
        opacity: 0;
        transform: translateY({drop_distance}px);
      }}
    }}
    @keyframes matrixDrop {{
      0% {{
        opacity: 0;
        transform: translateY(-42px);
        filter: brightness(3.2) hue-rotate(85deg);
      }}
      45% {{
        opacity: 1;
        filter: brightness(1.8) hue-rotate(30deg);
      }}
      100% {{
        opacity: 1;
        transform: translateY(0px);
        filter: brightness(1) hue-rotate(0deg);
      }}
    }}
    @keyframes rainFall {{
      0% {{
        opacity: 0;
        transform: translateY(0px);
      }}
      15% {{
        opacity: 0.85;
      }}
      85% {{
        opacity: 0.45;
      }}
      100% {{
        opacity: 0;
        transform: translateY({drop_distance}px);
      }}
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
  <text x="{svg_width // 2}" y="23" text-anchor="middle" class="title-text">mannshah24 — neofetch --matrix-rain --loop</text>

  <!-- Vertical Divider -->
  <line x1="378" y1="54" x2="378" y2="{svg_height - 24}" stroke="#27272a" stroke-width="1" stroke-dasharray="4 4" />

  <!-- Clipped Portrait Area (Continuous Background Rain -> Initial Streaks -> ASCII Portrait) -->
  <g clip-path="url(#portraitClip)" xml:space="preserve">
{chr(10).join(bg_rain_elements)}
{chr(10).join(streak_svg_elements)}
{chr(10).join(col_svg_elements)}
  </g>

  <!-- Right-Side Info -->
{chr(10).join(info_svg_elements)}

  <!-- Color Palette Swatches + Blinking Prompt -->
  <g transform="translate(405, {base_info_y + len(info_lines) * 28 + 10})">
    <rect x="0" y="0" width="22" height="12" rx="3" fill="#09090d" stroke="#3f3f46" />
    <rect x="28" y="0" width="22" height="12" rx="3" fill="#22c55e" />
    <rect x="56" y="0" width="22" height="12" rx="3" fill="#a855f7" />
    <rect x="84" y="0" width="22" height="12" rx="3" fill="#c084fc" />
    <rect x="112" y="0" width="22" height="12" rx="3" fill="#facc15" />
    <rect x="140" y="0" width="22" height="12" rx="3" fill="#e4e4e7" />
    <text x="0" y="38" class="title-text" fill="#4ade80">$ ./ship_fast.sh --ai --web3</text>
    <rect x="218" y="27" width="8" height="14" class="cursor" />
  </g>
</svg>
'''

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(svg_code)

print(f"Generated {OUTPUT_PATH} ({COLS}x{row_count} ASCII grid with continuous Matrix rain)")