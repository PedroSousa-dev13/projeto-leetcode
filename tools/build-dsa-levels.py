#!/usr/bin/env python3
"""Cria os sete modulos de Estruturas de Dados & Algoritmos (1.1) nas cinco linguagens.

Cada modulo e **autonomo e completo**: 30 questoes de teoria (exigencia do
`--selftest`) e 3 problemas com solucao de referencia em todas as linguagens.
Nao toca em nada do que ja existe: os modulos entram sempre a seguir ao ultimo
nivel de cada linguagem, com ids novos.

As questoes sao as mesmas em todas as linguagens (o conceito nao muda com a
sintaxe); os problemas tem codigo por linguagem. As posicoes da resposta certa
sao distribuidas 0,1,2,3,... porque o `--selftest` exige que as quatro posicoes
sejam usadas em cada modulo.

As regras do `--selftest` e do `TheoryContentValidator` sao verificadas aqui
**antes** de escrever, para nao descobrir um erro so na corrida seguinte:

- enunciado com uma linha a terminar em '?' e sem acabar num operador;
- quatro opcoes distintas, sem "none/all/neither of";
- explicacao com mais de 12 caracteres e que nao seja um prefixo da resposta;
- exatamente 30 questoes e 3 problemas.

Uso:
    python tools/build-dsa-levels.py --dry-run
    python tools/build-dsa-levels.py
    python tools/build-dsa-levels.py --only stacks
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
LANGS = ["python", "java", "csharp", "cpp", "rust"]
PREFIX = {"python": "python", "java": "java", "csharp": "csharp", "cpp": "cpp", "rust": "ps"}

sys.path.insert(0, str(Path(__file__).resolve().parent))

from dsa_stacks import MODULE as STACKS          # noqa: E402
from dsa_queues import MODULE as QUEUES          # noqa: E402
from dsa_trees import MODULE as TREES            # noqa: E402
from dsa_graphs import MODULE as GRAPHS          # noqa: E402
from dsa_heaps import MODULE as HEAPS            # noqa: E402
from dsa_traversal import MODULE as TRAVERSAL    # noqa: E402
from dsa_dp import MODULE as DP                  # noqa: E402
from dsa_io import MODULE as IO                  # noqa: E402
from dsa_idioms import MODULE as IDIOMS          # noqa: E402
from dsa_interview import MODULE as INTERVIEW    # noqa: E402
from dsa_greedy import MODULE as GREEDY          # noqa: E402

MODULES = [STACKS, QUEUES, TREES, GRAPHS, HEAPS, TRAVERSAL, DP, IO, IDIOMS, INTERVIEW, GREEDY]

QUESTIONS_PER_MODULE = 30
PROBLEMS_PER_MODULE = 3
XP_LEVEL = 140
XP_QUESTION = 15
XP_PROBLEM = 30

TERSE = 12
FILLER = re.compile(r"\b(none|all|neither) of\b", re.IGNORECASE)
TRAILING_OPERATOR = re.compile(r"(?:%|\*\*|//|[-+*/]|=)\s*$")


def run_python(code: str, stdin: str) -> str | None:
    try:
        proc = subprocess.run([sys.executable, "-c", code], input=stdin,
                              capture_output=True, text=True, timeout=10)
    except subprocess.TimeoutExpired:
        return None
    return proc.stdout if proc.returncode == 0 else None


def check_module(module: dict, expected_problems: int = PROBLEMS_PER_MODULE) -> list[str]:
    """Aplica as regras do --selftest e do TheoryContentValidator antes de escrever."""
    problems: list[str] = []
    theory = module["theory"]

    if len(theory) != QUESTIONS_PER_MODULE:
        problems.append(f"{module['key']}: {len(theory)} questoes (esperado {QUESTIONS_PER_MODULE})")
    if len(module["problems"]) != expected_problems:
        problems.append(f"{module['key']}: {len(module['problems'])} problemas (esperado {expected_problems})")

    seen: set[str] = set()
    for index, (prompt, correct, distractors, explanation) in enumerate(theory):
        where = f"{module['key']} q{index + 1}"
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
        if len({c for c in choices}) != len(choices):
            problems.append(f"{where}: opcoes repetidas")
        if any(FILLER.search(c) for c in choices):
            problems.append(f"{where}: opcao de enchimento")
        if any(not c.strip() for c in choices):
            problems.append(f"{where}: opcao vazia")

        if len(explanation.strip()) <= TERSE and explanation.strip() != correct.strip():
            problems.append(f"{where}: explicacao demasiado curta")
        if explanation.strip() != correct.strip() and correct.strip().startswith(explanation.strip()):
            problems.append(f"{where}: explicacao e a resposta truncada")
        if explanation.strip() in {c.strip() for c in distractors}:
            problems.append(f"{where}: explicacao repete uma opcao errada")
        if re.fullmatch(r"-?\d+(\.\d+)?", explanation.strip()):
            problems.append(f"{where}: explicacao e um numero")

    for problem in module["problems"]:
        for lang in LANGS:
            if not problem["starter"].get(lang):
                problems.append(f"{module['key']} {problem['title']}: starter em falta ({lang})")
            if not problem["reference"].get(lang):
                problems.append(f"{module['key']} {problem['title']}: referencia em falta ({lang})")
        if len(problem["inputs"]) < 3:
            problems.append(f"{module['key']} {problem['title']}: poucos casos")

    return problems


def build_theory(prefix: str, level_id: int, theory: list) -> list[dict]:
    out = []
    for i, (prompt, correct, distractors, explanation) in enumerate(theory):
        position = i % 4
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


def build_problems(lang: str, prefix: str, level_id: int, problems: list) -> list[dict]:
    out = []
    for index, spec in enumerate(problems):
        cases = []
        for stdin in spec["inputs"]:
            expected = run_python(spec["reference"]["python"], stdin)
            if expected is None:
                raise SystemExit(f"referencia python falhou: {spec['title']} {stdin!r}")
            cases.append({"input": stdin, "expectedOutput": expected})

        # o maior caso fica oculto: a expectativa e derivada em execucao
        cases[-1] = {"input": spec["inputs"][-1], "hidden": True}

        out.append({
            "id": f"{prefix}-{level_id}-{index + 1}",
            "title": spec["title"],
            "description": spec["description"],
            "starterCode": spec["starter"][lang],
            "xpReward": XP_PROBLEM,
            "testCases": cases,
            "hints": spec["hints"],
            "referenceSolution": spec["reference"][lang],
        })
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", help="so este modulo (chave: stacks, queues, ...)")
    args = ap.parse_args()

    selected = [m for m in MODULES if not args.only or m["key"] == args.only]
    if not selected:
        raise SystemExit(f"modulo desconhecido: {args.only}")

    problems = [issue for module in selected for issue in check_module(module)]
    if problems:
        for issue in problems:
            print(f"ERRO  {issue}")
        raise SystemExit(f"{len(problems)} problema(s) de conteudo; nada foi escrito")

    for lang in LANGS:
        path = CONTENT / "levels" / f"{lang}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        titles = {level["title"] for level in data["levels"]}
        next_id = max(level["id"] for level in data["levels"]) + 1

        for module in selected:
            if module["title"] in titles:
                print(f"SKIP  {lang}: '{module['title']}' ja existe")
                continue

            level_id = next_id
            next_id += 1

            data["levels"].append({
                "id": level_id,
                "title": module["title"],
                "description": module["description"],
                "xpReward": XP_LEVEL,
                "problems": build_problems(lang, PREFIX[lang], level_id, module["problems"]),
                "theory": build_theory(PREFIX[lang], level_id, module["theory"]),
            })
            titles.add(module["title"])
            print(f"OK    {lang}: nivel {level_id} '{module['title']}' com "
                  f"{len(module['problems'])} problemas e {len(module['theory'])} questoes")

        if not args.dry_run:
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\n{'PLANO' if args.dry_run else 'APLICADO'}")


if __name__ == "__main__":
    main()
