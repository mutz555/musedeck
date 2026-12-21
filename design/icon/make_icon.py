#!/usr/bin/env python3
"""Buat aset ikon MuseDeck.

Konsep: monogram "M"几何 geometric (amber, rounded joints) di atas
motif "deck" berupa tiga bar bertingkat yang menyempit — dibaca sebagai
tumpukan kartu/akun. Latar obsidian solid, tanpa glow.

Output:
  design/icon/musedeck-icon-1024.png        -> ikon legacy (bg + mark)
  design/icon/musedeck-foreground-1024.png  -> foreground adaptive (transparan)
  design/icon/musedeck-mark.svg            -> sumber vektor
"""
from pathlib import Path
from PIL import Image, ImageDraw

SIZE = 1024
INK = (14, 16, 19, 255)
INK_SOFT = (20, 23, 28, 255)
AMBER = (233, 162, 59, 255)
AMBER_MID = (183, 127, 42, 255)
AMBER_DIM = (129, 89, 30, 255)


def squircle(size, radius_ratio=0.225):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle(
        [0, 0, size - 1, size - 1], radius=int(size * radius_ratio), fill=INK
    )
    return img


def draw_m(draw, ox, oy, scale, color):
    """Monogram M: dua batang tegak + V dangkal, ujung & sambungan bulat."""
    def P(x, y):
        return (ox + x * scale, oy + y * scale)

    w = 92
    pts = [P(272, 556), P(272, 146), P(512, 322), P(752, 146), P(752, 556)]
    draw.line(pts, fill=color, width=int(w * scale), joint="curve")
    r = w * scale / 2
    for (x, y) in pts:
        draw.ellipse([x - r, y - r, x + r, y + r], fill=color)


def draw_deck(draw, ox, oy, scale):
    """Tiga bar bertingkat (tumpukan), dipusatkan di bawah monogram."""
    widths = (330, 238, 146)
    colors = (AMBER, AMBER_MID, AMBER_DIM)
    y = oy + 632 * scale
    for w, c in zip(widths, colors):
        h = 40 * scale
        x0 = ox + (512 - w / 2) * scale
        draw.rounded_rectangle([x0, y, x0 + w * scale, y + h], radius=h / 2, fill=c)
        y += 66 * scale


def build_legacy(path):
    img = squircle(SIZE)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([92, 92, SIZE - 92, SIZE - 92], radius=int(SIZE * 0.185), fill=INK_SOFT)
    draw_m(d, 0, 0, 1.0, AMBER)
    draw_deck(d, 0, 0, 1.0)
    img.save(path)


def build_foreground(path):
    """Foreground adaptive: mark di dalam safe zone tengah (±33%)."""
    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    scale = 0.60
    ox = (SIZE - 1024 * scale) / 2
    oy = (SIZE - 1024 * scale) / 2 - 1024 * scale * 0.03
    draw_m(d, ox, oy, scale, AMBER)
    draw_deck(d, ox, oy, scale)
    img.save(path)


def build_svg(path):
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <!-- MuseDeck: monogram M + motif deck bertingkat -->
  <g fill="none" stroke="#E9A23B" stroke-width="96" stroke-linecap="round" stroke-linejoin="round">
    <path d="M258 560V150l254 236 254-236v410"/>
  </g>
  <g>
    <rect x="300" y="632" width="330" height="40" rx="20" fill="#E9A23B"/>
    <rect x="300" y="698" width="238" height="40" rx="20" fill="#B77F2A"/>
    <rect x="300" y="764" width="146" height="40" rx="20" fill="#81591E"/>
  </g>
</svg>
"""
    Path(path).write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    base.mkdir(parents=True, exist_ok=True)
    build_legacy(base / "musedeck-icon-1024.png")
    build_foreground(base / "musedeck-foreground-1024.png")
    build_svg(base / "musedeck-mark.svg")
    print("icon assets written to", base)
