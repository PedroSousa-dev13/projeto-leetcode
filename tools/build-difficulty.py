"""Preenche o campo `difficulty` (1-3) nos problemas dos niveis.

O valor comeca por heuristica: enunciado longo, codigo de partida comprido,
mais casos de teste e tarefas de depuracao pesam mais. Dentro de cada nivel,
o terco mais baixo fica 1, o mais alto 3 e o meio 2. A correcao manual depois
basta editar o JSON: o campo e lido tal e qual, sem recalcular.

Uso:
    python tools/build-difficulty.py            # escreve os ficheiros
    python tools/build-difficulty.py --check     # so mostra a distribuicao
"""

import json
import pathlib
import sys

LEVELS = pathlib.Path(__file__).resolve().parent.parent / "CodeQuest" / "Content" / "levels"
LANGUAGES = ("python", "csharp", "java", "cpp", "rust")


def score(problem: dict) -> float:
    total = len(problem.get("description", ""))
    total += 0.6 * len(problem.get("starterCode", ""))
    total += 10 * len(problem.get("testCases", []))
    if str(problem.get("kind", "")).lower() == "fix":
        total += 20
    return total


def assign(problems: list[dict]) -> dict[str, int]:
    """Id do problema -> dificuldade. Niveis com menos de 3 problemas ficam neutros."""
    if len(problems) < 3:
        return {p["id"]: 2 for p in problems}

    ranked = sorted(range(len(problems)), key=lambda i: score(problems[i]))
    third = len(ranked) // 3
    result = {}
    for rank, index in enumerate(ranked):
        if rank < third:
            value = 1
        elif rank >= len(ranked) - third:
            value = 3
        else:
            value = 2
        result[problems[index]["id"]] = value
    return result


def main() -> int:
    check = "--check" in sys.argv
    for language in LANGUAGES:
        path = LEVELS / f"{language}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        counts = {1: 0, 2: 0, 3: 0}

        for level in data["levels"]:
            values = assign(level["problems"])
            for problem in level["problems"]:
                difficulty = values[problem["id"]]
                counts[difficulty] += 1
                if not check:
                    problem["difficulty"] = difficulty

        print(f"{language}: {counts[1]} faceis, {counts[2]} medias, {counts[3]} dificeis")
        if not check:
            path.write_text(
                json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
