#!/usr/bin/env python3
"""Confere um nivel de PHP contra o equivalente de outra linguagem.

    python tools/check-php-level.py 1

Faz tres provas:
1. a solucao de referencia corre e da a expectativa guardada em todos os casos visiveis;
2. o codigo de partida falha (nao resolve o exercicio por acidente);
3. a saida e igual a da linguagem de comparacao, caso a caso.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content" / "levels"

def php_executable() -> str:
    import os
    import shutil

    override = os.environ.get("CODEQUEST_PHP")
    if override and Path(override).exists():
        return override
    found = shutil.which("php") or shutil.which("php.exe")
    if found:
        return found
    local = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"
    for folder in sorted(local.glob("PHP.PHP.*")) if local.exists() else []:
        exe = folder / "php.exe"
        if exe.exists():
            return str(exe)
    raise SystemExit("php.exe nao encontrado")


def run(code: str, stdin: str) -> str:
    """Corre o script num ficheiro main.php, como a app: o php le o script do ficheiro."""
    import subprocess
    import tempfile

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "main.php"
        path.write_text(code, encoding="utf-8")
        proc = subprocess.run([php_executable(), str(path)], input=stdin, capture_output=True,
                              text=True, encoding="utf-8", timeout=15)
    return proc.stdout if proc.returncode == 0 else None


def main() -> int:
    level_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    compare_with = sys.argv[2] if len(sys.argv) > 2 else "python"

    php = json.loads((CONTENT / "php.json").read_text(encoding="utf-8"))
    level = next((l for l in php["levels"] if l["id"] == level_id), None)
    if level is None:
        print(f"php.json nao tem o nivel {level_id}")
        return 2

    other = json.loads((CONTENT / f"{compare_with}.json").read_text(encoding="utf-8"))
    reference_level = next((l for l in other["levels"] if l["id"] == level_id), None)

    failures: list[str] = []
    for index, problem in enumerate(level["problems"]):
        reference = run(problem["referenceSolution"], "")
        if reference is None:
            failures.append(f"{problem['id']}: referencia falhou")

        # O --selftest recusa uma tarefa 'fix' cujo codigo de partida passe TODOS os
        # casos. Um caso isolado pode coincidir (a troca de etiquetas acerta nos
        # impares), por isso a prova e feita sobre o conjunto.
        starter_solves_everything = True
        for case in problem["testCases"]:
            stdin = case["input"]
            out = run(problem["referenceSolution"], stdin)
            starter = run(problem["starterCode"], stdin)
            if out is None:
                failures.append(f"{problem['id']}: referencia falhou no caso {stdin[:20]!r}")
                continue
            if not case.get("hidden") and out != case["expectedOutput"]:
                failures.append(f"{problem['id']}: referencia nao da a expectativa guardada")
            if starter != out:
                starter_solves_everything = False

        if starter_solves_everything:
            failures.append(f"{problem['id']}: o codigo de partida ja passa todos os casos")

        if reference_level is not None and index < len(reference_level["problems"]):
            sibling = reference_level["problems"][index]
            for php_case, other_case in zip(problem["testCases"], sibling["testCases"]):
                mine = run(problem["referenceSolution"], php_case["input"])
                theirs = other_case.get("expectedOutput")
                if theirs is None:
                    continue
                if mine != theirs:
                    failures.append(
                        f"{problem['id']}: saida diferente de {compare_with} em {php_case['input'][:20]!r}: "
                        f"{mine!r} vs {theirs!r}")

    print(f"nivel {level_id}: {len(level['problems'])} problemas, "
          f"{sum(len(p['testCases']) for p in level['problems'])} casos")
    for failure in failures[:20]:
        print("  FALHA " + failure)
    print("OK" if not failures else f"{len(failures)} falha(s)")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
