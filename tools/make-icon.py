"""Gera CodeQuest/Assets/app.ico (prompt de terminal em latão sobre escuro).

Uso:  python tools/make-icon.py

O ícone é desenhado a 256 px e reduzido pelo próprio escritor de ICO, para cada
tamanho pedido. Só corre quando o ícone precisa de mudar; o .ico é versionado.
"""

from __future__ import annotations

import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover
    sys.exit("Pillow em falta: pip install pillow")

BRASS = (227, 168, 87, 255)
INK = (20, 17, 11, 255)
SIZES = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]


def _font(px: int) -> ImageFont.FreeTypeFont:
    for name in ("consolab.ttf", "segoeuib.ttf", "arialbd.ttf"):
        path = Path(r"C:\Windows\Fonts") / name
        if path.exists():
            return ImageFont.truetype(str(path), px)
    return ImageFont.load_default()


def draw(size: int = 256) -> Image.Image:
    scale = 8  # desenhar grande e reduzir mantém as arestas limpas
    canvas = size * scale
    image = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    draw_ctx = ImageDraw.Draw(image)

    radius = int(canvas * 0.22)
    draw_ctx.rounded_rectangle([0, 0, canvas - 1, canvas - 1], radius=radius, fill=BRASS)

    font = _font(int(canvas * 0.52))
    chevron = ">"
    underscore = "_"

    box_c = draw_ctx.textbbox((0, 0), chevron, font=font)
    box_u = draw_ctx.textbbox((0, 0), underscore, font=font)
    gap = int(canvas * 0.02)
    total = (box_c[2] - box_c[0]) + gap + (box_u[2] - box_u[0])
    x = (canvas - total) / 2
    baseline_y = (canvas - (box_c[3] - box_c[1])) / 2 - box_c[1]

    draw_ctx.text((x, baseline_y), chevron, font=font, fill=INK)
    x += (box_c[2] - box_c[0]) + gap
    draw_ctx.text((x, baseline_y), underscore, font=font, fill=INK)

    return image.resize((size, size), Image.LANCZOS)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    target = root / "CodeQuest" / "Assets" / "app.ico"
    target.parent.mkdir(parents=True, exist_ok=True)

    master = draw(256)
    master.save(target, format="ICO", sizes=SIZES)
    print(f"escrito {target} ({target.stat().st_size} bytes, {len(SIZES)} tamanhos)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
