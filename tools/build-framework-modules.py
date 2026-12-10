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
import copy
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content" / "frameworks.json"
CONTENT_PT = ROOT / "CodeQuest" / "Content" / "frameworks.pt.json"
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
    "um erro",
    "nada",
    "nenhuma destas",
    "todas as anteriores",
    "depende",
}

# Templates for the 12 recap questions derived from each module. The questions are
# generated per language from that language's own lesson text, so a translated module
# never mixes English questions with Portuguese prose.
DERIVED_STRINGS = {
    "en": {
        "reading_prompts": [
            "Which of these sentences belongs to this module's introduction?",
            "Which statement is part of the module's background reading?",
            "Which sentence is quoted in the reading of this module?",
        ],
        "reading_explanation": "The module's introduction states it: {correct}",
        "why_prompt": "Why does this module matter, according to the lesson?",
        "why_explanation": "This module's stated purpose: {why}",
        "example_prompt": "What does the module's \"{title}\" example show?",
        "example_explanation": "The \"{title}\" example produces: {correct}",
        "mistake_prompt": "The module warns against this mistake: \"{mistake}\". What goes wrong?",
        "mistake_explanation": "{correct} The fix the module gives: {fix}",
        "use_case_prompt": "Which description matches the module's use case \"{title}\"?",
        "use_case_explanation": "The module describes this use case as: {correct}",
        "challenge_prompt": "What answer does this module's challenge expect?",
        "challenge_explanation": "The challenge expects this answer: {expected}. It follows from the statement: {statement}",
        "point_prompts": [
            "Which of these is one of this module's key takeaways?",
            "Which statement is listed among this module's key points?",
            "Which idea does this module highlight as a key point?",
            "Which of these closes the module as a key takeaway?",
        ],
        "point_explanation": "The module lists this as a key takeaway: {point}",
    },
    "pt": {
        "reading_prompts": [
            "Qual destas frases pertence à introdução deste módulo?",
            "Que afirmação faz parte da leitura de base do módulo?",
            "Que frase é citada na leitura deste módulo?",
        ],
        "reading_explanation": "A introdução do módulo diz isso mesmo: {correct}",
        "why_prompt": "Porque é que este módulo importa, segundo a lição?",
        "why_explanation": "Propósito declarado deste módulo: {why}",
        "example_prompt": "O que mostra o exemplo «{title}» do módulo?",
        "example_explanation": "O exemplo «{title}» produz: {correct}",
        "mistake_prompt": "O módulo avisa contra este erro: «{mistake}». O que corre mal?",
        "mistake_explanation": "{correct} A correção que o módulo indica: {fix}",
        "use_case_prompt": "Que descrição corresponde ao caso de uso «{title}» do módulo?",
        "use_case_explanation": "O módulo descreve este caso de uso como: {correct}",
        "challenge_prompt": "Que resposta espera o desafio deste módulo?",
        "challenge_explanation": "O desafio espera esta resposta: {expected}. Decorre do enunciado: {statement}",
        "point_prompts": [
            "Qual destes é um dos pontos-chave deste módulo?",
            "Que afirmação está listada nos pontos-chave deste módulo?",
            "Que ideia é destacada como ponto-chave neste módulo?",
            "Qual destes fecha o módulo como ponto-chave?",
        ],
        "point_explanation": "O módulo lista isto como ponto-chave: {point}",
    },
}


def load_track_file(track_id: str) -> tuple[list, list | None, str | None]:
    """Devolve (MODULES, MODULES_PT, TAGLINE_PT). O PT e opcional.

    A traducao vive em `framework_content/<track>_pt.py`, com `MODULES` e
    `TAGLINE` proprios. Enquanto um track nao tiver esse ficheiro, o ficheiro PT
    fica com o texto ingles desse track - o build nunca falha por falta de
    traducao, apenas a reporta.
    """
    en_path = SPECS / f"{track_id}.py"
    modules = module_list(import_python(en_path, track_id), "MODULES", track_id, en_path)

    pt_path = SPECS / f"{track_id}_pt.py"
    if not pt_path.exists():
        return modules, None, None

    pt_module = import_python(pt_path, track_id)
    modules_pt = module_list(pt_module, "MODULES", track_id, pt_path)
    if len(modules_pt) != len(modules):
        raise SystemExit(
            f"{track_id}: {pt_path.name} tem {len(modules_pt)} modulos "
            f"(esperado {len(modules)})")
    return modules, modules_pt, getattr(pt_module, "TAGLINE", None)


