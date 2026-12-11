#!/usr/bin/env python3
"""Extrae as frases ainda por traduzir, por ficheiro de conteudo.

Mesma logica de cobertura do build-translations.py (dicionario + regra da
primeira linha). Escreve um JSON por ficheiro em tools/translations/_gaps/
com as frases EN sem tradução, ordenadas por ordem de primeira ocorrencia.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "tools" / "translations"
CONTENT = ROOT / "CodeQuest" / "Content"
OUT = SOURCES / "_gaps"

SKIP = {
    "id", "levelId", "slug", "icon", "accentColor", "language", "kind",
    "xpReward", "correctIndex", "hidden", "expectedOutput", "input",
    "code", "output", "starterCode", "referenceSolution",
}

CONTENT_FILES = [
    *sorted((CONTENT / "levels").glob("*.json")),
    CONTENT / "framework-exercises.json",
]


def load_strings(name: str) -> dict[str, str]:
    path = SOURCES / f"{name}.py"
    if not path.exists():
        return {}
    spec = importlib.util.spec_from_file_location(f"tr_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, "STRINGS", {})


def prose(obj) -> list[str]:
    found: list[str] = []

    def walk(value) -> None:
        if isinstance(value, str):
            found.append(value)
        elif isinstance(value, list):
            for item in value:
                walk(item)
        elif isinstance(value, dict):
            for key, item in value.items():
                if key not in SKIP:
                    walk(item)

    walk(obj)
    return found


def covered(text: str, table: dict[str, str]) -> bool:
    if text in table:
        return True
    newline = text.find("\n")
    return newline > 0 and newline < len(text) - 1 and text[:newline] in table


def main() -> int:
    merged: dict[str, str] = {}
    for path in sorted(SOURCES.glob("*_pt.py")):
        for english, portuguese in load_strings(path.stem).items():
            if english.strip():
                merged[english] = portuguese

    OUT.mkdir(exist_ok=True)
    for path in CONTENT_FILES:
        data = json.loads(path.read_text(encoding="utf-8"))
        unique = {t for t in prose(data) if any(c.isalpha() for c in t)}
        missing = [t for t in dict.fromkeys(prose(data))
                   if t in unique and not covered(t, merged)]
        out = OUT / f"{path.stem}_gaps.json"
        out.write_text(json.dumps(missing, ensure_ascii=False, indent=1),
                       encoding="utf-8")
        print(f"{path.name}: {len(missing)} por traduzir -> {out.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
