#!/usr/bin/env python3
"""Divide os gaps de traducao em lotes para autoracao paralela."""
from __future__ import annotations

import json
from pathlib import Path

GAPS = Path(__file__).resolve().parent / "translations" / "_gaps"
CHUNKS = GAPS / "chunks"
CHUNKS.mkdir(exist_ok=True)

SIZE = 300
manifest = []
for gaps_file in sorted(GAPS.glob("*_gaps.json")):
    stem = gaps_file.name.replace("_gaps.json", "")
    items = json.loads(gaps_file.read_text(encoding="utf-8"))
    for i in range(0, len(items), SIZE):
        part = i // SIZE + 1
        chunk = items[i:i + SIZE]
        name = f"{stem}_p{part}"
        (CHUNKS / f"{name}.json").write_text(
            json.dumps(chunk, ensure_ascii=False, indent=1), encoding="utf-8")
        manifest.append(f"{name}: {len(chunk)} frases")

print("\n".join(manifest))
print(f"\n{len(manifest)} lotes")