def import_python(path: Path, track_id: str):
    if not path.exists():
        raise SystemExit(f"{track_id}: falta o ficheiro {path.relative_to(ROOT)}")
    spec = importlib.util.spec_from_file_location(f"fw_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def module_list(module, attribute: str, track_id: str, path: Path) -> list:
    values = getattr(module, attribute, None)
    if not isinstance(values, list) or not values:
        raise SystemExit(f"{track_id}: {attribute} em falta ou vazio em {path.name}")
    return values


def prepare(track_id: str, modules: list, lang: str) -> list[str]:
    """Completa as 8 autoradas com as 12 derivadas; devolve os problemas."""
    problems: list[str] = []
    for index, module in enumerate(modules):
        questions = module.get("questions", [])
        if len(questions) == QUESTIONS_PER_MODULE:
            continue
        if len(questions) != AUTHORED_QUESTIONS:
            problems.append(
                f"{track_id}-m{index + 1} ({lang}): {len(questions)} perguntas autoradas "
                f"(esperado {AUTHORED_QUESTIONS} ou {QUESTIONS_PER_MODULE})")
            continue
        module["questions"] = [*questions, *derive_questions(modules, index, lang)]
    return problems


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


def derive_questions(modules: list, index: int, lang: str = "en") -> list:
    """As 12 perguntas de recapitulacao de um modulo, tiradas da propria licao.

    O quiz passou a 20 perguntas por modulo: as 8 autoradas continuam a ser o
    nucleo tecnico e estas 12 fecham o resto da licao (introducao, porque,
    exemplos, erros, casos de uso, desafio e pontos-chave). Os distratores sao
    sempre itens reais dos outros modulos do mesmo track, nunca opcoes genericas.

    `lang` escolhe os templates: um modulo traduzido gera as derivadas no proprio
    idioma, em vez de misturar perguntas em ingles com texto portugues.
    """
    s = DERIVED_STRINGS[lang]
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
    reading_pool = pool("reading")
    for prompt, paragraph in zip(s["reading_prompts"], module.get("reading", [])):
        correct = text(paragraph)
        derived.append((prompt, correct, pick(reading_pool, correct),
                        s["reading_explanation"].format(correct=correct), 0))

    # 1 — porque e que o modulo importa
    why = text(module.get("why", ""))
    derived.append((
        s["why_prompt"],
        why, pick(pool("why"), why),
        s["why_explanation"].format(why=why), 0))

    # 2 — os exemplos com codigo
    output_pool = pool("sections", 3)
    for title, _text_, _code, output in module.get("sections", []):
        correct = text(output)
        derived.append((
            s["example_prompt"].format(title=text(title)),
            correct, pick(output_pool, correct),
            s["example_explanation"].format(title=text(title), correct=correct), 0))

    # 2 — os erros comuns e a consequencia
    why_pool = pool("mistakes", 1)
    for mistake, consequence, fix in module.get("mistakes", []):
        correct = text(consequence)
        derived.append((
            s["mistake_prompt"].format(mistake=text(mistake)),
            correct, pick(why_pool, correct),
            s["mistake_explanation"].format(correct=correct, fix=text(fix)), 0))

    # 2 — os casos de uso
    use_case_pool = pool("use_cases", 1)
    for title, description in module.get("use_cases", []):
        correct = text(description)
        derived.append((
            s["use_case_prompt"].format(title=text(title)),
            correct, pick(use_case_pool, correct),
            s["use_case_explanation"].format(correct=correct), 0))

    # 1 — o desafio
    challenge = module.get("challenge") or ("", "", "", "")
    expected = text(challenge[3])
    expected_pool = [m.get("challenge", ("", "", "", ""))[3] for m in others]
    derived.append((
        s["challenge_prompt"],
        expected, pick(expected_pool, expected),
        s["challenge_explanation"].format(expected=expected, statement=text(challenge[1])), 0))

    # fecha com os pontos-chave, ate chegar as 12 (a introducao pode ter 2-4 paragrafos)
    key_points = [text(p) for p in module.get("key_points", []) if text(p)]
    point_pool = pool("key_points")
    for prompt, point in zip(s["point_prompts"], key_points):
        if len(derived) >= 12:
            break
        derived.append((prompt, point, pick(point_pool, point),
                        s["point_explanation"].format(point=point), 0))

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
    built_pt: dict[str, tuple[list, str | None]] = {}
    for track_id in targets:
        modules, modules_pt, tagline_pt = load_track_file(track_id)
        problems.extend(prepare(track_id, modules, "en"))
        problems.extend(validate(track_id, modules))
        built[track_id] = modules

        if modules_pt is not None:
            problems.extend(prepare(track_id, modules_pt, "pt"))
            problems.extend(validate(track_id, modules_pt))
            built_pt[track_id] = (modules_pt, tagline_pt)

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
    translated_modules = 0

    if args.dry_run or args.only:
        print(f"{len(frameworks)} tracks · {modules_total} modulos · {questions_total} questoes")
        print("(dry-run / parcial: nada escrito)")
        return 0

    # O ficheiro PT nasce do EN: os tracks ainda sem traducao ficam com o texto
    # ingles, para a app nunca mostrar buracos a meio da migracao.
    pt_data = copy.deepcopy(data)
    pt_by_id = {framework["id"]: framework for framework in pt_data["frameworks"]}
    for track_id, (modules, tagline_pt) in built_pt.items():
        framework = pt_by_id[track_id]
        if tagline_pt:
            framework["tagline"] = tagline_pt
        framework["modules"] = [build_module(track_id, index, module) for index, module in enumerate(modules)]
        translated_modules += len(modules)

    CONTENT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    CONTENT_PT.write_text(json.dumps(pt_data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"{len(frameworks)} tracks · {modules_total} modulos · {questions_total} questoes")
    print(f"escrito {CONTENT.relative_to(ROOT)}")
    print(f"escrito {CONTENT_PT.relative_to(ROOT)} "
          f"({translated_modules}/{modules_total} modulos traduzidos, "
          f"{len(built_pt)}/{len(frameworks)} tracks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
