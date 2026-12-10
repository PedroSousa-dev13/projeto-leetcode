"""Mostra as frases de prosa de um nivel que ainda nao tem traducao.

    python tools/dump-level-strings.py 5           # nivel 5, todas as linguagens
    python tools/dump-level-strings.py 5 python    # so um ficheiro de lingua

Serve para escrever o bloco seguinte de tools/translations/levels_bNN_pt.py:
imprime cada frase inglesa uma vez, com os ids do nivel para contexto.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
LEVELS = CONTENT / "levels"

SKIP = {
    "id", "levelId", "slug", "icon", "accentColor", "language", "kind",
    "xpReward", "correctIndex", "hidden", "expectedOutput", "input",
    "code", "output", "starterCode", "referenceSolution", "testCases",
}


def covered(text: str, table: dict[str, str]) -> bool:
    if text in table:
        return True
    newline = text.find("\n")
    return newline > 0 and newline < len(text) - 1 and text[:newline] in table


def load_table() -> dict[str, str]:
    path = CONTENT / "pt.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def prose(obj, into: list[str]) -> None:
    if isinstance(obj, str):
        into.append(obj)
    elif isinstance(obj, list):
        for item in obj:
            prose(item, into)
    elif isinstance(obj, dict):
        for key, item in obj.items():
            if key not in SKIP:
                prose(item, into)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    level_id = int(sys.argv[1])
    only = sys.argv[2] if len(sys.argv) > 2 else None
    table = load_table()

    for path in sorted(LEVELS.glob("*.json")):
        if only and path.stem != only:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        level = next((l for l in data["levels"] if l["id"] == level_id), None)
        if level is None:
            print(f"# {path.stem}: sem nivel {level_id}")
            continue
        found: list[str] = []
        prose(level, found)
        unique = [t for t in dict.fromkeys(found) if any(c.isalpha() for c in t)]
        missing = [t for t in unique if not covered(t, table)]
        print(f"# ===== {path.stem}: {len(unique)} frases, {len(missing)} por traduzir")
        for text in missing:
            print(json.dumps(text, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
