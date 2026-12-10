#!/usr/bin/env python3
"""Reescreve os modulos de Content/frameworks.json no formato de seis blocos (FW-2)
e cresce cada track para 5-6 modulos (FW-3).

A fonte da verdade do conteudo sao os ficheiros tools/framework_content/<id>.py
(um por track). Este gerador valida tudo antes de escrever e recusa-se a escrever
se algo falhar - e o mesmo principio de tools/build-dsa-levels.py.

Formato do ficheiro de track (MODULES apenas; a metadata vem do JSON atual):

    MODULES = [
        {
            "title": "Request to response",
            "description": "...",
            "reading": ["paragrafo 1", "paragrafo 2"],
            "why": "texto >= 80 caracteres",
            "use_cases": [("Titulo", "texto"), ...],            # >= 2
            "sections": [("Titulo", "texto", "codigo", "saida"), ...],  # >= 2
            "mistakes": [("erro", "porque", "correcao"), ...],  # >= 2
            "challenge": ("titulo", "enunciado", "dica", "resposta esperada"),
            "key_points": ["...", "...", "..."],                # >= 3
            "questions": [
                ("pergunta?", "certa", ["d1", "d2", "d3"], "explicacao", 0),
                # 20 no total; todas as posicoes 0-3 usadas
            ],
        },
    ]

Uso:
    python tools/build-framework-modules.py --dry-run
    python tools/build-framework-modules.py
    python tools/build-framework-modules.py --only django
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content" / "frameworks.json"
SPECS = ROOT / "tools" / "framework_content"

QUESTIONS_PER_MODULE = 20
AUTHORED_QUESTIONS = 8
MIN_MODULES = 5
MAX_MODULES = 6
MIN_WHY = 80
MIN_EXPLANATION = 40
MIN_KEY_POINTS = 3
MIN_USE_CASES = 2
MIN_SECTIONS = 2
MIN_MISTAKES = 2

GENERIC_CHOICES = {
    "an error",
    "nothing",
    "none of these",
    "none of the above",
    "all of the above",
    "a mistake",
    "it depends",
}


def load_module_file(track_id: str) -> list:
    path = SPECS / f"{track_id}.py"
    if not path.exists():
        raise SystemExit(f"{track_id}: falta o ficheiro {path.relative_to(ROOT)}")
    spec = importlib.util.spec_from_file_location(f"fw_{track_id}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    modules = getattr(module, "MODULES", None)
    if not isinstance(modules, list) or not modules:
        raise SystemExit(f"{track_id}: MODULES em falta ou vazio")
    return modules


def validate(track_id: str, modules: list) -> list[str]:
    problems: list[str] = []

    if not MIN_MODULES <= len(modules) <= MAX_MODULES:
        problems.append(f"{track_id}: {len(modules)} modulos (esperado {MIN_MODULES}-{MAX_MODULES})")

    for index, module in enumerate(modules, start=1):
        key = f"{track_id}-m{index}"
        title = module.get("title", "")
        if not title:
            problems.append(f"{key}: titulo vazio")

        description = module.get("description", "")
        if len(description) < 30:
            problems.append(f"{key}: descricao curta")

        reading = module.get("reading", [])
        if not 2 <= len(reading) <= 4:
            problems.append(f"{key}: {len(reading)} paragrafos de introducao (esperado 2-4)")
        if any(not line.strip() for line in reading):
            problems.append(f"{key}: paragrafo de introducao vazio")

        why = module.get("why", "")
        if len(why) < MIN_WHY:
            problems.append(f"{key}: why com {len(why)} caracteres (minimo {MIN_WHY})")

        use_cases = module.get("use_cases", [])
        if len(use_cases) < MIN_USE_CASES:
            problems.append(f"{key}: {len(use_cases)} casos de uso (minimo {MIN_USE_CASES})")
        for use_case in use_cases:
            if len(use_case) != 2 or not all(str(part).strip() for part in use_case):
                problems.append(f"{key}: caso de uso incompleto")

        sections = module.get("sections", [])
        if len(sections) < MIN_SECTIONS:
            problems.append(f"{key}: {len(sections)} secoes (minimo {MIN_SECTIONS})")
        for section in sections:
            if len(section) != 4:
                problems.append(f"{key}: secao sem (titulo, texto, codigo, saida)")
                continue
            if not str(section[0]).strip() or not str(section[1]).strip():
                problems.append(f"{key}: secao sem titulo/texto")
            if len(str(section[2]).strip()) < 10:
                problems.append(f"{key}: exemplo de codigo vazio")
            if not str(section[3]).strip():
                problems.append(f"{key}: exemplo sem saida")

        mistakes = module.get("mistakes", [])
        if len(mistakes) < MIN_MISTAKES:
            problems.append(f"{key}: {len(mistakes)} erros comuns (minimo {MIN_MISTAKES})")
        for mistake in mistakes:
            if len(mistake) != 3 or not all(str(part).strip() for part in mistake):
                problems.append(f"{key}: erro comum incompleto")

        challenge = module.get("challenge")
        if not isinstance(challenge, tuple) or len(challenge) != 4:
            problems.append(f"{key}: desafio em falta (titulo, enunciado, dica, esperado)")
        elif not all(str(part).strip() for part in challenge):
            problems.append(f"{key}: desafio incompleto")

        key_points = module.get("key_points", [])
        if len(key_points) < MIN_KEY_POINTS:
            problems.append(f"{key}: {len(key_points)} pontos-chave (minimo {MIN_KEY_POINTS})")
        if any(not str(point).strip() for point in key_points):
            problems.append(f"{key}: ponto-chave vazio")

        questions = module.get("questions", [])
        if len(questions) != QUESTIONS_PER_MODULE:
            problems.append(f"{key}: {len(questions)} perguntas (esperado {QUESTIONS_PER_MODULE})")

        positions: set[int] = set()
        for q_index, question in enumerate(questions):
            q_key = f"{key}-q{q_index + 1}"
            if len(question) != 5:
                problems.append(f"{q_key}: formato (pergunta, certa, distratores, explicacao, posicao)")
                continue
            prompt, correct, distractors, explanation, position = question
            if "?" not in str(prompt):
                problems.append(f"{q_key}: a pergunta nao tem '?'")
            if not str(correct).strip():
                problems.append(f"{q_key}: resposta certa vazia")
            if len(distractors) != 3 or any(not str(d).strip() for d in distractors):
                problems.append(f"{q_key}: precisa de 3 distratores preenchidos")
            choices = [str(correct), *map(str, distractors)]
            if len({choice.strip().lower() for choice in choices}) != 4:
                problems.append(f"{q_key}: opcoes repetidas")
            for choice in choices:
                if choice.strip().lower() in GENERIC_CHOICES:
                    problems.append(f"{q_key}: distrator generico '{choice}'")
            if not isinstance(position, int) or not 0 <= position <= 3:
                problems.append(f"{q_key}: posicao invalida {position!r}")
            else:
                positions.add(position)
            if len(str(explanation)) < MIN_EXPLANATION:
                problems.append(f"{q_key}: explicacao curta ({len(str(explanation))} caracteres)")

        if len(positions) != 4:
            problems.append(f"{key}: posicoes da resposta usadas {sorted(positions)} (esperado 0-3)")

    return problems


def derive_questions(modules: list, index: int) -> list:
    """As 12 perguntas de recapitulacao de um modulo, tiradas da propria licao.

    O quiz passou a 20 perguntas por modulo: as 8 autoradas continuam a ser o
    nucleo tecnico e estas 12 fecham o resto da licao (introducao, porque,
    exemplos, erros, casos de uso, desafio e pontos-chave). Os distratores sao
    sempre itens reais dos outros modulos do mesmo track, nunca opcoes genericas.
    """
    module = modules[index]
    others = [m for i, m in enumerate(modules) if i != index]

    def text(value) -> str:
        return str(value).strip()

    def pick(pool: list[str], correct: str) -> list[str]:
        chosen: list[str] = []
        seen = {correct.casefold()}
        for item in pool:
            value = text(item)
            if not value or value.casefold() in seen:
                continue
            seen.add(value.casefold())
            chosen.append(value)
            if len(chosen) == 3:
                return chosen
        raise SystemExit(f"derivadas: poucos distratores para '{correct[:40]}'")

    def pool(field: str, part=None) -> list[str]:
        items: list[str] = []
        for other in others:
            for entry in other.get(field, []):
                if part is None:
                    items.append(entry)
                else:
                    try:
                        items.append(entry[part])
                    except (IndexError, KeyError, TypeError):
                        continue
        return items

    derived: list[tuple] = []

    # 3 — a introducao da licao
    reading_prompts = [
        "Which of these sentences belongs to this module's introduction?",
        "Which statement is part of the module's background reading?",
        "Which sentence is quoted in the reading of this module?",
    ]
    reading_pool = pool("reading")
    for prompt, paragraph in zip(reading_prompts, module.get("reading", [])):
        correct = text(paragraph)
        derived.append((prompt, correct, pick(reading_pool, correct),
                        f"The module's introduction states it: {correct}", 0))

    # 1 — porque e que o modulo importa
    why = text(module.get("why", ""))
    derived.append((
        "Why does this module matter, according to the lesson?",
        why, pick(pool("why"), why),
        f"This module's stated purpose: {why}", 0))

    # 2 — os exemplos com codigo
    output_pool = pool("sections", 3)
    for title, _text_, _code, output in module.get("sections", []):
        correct = text(output)
        derived.append((
            f"What does the module's \"{text(title)}\" example show?",
            correct, pick(output_pool, correct),
            f"The \"{text(title)}\" example produces: {correct}", 0))

    # 2 — os erros comuns e a consequencia
    why_pool = pool("mistakes", 1)
    for mistake, consequence, fix in module.get("mistakes", []):
        correct = text(consequence)
        derived.append((
            f"The module warns against this mistake: \"{text(mistake)}\". What goes wrong?",
            correct, pick(why_pool, correct),
            f"{correct} The fix the module gives: {text(fix)}", 0))

    # 2 — os casos de uso
    use_case_pool = pool("use_cases", 1)
    for title, description in module.get("use_cases", []):
        correct = text(description)
        derived.append((
            f"Which description matches the module's use case \"{text(title)}\"?",
            correct, pick(use_case_pool, correct),
            f"The module describes this use case as: {correct}", 0))

    # 1 — o desafio
    challenge = module.get("challenge") or ("", "", "", "")
    expected = text(challenge[3])
    expected_pool = [m.get("challenge", ("", "", "", ""))[3] for m in others]
    derived.append((
        "What answer does this module's challenge expect?",
        expected, pick(expected_pool, expected),
        f"The challenge expects this answer: {expected}. It follows from the statement: {text(challenge[1])}", 0))

    # fecha com os pontos-chave, ate chegar as 12 (a introducao pode ter 2-4 paragrafos)
    key_points = [text(p) for p in module.get("key_points", []) if text(p)]
    point_pool = pool("key_points")
    point_prompts = [
        "Which of these is one of this module's key takeaways?",
        "Which statement is listed among this module's key points?",
        "Which idea does this module highlight as a key point?",
        "Which of these closes the module as a key takeaway?",
    ]
    for prompt, point in zip(point_prompts, key_points):
        if len(derived) >= 12:
            break
        derived.append((prompt, point, pick(point_pool, point),
                        f"The module lists this as a key takeaway: {point}", 0))

    if len(derived) < 12:
        raise SystemExit(f"derivadas: so {len(derived)} perguntas para o modulo {index + 1}")

    # posicoes equilibradas: 3 perguntas por cada indice 0-3
    return [
        (prompt, correct, distractors, explanation, i % 4)
        for i, (prompt, correct, distractors, explanation, _position) in enumerate(derived[:12])
    ]


def build_module(track_id: str, index: int, module: dict) -> dict:
    number = index + 1
    built = {
        "id": f"{track_id}-m{number}",
        "title": module["title"],
        "description": module["description"],
        "reading": list(module["reading"]),
        "whyItMatters": module["why"],
        "useCases": [{"title": title, "text": text} for title, text in module["use_cases"]],
        "sections": [
            {"title": title, "text": text, "code": code, "output": output}
            for title, text, code, output in module["sections"]
        ],
        "commonMistakes": [
            {"mistake": mistake, "why": why, "fix": fix}
            for mistake, why, fix in module["mistakes"]
        ],
        "challenge": {
            "title": module["challenge"][0],
            "statement": module["challenge"][1],
            "hint": module["challenge"][2],
            "expected": module["challenge"][3],
        },
        "keyPoints": list(module["key_points"]),
        "questions": [
            {
                "id": f"{track_id}-m{number}-q{q_index + 1}",
                "prompt": prompt,
                "choices": [*distractors[:position], correct, *distractors[position:]],
                "correctIndex": position,
                "explanation": explanation,
                "xpReward": 15,
            }
            for q_index, (prompt, correct, distractors, explanation, position) in enumerate(module["questions"])
        ],
    }

    # Self-check: the app marks choices[correctIndex] as right, so that slot must be
    # the authored correct answer - not a distractor.
    for source, question in zip(module["questions"], built["questions"]):
        if question["choices"][question["correctIndex"]] != source[1]:
            raise SystemExit(f"{question['id']}: correctIndex nao aponta para a resposta certa")
    return built


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--only", action="append", default=[], help="track id (repetivel)")
    args = parser.parse_args()

    data = json.loads(CONTENT.read_text(encoding="utf-8"))
    frameworks = data["frameworks"]
    by_id = {framework["id"]: framework for framework in frameworks}

    targets = [framework["id"] for framework in frameworks if not args.only or framework["id"] in args.only]

    problems: list[str] = []
    built: dict[str, list] = {}
    for track_id in targets:
        modules = load_module_file(track_id)
        for index, module in enumerate(modules):
            questions = module.get("questions", [])
            if len(questions) == QUESTIONS_PER_MODULE:
                continue
            if len(questions) != AUTHORED_QUESTIONS:
                problems.append(
                    f"{track_id}-m{index + 1}: {len(questions)} perguntas autoradas "
                    f"(esperado {AUTHORED_QUESTIONS} ou {QUESTIONS_PER_MODULE})")
                continue
            module["questions"] = [*questions, *derive_questions(modules, index)]
        problems.extend(validate(track_id, modules))
        built[track_id] = modules

    if problems:
        print("RECUSADO - corrigir primeiro:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    if not args.only:
        missing = [framework["id"] for framework in frameworks if framework["id"] not in built]
        if missing:
            print(f"RECUSADO - tracks sem especificacao: {', '.join(missing)}")
            return 1

    for track_id, modules in built.items():
        framework = by_id[track_id]
        framework["modules"] = [build_module(track_id, index, module) for index, module in enumerate(modules)]

    modules_total = sum(len(f["modules"]) for f in frameworks)
    questions_total = sum(len(m["questions"]) for f in frameworks for m in f["modules"])
    print(f"{len(frameworks)} tracks · {modules_total} modulos · {questions_total} questoes")

    if args.dry_run or args.only:
        print("(dry-run / parcial: nada escrito)")
        return 0

    CONTENT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"escrito {CONTENT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
