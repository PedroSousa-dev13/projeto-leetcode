"""Confere o conteudo portugues: perguntas repetidas e escolhas iguais na mesma pergunta."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
TABLE = json.loads((CONTENT / "pt.json").read_text(encoding="utf-8"))


def tr(text: str) -> str:
    if text in TABLE:
        return TABLE[text]
    newline = text.find("\n")
    if 0 < newline < len(text) - 1 and text[:newline] in TABLE:
        return TABLE[text[:newline]] + text[newline:]
    return text


problems: list[str] = []
for path in sorted((CONTENT / "levels").glob("*.json")):
    data = json.loads(path.read_text(encoding="utf-8"))
    for level in data["levels"]:
        seen: set[str] = set()
        for q in level["theory"]:
            prompt = tr(q["prompt"])
            if prompt in seen:
                problems.append(f"{path.stem} lvl{level['id']} prompt repetido: {prompt[:60]}")
            seen.add(prompt)
            choices = [tr(c) for c in q["choices"]]
            if len(set(choices)) != len(choices):
                problems.append(f"{path.stem} lvl{level['id']} escolhas iguais em {q['id']}: {choices}")

print(f"{len(problems)} problemas")
for p in problems[:20]:
    print("  " + p)
