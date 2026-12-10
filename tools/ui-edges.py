"""Mede o eixo esquerdo do bloco de conteúdo em cada captura de ecrã.

Uso:
    python tools/ui-edges.py .ui-check

Detecta a borda direita da sidebar e, a partir dela, a primeira linha vertical
longa -- que é a borda esquerda do bloco de conteúdo. Compara as vistas entre si
e falha (exit 1) se a dispersão passar do limite.

Requer Pillow (`pip install pillow`).
"""

from __future__ import annotations

import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("Pillow em falta: pip install pillow")

# Vistas de página (mesma grelha). O ProblemView é uma superfície de trabalho e
# também partilha o eixo -- se divergir, é regressão.
VIEWS = [
    ("01-home", "Início"),
    ("02-learn-list", "Aprender"),
    ("03-learn-modules", "Módulos"),
    ("04-learn-detail", "Lição"),
    ("05-exercises-picker", "Exercícios"),
    ("06-exercises-python", "Níveis"),
    ("08-problem", "Problema"),
    ("09-quizzes", "Quizzes"),
    ("11-stats", "Estatísticas"),
    ("12-fw-home", "FW Início"),
    ("13-fw-learn", "FW Aprender"),
    ("14-fw-quizzes", "FW Quizzes"),
    ("15-fw-exercises", "FW Exercícios"),
    ("16-settings", "Definições"),
]

TOLERANCE_PX = 2


def _columns(image: Image.Image, y0: int, y1: int) -> list[int]:
    """Para cada coluna, em quantas linhas existe uma transição vertical forte.

    Uma borda de cartão cobre quase toda a altura útil; texto cobre poucas
    linhas. A contagem (e não o troço contínuo) é mais estável porque as bordas
    de 1 px são renderizadas com antialiasing em colunas vizinhas.
    """
    grey = image.convert("L")
    width, height = grey.size
    y0 = max(1, min(y0, height - 1))
    y1 = max(y0 + 1, min(y1, height - 1))
    pixels = grey.load()

    scores: list[int] = []
    for x in range(width):
        if x == 0:
            scores.append(0)
            continue
        count = 0
        for y in range(y0, y1):
            if abs(pixels[x, y] - pixels[x - 1, y]) >= 4:
                count += 1
        scores.append(count)
    return scores


def _first_long_line(scores: list[int], start: int, threshold: int) -> int | None:
    for x in range(start, len(scores)):
        if scores[x] < threshold:
            continue
        # recuar ao início do grupo: a borda ocupa 1-3 colunas por antialiasing
        left = x
        while left - 1 >= start and scores[left - 1] >= threshold * 0.6:
            left -= 1
        return left
    return None


def content_edge(path: Path) -> int | None:
    with Image.open(path) as image:
        width, height = image.size
        # banda onde o conteúdo vive: o cabeçalho ocupa o topo e o fundo costuma
        # estar vazio. Em janelas altas os cartões ficam curtos em percentagem,
        # por isso o limite é max(60 px, 25% da banda) e não uma fracção da altura.
        y0, y1 = int(height * 0.10), int(height * 0.75)
        band = y1 - y0
        scores = _columns(image, y0, y1)
        threshold = max(60, int(band * 0.25))

        # a sidebar ocupa 232 DIP; em 100-125% de DPI fica em 232-290 px, por isso
        # a busca do conteúdo começa depois de 300 px. (Não se detecta a borda da
        # sidebar: em algumas vistas ela não contrasta com o fundo.)
        edge = _first_long_line(scores, 300, threshold)
        # uma "borda" colada ao bordo direito é a barra de scroll, não o conteúdo
        if edge is None or edge > width * 0.9:
            return None
        return edge


def main(argv: list[str]) -> int:
    folder = Path(argv[1] if len(argv) > 1 else ".ui-check")
    if not folder.is_dir():
        sys.exit(f"pasta não encontrada: {folder}")

    rows: list[tuple[str, str, int]] = []
    missing: list[str] = []
    for slug, label in VIEWS:
        path = folder / f"{slug}.png"
        if not path.exists():
            # uma captura em falta esconde uma vista que não abriu: o ficheiro
            # antigo (se existir) mediria bem e a regressão passaria.
            missing.append(label)
            print(f"  {label:<14} (sem captura)")
            continue
        edge = content_edge(path)
        if edge is None:
            print(f"  {label:<14} (sem borda detectável)")
            continue
        rows.append((label, slug, edge))

    if missing:
        print()
        print(f"FALHOU: sem captura para {len(missing)} vista(s): {', '.join(missing)}")
        return 1

    if len(rows) < 3:
        sys.exit("capturas insuficientes para medir a dispersão")

    base = min(edge for _, _, edge in rows)
    print()
    print(f"{'vista':<14} {'px':>5}  desvio")
    print("-" * 28)
    for label, _, edge in rows:
        print(f"{label:<14} {edge:>5}  {edge - base:+d}")

    spread = max(edge for _, _, edge in rows) - base
    print("-" * 28)
    print(f"dispersão: {spread} px (limite {TOLERANCE_PX})")

    if spread > TOLERANCE_PX:
        print("FALHOU: o eixo esquerdo varia entre vistas.")
        return 1
    print("OK: eixo estável.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
