"""Insere o nivel 28 (Memory & Lifetimes) nos catalogos das cinco linguagens.

Valida antes de escrever: 30 questoes, quatro opcoes distintas, as quatro
posicoes de resposta usadas, perguntas unicas que acabam em '?', explicacoes
com corpo. Se algo falhar, nao escreve nada.
"""

from __future__ import annotations

import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEVELS = ROOT / "CodeQuest" / "Content" / "levels"
LEVEL_ID = 28
FILLER = re.compile(r"\b(none|all|neither) of\b", re.IGNORECASE)
NUMBER = re.compile(r"^-?\d+(\.\d+)?$")
TERSE = 12


def load_content():
    spec = importlib.util.spec_from_file_location("memory_content", ROOT / "tools" / "memory_content.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build_question(language: str, index: int, question: dict) -> dict:
    choices, correct = place_correct(question["choices"], question["correctIndex"], (index - 1) % 4)
    return {
        "id": f"{language}-{LEVEL_ID}-t{index}",
        "prompt": question["prompt"],
        "choices": choices,
        "correctIndex": correct,
        "explanation": question["explanation"],
        "xpReward": 15,
    }


def problems_in(questions: list[dict], language: str) -> list[str]:
    errors = []
    prompts = set()
    positions = set()

    if len(questions) != 30:
        errors.append(f"{language}: {len(questions)} questions, expected 30")

    for index, question in enumerate(questions, start=1):
        prompt = question["prompt"]
        choices = question["choices"]
        correct = question["correctIndex"]

        if prompt in prompts:
            errors.append(f"{language} t{index}: duplicated prompt")
        prompts.add(prompt)

        if not prompt.strip().endswith("?"):
            errors.append(f"{language} t{index}: prompt does not end with ?")

        if len(choices) != 4 or len(set(choices)) != 4:
            errors.append(f"{language} t{index}: needs four distinct choices")
        if any(not choice.strip() for choice in choices):
            errors.append(f"{language} t{index}: blank choice")
        if any(FILLER.search(choice) for choice in choices):
            errors.append(f"{language} t{index}: filler choice")

        if not 0 <= correct <= 3:
            errors.append(f"{language} t{index}: correct index out of range")
        positions.add(correct)

        explanation = question["explanation"]
        if not explanation.strip() or NUMBER.match(explanation.strip()):
            errors.append(f"{language} t{index}: explanation missing")
        if len(explanation) <= TERSE and explanation.strip() != choices[correct].strip():
            errors.append(f"{language} t{index}: explanation too short")

    # The builder rotates the answers, so check the written form, not the source.
    written = [build_question(language, index, question) for index, question in enumerate(questions, start=1)]
    written_positions = {question["correctIndex"] for question in written}
    if written_positions != {0, 1, 2, 3}:
        errors.append(f"{language}: answer positions used {sorted(written_positions)} (source {sorted(positions)})")

    return errors


def place_correct(choices: list[str], correct: int, target: int) -> tuple[list[str], int]:
    """Puts the right answer in the target position, keeping the others in order.

    The content file writes every answer first; the module still has to use all
    four positions, so the builder spreads them out deterministically.
    """
    if correct == target:
        return list(choices), correct

    rest = [choice for index, choice in enumerate(choices) if index != correct]
    rest.insert(target, choices[correct])
    return rest, target


def main() -> int:
    content = load_content()
    documents = {}
    errors = []

    for language, questions in content.QUESTIONS.items():
        language_errors = problems_in(questions, language)
        errors.extend(language_errors)
        if language_errors:
            continue

        path = LEVELS / f"{language}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["levels"] = [level for level in data["levels"] if level["id"] != LEVEL_ID]
        data["levels"].append({
            "id": LEVEL_ID,
            "title": content.TITLE,
            "description": content.DESCRIPTION,
            "xpReward": content.XP_REWARD,
            "problems": [],
            "theory": [placement
                for index, question in enumerate(questions, start=1)
                for placement in [build_question(language, index, question)]
            ],
        })
        documents[path] = data

    if errors:
        print("nao escrito:")
        for error in errors:
            print(" ", error)
        return 1

    for path, data in documents.items():
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{path.name}: level {LEVEL_ID} inserted")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
