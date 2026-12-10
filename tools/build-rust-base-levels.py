#!/usr/bin/env python3
"""Insere os oito modulos base em falta no catalogo Rust e renumera o resto.

O Rust nasceu depois das outras linguagens e nunca recebeu os modulos 5-12:
Strings, Lists & Arrays, Functions & Scope, Maps & Sets, Recursion,
Sorting & Searching, Classes & Objects e Errors & Exceptions.

A estrategia e a **A** decidida em 2026-12-10: inserir como niveis 5-12 e
deslocar os niveis antigos 5..N para 13..N+8, reescrevendo os ids dos problemas
(`ps-N-x` -> `ps-(N+8)-x`) e das questoes (`ps-N-tK`). Os niveis 1-4 nao mudam.

Uso:
    python tools/build-rust-base-levels.py --dry-run
    python tools/build-rust-base-levels.py --apply
    python tools/build-rust-base-levels.py --apply --verify-rust
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
RUST = CONTENT / "levels" / "rust.json"
PYTHON = CONTENT / "levels" / "python.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rust_base_content import MODULES  # noqa: E402

QUESTIONS = 30
PROBLEMS = 3
FILLER = re.compile(r"\b(none|all|neither) of\b", re.IGNORECASE)
TRAILING_OPERATOR = re.compile(r"(?:%|\*\*|//|[-+*/]|=)\s*$")
TERSE = 12
DELTA = 8
LEVEL_XP = {5: 250, 6: 300, 7: 70, 8: 80, 9: 90, 10: 100, 11: 110, 12: 120}
PROBLEM_XP = {5: 40, 6: 50}


def validate(module: dict) -> list[str]:
    issues: list[str] = []
    key = module["key"]
    theory = module["theory"]
    if len(theory) != QUESTIONS:
        issues.append(f"{key}: {len(theory)} questoes (esperado {QUESTIONS})")
    if len(module["problems"]) != PROBLEMS:
        issues.append(f"{key}: {len(module['problems'])} problemas (esperado {PROBLEMS})")

    seen: set[str] = set()
    positions: set[int] = set()
    for index, q in enumerate(theory):
        where = f"{key} q{index + 1}"
        prompt = q["prompt"]
        if prompt in seen:
            issues.append(f"{where}: enunciado repetido")
        seen.add(prompt)
        if not any(line.strip().endswith("?") for line in prompt.strip().split("\n")):
            issues.append(f"{where}: nenhuma linha termina em '?'")
        if TRAILING_OPERATOR.search(prompt.strip()):
            issues.append(f"{where}: enunciado acaba num operador")
        choices = q["choices"]
        if len(choices) != 4:
            issues.append(f"{where}: {len(choices)} opcoes")
        if len(set(choices)) != 4:
            issues.append(f"{where}: opcoes repetidas")
        if any(FILLER.search(c) for c in choices):
            issues.append(f"{where}: opcao de enchimento")
        if any(not c.strip() for c in choices):
            issues.append(f"{where}: opcao vazia")
        correct = q["correctIndex"]
        if not 0 <= correct <= 3:
            issues.append(f"{where}: correctIndex {correct}")
        else:
            positions.add(correct)
            answer = choices[correct].strip()
            explanation = q["explanation"].strip()
            if len(explanation) <= TERSE and explanation != answer:
                issues.append(f"{where}: explicacao demasiado curta")
            if explanation != answer and answer.startswith(explanation):
                issues.append(f"{where}: explicacao e a resposta truncada")
            if explanation in {c.strip() for i, c in enumerate(choices) if i != correct}:
                issues.append(f"{where}: explicacao repete uma opcao errada")
            if re.fullmatch(r"-?\d+(\.\d+)?", explanation):
                issues.append(f"{where}: explicacao e um numero")
    if positions != {0, 1, 2, 3}:
        issues.append(f"{key}: posicoes usadas {sorted(positions)} (esperado 0,1,2,3)")

    for problem in module["problems"]:
        if not problem.get("solution") or not problem.get("starter"):
            issues.append(f"{key} {problem['title']}: codigo em falta")
        if len(problem.get("hints") or []) < 2:
            issues.append(f"{key} {problem['title']}: poucas pistas")
    return issues


def build_theory(level_id: int, theory: list[dict]) -> list[dict]:
    out = []
    for i, q in enumerate(theory):
        choices = list(q["choices"])
        correct = q["correctIndex"]
        answer = choices.pop(correct)
        position = i % 4  # distribui as quatro posicoes em cada modulo
        choices.insert(position, answer)
        out.append({
            "id": f"rust-{level_id}-t{i + 1}",
            "prompt": q["prompt"],
            "choices": choices,
            "correctIndex": position,
            "explanation": q["explanation"],
            "xpReward": 15,
        })
    return out


def build_problems(level_id: int, problems: list[dict], python_by_title: dict) -> list[dict]:
    out = []
    for index, spec in enumerate(problems, start=1):
        donor = python_by_title.get(spec["title"])
        if donor is None:
            raise SystemExit(f"problema sem par no catalogo Python: {spec['title']}")
        out.append({
            "id": f"ps-{level_id}-{index}",
            "title": spec["title"],
            "description": spec.get("description") or donor["description"],
            "starterCode": spec["starter"],
            "xpReward": PROBLEM_XP.get(level_id, 20),
            "testCases": donor["testCases"],
            "hints": spec["hints"],
            "referenceSolution": spec["solution"],
        })
    return out


def rewrite_prefix(identifier: str, old_id: int, new_id: int) -> str:
    prefix = f"ps-{old_id}-"
    if identifier.startswith(prefix):
        return f"ps-{new_id}-" + identifier[len(prefix):]
    return identifier


def renumber(level: dict) -> dict:
    old_id = level["id"]
    new_id = old_id + DELTA
    level["id"] = new_id
    for problem in level["problems"]:
        problem["id"] = rewrite_prefix(problem["id"], old_id, new_id)
    for question in level["theory"]:
        question["id"] = rewrite_prefix(question["id"], old_id, new_id)
    return level


def run_rust(solution: str, stdin: str) -> tuple[bool, str]:
    with tempfile.TemporaryDirectory(prefix="rust-module-") as tmp:
        source = Path(tmp) / "main.rs"
        binary = Path(tmp) / ("main.exe" if sys.platform == "win32" else "main")
        source.write_text(solution, encoding="utf-8")
        compiled = subprocess.run(
            ["rustc", "--edition", "2021", "-O", "-o", str(binary), str(source)],
            capture_output=True, text=True, timeout=120)
        if compiled.returncode != 0:
            return False, compiled.stderr.strip().splitlines()[0] if compiled.stderr else "rustc falhou"
        executed = subprocess.run([str(binary)], input=stdin, capture_output=True,
                                  text=True, timeout=10)
        if executed.returncode != 0:
            return False, f"exit {executed.returncode}: {executed.stderr.strip()[:120]}"
        return True, executed.stdout


def run_python(code: str, stdin: str) -> str:
    executed = subprocess.run([sys.executable, "-c", code], input=stdin,
                              capture_output=True, text=True, timeout=20)
    if executed.returncode != 0:
        raise SystemExit(f"referencia Python falhou para entrada {stdin[:40]!r}")
    return executed.stdout


def verify_rust(modules: list[dict], python_by_title: dict) -> list[str]:
    issues: list[str] = []
    for module in modules:
        for spec in module["problems"]:
            donor = python_by_title[spec["title"]]
            for case in donor["testCases"]:
                stdin = case["input"]
                expected = case["expectedOutput"] if "expectedOutput" in case \
                    else run_python(donor["referenceSolution"], stdin)
                ok, output = run_rust(spec["solution"], stdin)
                if not ok:
                    issues.append(f"{spec['title']}: {output}")
                    break
                if output != expected:
                    issues.append(
                        f"{spec['title']}: saida {output!r} != esperado {expected!r}")
                    break
    return issues


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="escreve rust.json")
    parser.add_argument("--dry-run", action="store_true", help="nao escreve (por omissao)")
    parser.add_argument("--verify-rust", action="store_true", help="compila e corre as solucoes")
    args = parser.parse_args()

    issues: list[str] = []
    for module in MODULES:
        issues.extend(validate(module))
    if issues:
        for issue in issues:
            print(f"ERRO  {issue}")
        raise SystemExit(f"{len(issues)} problema(s) de conteudo; nada foi escrito")

    data = json.loads(RUST.read_text(encoding="utf-8"))
    python = json.loads(PYTHON.read_text(encoding="utf-8"))
    python_by_title = {p["title"]: p for level in python["levels"] for p in level["problems"]}

    titles = {level["title"] for level in data["levels"]}
    new_modules = [m for m in MODULES if m["title"] not in titles]
    if len(new_modules) != len(MODULES):
        raise SystemExit("os oito modulos ja existem; nada a fazer")

    if args.verify_rust:
        rust_issues = verify_rust(MODULES, python_by_title)
        if rust_issues:
            for issue in rust_issues:
                print(f"ERRO  {issue}")
            raise SystemExit(f"{len(rust_issues)} solucao(oes) Rust falharam")
        print("OK    as 24 solucoes Rust passam os casos (incluindo os ocultos)")

    # Desloca primeiro os niveis antigos (de baixo para cima) e so depois insere.
    shifted = [renumber(level) for level in data["levels"] if level["id"] >= 5]
    head = [level for level in data["levels"] if level["id"] < 5]

    inserted = []
    for offset, module in enumerate(MODULES):
        level_id = 5 + offset
        inserted.append({
            "id": level_id,
            "title": module["title"],
            "description": module["description"],
            "xpReward": LEVEL_XP[level_id],
            "problems": build_problems(level_id, module["problems"], python_by_title),
            "theory": build_theory(level_id, module["theory"]),
        })

    data["levels"] = head + inserted + shifted
    if [level["id"] for level in data["levels"]] != list(range(1, len(data["levels"]) + 1)):
        raise SystemExit("ids dos niveis nao ficaram sequenciais")

    total_problems = sum(len(level["problems"]) for level in data["levels"])
    total_theory = sum(len(level["theory"]) for level in data["levels"])
    print(f"PLANO: {len(data['levels'])} niveis, {total_problems} problemas, "
          f"{total_theory} questoes")

    if not args.apply:
        print("DRY-RUN: nada foi escrito (usar --apply)")
        return

    RUST.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"OK    escrito {RUST}")


if __name__ == "__main__":
    main()
