#!/usr/bin/env python3
"""Funde os lotes de traducao autorados (tools/translations/fill/*.py).

Regras:
* Chaves que ja existem na tabela actual (tools/translations/*_pt.py): so se
  aceitam se o valor for identico; diferencas sao reportadas e ignoradas.
* Chaves repetidas entre lotes: ganha a primeira (por ordem alfabetica de
  ficheiro); as variantes diferentes sao reportadas para revisao.
* O resultado fundido escreve-se em tools/translations/levels_b29_fill_pt.py
  e os ficheiros brutos movem-se para tools/translations/_gaps/fill_raw/.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "tools" / "translations"
FILL = SOURCES / "fill"
RAW = SOURCES / "_gaps" / "fill_raw"
OUT = SOURCES / "levels_b29_fill_pt.py"


def load(path: Path) -> dict[str, str]:
    spec = importlib.util.spec_from_file_location(f"tr_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    strings = getattr(module, "STRINGS", {})
    if not isinstance(strings, dict):
        raise SystemExit(f"{path.name}: STRINGS tem de ser um dicionario")
    return strings


def py_str(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def main() -> int:
    existing: dict[str, str] = {}
    for path in sorted(SOURCES.glob("*_pt.py")):
        if path.name == OUT.name:
            continue  # output da passagem anterior, nao e entrada
        for en, pt in load(path).items():
            if en.strip():
                existing[en] = pt

    # Mapas curados (autorados nesta sessao) ganham sempre aos lotes dos subagentes.
    preferred: dict[str, str] = {}
    for path in sorted((SOURCES / "_gaps" / "maps").glob("*.json")):
        preferred.update(json.loads(path.read_text(encoding="utf-8")))

    merged: dict[str, str] = {}
    conflicts: list[str] = []
    stale: list[str] = []
    total_raw = 0

    for path in sorted(FILL.glob("*_pt.py")):
        for en, pt in load(path).items():
            total_raw += 1
            if not en.strip():
                continue
            if en in preferred:
                pt = preferred[en]
            if en in existing:
                if existing[en] != pt:
                    stale.append(f"{en[:70]!r}: existente {existing[en][:40]!r} vs lote {pt[:40]!r}")
                continue
            if en in merged:
                if merged[en] != pt:
                    conflicts.append(f"{en[:70]!r}: '{merged[en][:40]}' vs '{pt[:40]}'")
                continue
            merged[en] = pt

    lines = ['"""Traducoes autoradas na sessao de 2026-12-11 (fill dos gaps ate 100%)."""',
             "", "STRINGS = {"]
    for en, pt in merged.items():
        lines.append(f"    {py_str(en)}: {py_str(pt)},")
    lines.append("}")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"lotes: {total_raw} entradas brutas -> {len(merged)} unicas")
    print(f"escrito {OUT.relative_to(ROOT)}")
    if stale:
        print(f"\n## {len(stale)} chave(s) ja traduzidas com valor diferente (ignoradas):")
        print("\n".join(stale[:20]))
    if conflicts:
        print(f"\n## {len(conflicts)} conflito(s) entre lotes (ganhou a 1.a ocorrencia):")
        print("\n".join(conflicts[:30]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
