"""Falha se um bloco de traducoes tiver chaves repetidas (Python esconde-as)."""

from __future__ import annotations

import ast
import sys
from pathlib import Path
from collections import Counter

for path in sys.argv[1:]:
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    keys: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Dict):
            for key in node.keys:
                if isinstance(key, ast.Constant) and isinstance(key.value, str):
                    keys.append(key.value)
    dupes = [k for k, n in Counter(keys).items() if n > 1]
    print(f"{path}: {len(keys)} chaves, {len(dupes)} repetidas")
    for d in dupes:
        print(f"   REPETIDA: {d[:80]!r}")
    if dupes:
        raise SystemExit(1)
