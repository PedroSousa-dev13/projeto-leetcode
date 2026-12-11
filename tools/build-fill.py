#!/usr/bin/env python3
"""Gera um ficheiro STRINGS a partir de um lote de gaps + mapas de traducao.

Uso:
    python tools/build-fill.py <nome_do_lote> [mapa.json ...]

Para cada frase do lote, usa o valor do primeiro mapa que a contem; se nenhum
contiver, usa a propria frase (mapeamento identidade - codigo/saida literal).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAPS = ROOT / "tools" / "translations" / "_gaps"
CHUNKS = GAPS / "chunks"
MAPS = GAPS / "maps"
OUT = ROOT / "tools" / "translations" / "fill"


def main() -> int:
    if len(sys.argv) < 2:
        raise SystemExit("Uso: build-fill.py <lote> [mapa.json ...]")
    name = sys.argv[1]
    chunk = json.loads((CHUNKS / f"{name}.json").read_text(encoding="utf-8"))
    tables: list[dict[str, str]] = []
    for map_name in sys.argv[2:]:
        path = MAPS / f"{map_name}.json" if not map_name.endswith(".json") else Path(map_name)
        tables.append(json.loads(path.read_text(encoding="utf-8")))

    merged: dict[str, str] = {}
    for en in chunk:
        for table in tables:
            if en in table:
                merged[en] = table[en]
                break
        else:
            merged[en] = en

    OUT.mkdir(exist_ok=True)
    lines = [f'"""Traducoes autoradas para o lote {name} (geradas de chunks + mapas)."""',
             "", "STRINGS = {"]
    for en, pt in merged.items():
        lines.append(f"    {json.dumps(en, ensure_ascii=False)}: {json.dumps(pt, ensure_ascii=False)},")
    lines.append("}")
    (OUT / f"{name}_pt.py").write_text("\n".join(lines) + "\n", encoding="utf-8")
    translated = sum(1 for en, pt in merged.items() if en != pt)
    print(f"{name}: {len(merged)} entradas ({translated} traduzidas, {len(merged)-translated} identidade)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
