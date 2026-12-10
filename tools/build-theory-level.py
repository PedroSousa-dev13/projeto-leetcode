#!/usr/bin/env python3
"""Cria niveis teoricos (30 questoes, zero problemas) nas cinco linguagens.

Existe para a Concorrencia: exercicios de threads ou async exigiriam um runtime
concorrente no judge, que a app offline nao tem. O LevelProgress ja trata o
caso - sem problemas, RequiredForQuiz e RequiredForCompletion sao 0 e o nivel
completa-se com o questionario.

Uso:
    python tools/build-theory-level.py --dry-run
    python tools/build-theory-level.py
    python tools/build-theory-level.py --only concurrency
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
LANGS = ["python", "java", "csharp", "cpp", "rust"]
PREFIX = {"python": "python", "java": "java", "csharp": "csharp", "cpp": "cpp", "rust": "ps"}

# regras do --selftest e do TheoryContentValidator, reutilizadas do gerador de DSA
_spec = importlib.util.spec_from_file_location("build_dsa_levels", ROOT / "tools" / "build-dsa-levels.py")
bdl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bdl)

from dsa_concurrency import LEVEL as CONCURRENCY  # noqa: E402

MODULES = [CONCURRENCY]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", help="so este modulo (chave: concurrency, ...)")
    args = ap.parse_args()

    selected = [m for m in MODULES if not args.only or m["key"] == args.only]
    if not selected:
        raise SystemExit(f"modulo desconhecido: {args.only}")

    issues: list[str] = []
    for module in selected:
        issues.extend(bdl.check_module(
            {"key": module["key"], "theory": module["theory"], "problems": []},
            expected_problems=0))
    if issues:
        for issue in issues:
            print(f"ERRO  {issue}")
        raise SystemExit(f"{len(issues)} problema(s) de conteudo; nada foi escrito")

    for lang in LANGS:
        path = CONTENT / "levels" / f"{lang}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        titles = {level["title"] for level in data["levels"]}
        next_id = max(level["id"] for level in data["levels"]) + 1

        for module in selected:
            if module["title"] in titles:
                print(f"SKIP  {lang}: '{module['title']}' ja existe")
                continue

            data["levels"].append({
                "id": next_id,
                "title": module["title"],
                "description": module["description"],
                "xpReward": bdl.XP_LEVEL,
                "problems": [],
                "theory": bdl.build_theory(PREFIX[lang], next_id, module["theory"]),
            })
            titles.add(module["title"])
            print(f"OK    {lang}: nivel {next_id} '{module['title']}' com "
                  f"0 problemas e {len(module['theory'])} questoes")
            next_id += 1

        if not args.dry_run:
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\n{'PLANO' if args.dry_run else 'APLICADO'}")


if __name__ == "__main__":
    main()