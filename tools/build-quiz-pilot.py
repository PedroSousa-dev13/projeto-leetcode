#!/usr/bin/env python3
"""Cria o modulo piloto do formato "qual destas NAO e..." nas cinco linguagens.

As perguntas sao as mesmas em todas as linguagens (o conceito nao muda com a
sintaxe) e o modulo nao tem problemas: o piloto mede o **formato da pergunta**,
nao acrescenta tarefas de codigo.

As regras do `--selftest` e do `TheoryContentValidator` sao verificadas aqui
antes de escrever, para nao descobrir um erro so na corrida seguinte.

Uso:
    python tools/build-quiz-pilot.py --dry-run
    python tools/build-quiz-pilot.py
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
LANGS = ["python", "java", "csharp", "cpp", "rust", "php"]
PREFIX = {
    "python": "python",
    "java": "java",
    "csharp": "csharp",
    "cpp": "cpp",
    "rust": "ps",
    "php": "php",
}

sys.path.insert(0, str(Path(__file__).resolve().parent))

from quiz_pilot import MODULE, MODULE_2  # noqa: E402

# A expansão do formato é uma lista: cada entrada é um módulo completo de 30
# perguntas. Acrescentar um módulo novo é acrescentar uma entrada aqui.
MODULES = [MODULE, MODULE_2]

QUESTIONS = 30
XP_LEVEL = 140
XP_QUESTION = 15

TERSE = 12
FILLER = re.compile(r"\b(none|all|neither) of\b", re.IGNORECASE)
TRAILING_OPERATOR = re.compile(r"(?:%|\*\*|//|[-+*/]|=)\s*$")
TEMPLATE_TOKENS = {"_hidden", "reads a line of text typed by the user"}
NEGATION = re.compile(r"^\s*(no|not|never|nope)\b", re.IGNORECASE)
AFFIRMATION = re.compile(r"^\s*(yes|always|yep)\b", re.IGNORECASE)


def check(module: dict) -> list[str]:
    problems: list[str] = []
    theory = module["theory"]

    if len(theory) != QUESTIONS:
        problems.append(f"{len(theory)} questoes (esperado {QUESTIONS})")

    seen: set[str] = set()
    for index, (prompt, correct, distractors, explanation) in enumerate(theory):
        where = f"q{index + 1}"
        if prompt in seen:
            problems.append(f"{where}: enunciado repetido")
        seen.add(prompt)

        if not any(line.strip().endswith("?") for line in prompt.strip().split("\n")):
            problems.append(f"{where}: nenhuma linha termina em '?'")
        if TRAILING_OPERATOR.search(prompt.strip()):
            problems.append(f"{where}: enunciado acaba num operador")

        choices = [correct, *distractors]
        if len(choices) != 4:
            problems.append(f"{where}: {len(choices)} opcoes")
        if len(set(choices)) != len(choices):
            problems.append(f"{where}: opcoes repetidas")
        if any(FILLER.search(c) for c in choices):
            problems.append(f"{where}: opcao de enchimento")
        if any(not c.strip() for c in choices):
            problems.append(f"{where}: opcao vazia")
        if any(c.strip().lower() in TEMPLATE_TOKENS for c in choices if c != correct):
            problems.append(f"{where}: opcao de template")

        text = explanation.strip()
        if len(text) <= TERSE and text != correct.strip():
            problems.append(f"{where}: explicacao demasiado curta")
        if text != correct.strip() and correct.strip().startswith(text):
            problems.append(f"{where}: explicacao e a resposta truncada")
        if text.lower() in {c.strip().lower() for c in distractors}:
            problems.append(f"{where}: explicacao repete uma opcao errada")
        if (NEGATION.match(text) and AFFIRMATION.match(correct.strip())) or (
                AFFIRMATION.match(text) and NEGATION.match(correct.strip())):
            problems.append(f"{where}: explicacao contradiz a resposta")
        if re.fullmatch(r"-?\d+(\.\d+)?", text):
            problems.append(f"{where}: explicacao e um numero")

    return problems


def build_theory(module: dict, prefix: str, level_id: int) -> list[dict]:
    out = []
    for i, (prompt, correct, distractors, explanation) in enumerate(module["theory"]):
        position = i % 4  # as quatro posicoes tem de ser usadas
        choices = list(distractors)
        choices.insert(position, correct)
        out.append({
            "id": f"{prefix}-{level_id}-t{i + 1}",
            "prompt": prompt,
            "choices": choices,
            "correctIndex": position,
            "explanation": explanation,
            "xpReward": XP_QUESTION,
        })
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    for module in MODULES:
        issues = check(module)
        if issues:
            for issue in issues:
                print(f"ERRO  [{module['key']}] {issue}")
            raise SystemExit(f"{len(issues)} problema(s) de conteudo em "
                              f"{module['key']}; nada foi escrito")

    for lang in LANGS:
        path = CONTENT / "levels" / f"{lang}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        titles = {level["title"] for level in data["levels"]}

        for module in MODULES:
            if module["title"] in titles:
                print(f"SKIP  {lang}: '{module['title']}' ja existe")
                continue

            level_id = max(level["id"] for level in data["levels"]) + 1
            data["levels"].append({
                "id": level_id,
                "title": module["title"],
                "description": module["description"],
                "xpReward": XP_LEVEL,
                "problems": [],
                "theory": build_theory(module, PREFIX[lang], level_id),
            })
            titles.add(module["title"])
            print(f"OK    {lang}: nivel {level_id} '{module['title']}' com "
                  f"{len(module['theory'])} questoes")

        if not args.dry_run:
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\n{'PLANO' if args.dry_run else 'APLICADO'}")


if __name__ == "__main__":
    main()
