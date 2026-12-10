"""Junta as traducoes de conteudo num dicionario unico e mede a cobertura.

    python tools/build-translations.py            # escreve Content/pt.json e mede
    python tools/build-translations.py --dry-run  # so mede

As traducoes vivem em tools/translations/<conjunto>_pt.py como STRINGS = {ingles: pt}.
O ingles continua a ser a fonte: um ficheiro de conteudo so e traduzido nas frases
que existam no dicionario, por isso a migracao avanca por blocos sem duplicar JSON.

Regra das primeiras linhas: se a frase inglesa e "pergunta + quebra de linha + codigo",
basta traduzir a pergunta (o codigo fica igual). O dicionario pode ter a primeira linha.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "tools" / "translations"
CONTENT = ROOT / "CodeQuest" / "Content"
OUT = CONTENT / "pt.json"

# Campos que nunca sao prosa: ids, codigo, saidas e metadados.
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
    strings = getattr(module, "STRINGS", {})
    if not isinstance(strings, dict):
        raise SystemExit(f"{path.name}: STRINGS tem de ser um dicionario")
    return strings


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
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    merged: dict[str, str] = {}
    for path in sorted(SOURCES.glob("*_pt.py")):
        for english, portuguese in load_strings(path.stem).items():
            if not english.strip():
                continue
            if english in merged and merged[english] != portuguese:
                raise SystemExit(f"traducao duplicada e diferente: {english[:60]!r}")
            merged[english] = portuguese

    if not args.dry_run:
        OUT.write_text(
            json.dumps(dict(sorted(merged.items())), indent=1, ensure_ascii=False) + "\n",
            encoding="utf-8")

    print(f"{len(merged)} frases traduzidas")
    if not args.dry_run:
        print(f"escrito {OUT.relative_to(ROOT)}")

    total_strings = 0
    total_covered = 0
    for path in CONTENT_FILES:
        data = json.loads(path.read_text(encoding="utf-8"))
        # Strings without letters ("42", "std::cout") need no translation.
        unique = {text for text in prose(data) if any(c.isalpha() for c in text)}
        hits = sum(1 for text in unique if covered(text, merged))
        total_strings += len(unique)
        total_covered += hits
        share = 100 * hits / len(unique) if unique else 100
        if hits < len(unique):
            print(f"  {path.name}: {hits}/{len(unique)} ({share:.0f}%)")
        else:
            print(f"  {path.name}: completo ({len(unique)} frases)")

    share = 100 * total_covered / total_strings if total_strings else 100
    print(f"cobertura de conteudo: {total_covered}/{total_strings} ({share:.1f}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
