#!/usr/bin/env python3
"""Metricas de conteudo do CodeQuest.

Le os JSON de Content/ e imprime os numeros que sustentam a analise de
conteudo (ver a nota do cofre "CodeQuest - Analise de Conteudo e Pratica").
Sem dependencias: so stdlib.

Uso:
    python tools/content-metrics.py
"""

from __future__ import annotations

import json
import re
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
LANGS = ["python", "java", "csharp", "cpp", "rust"]


def words(text: str) -> int:
    return len(re.findall(r"\w+", text or ""))


def biggest_number(text: str) -> int:
    """Maior inteiro presente no texto (0 se nao houver).

    Escrito com [0-9] de proposito: uma barra invertida dupla aqui ja fez esta
    metrica reportar 0 casos grandes durante semanas.
    """
    return max((int(token) for token in re.findall(r"[0-9]+", text or "")), default=0)


def load_levels(lang: str) -> list[dict]:
    return json.loads((CONTENT / "levels" / f"{lang}.json").read_text(encoding="utf-8"))["levels"]


def normalise(prompt: str) -> str:
    """Assinatura do enunciado: ignora strings e numeros, para agrupar variantes."""
    p = prompt.lower()
    p = re.sub(r'"[^"]*"', '"S"', p)
    p = re.sub(r"\b\d+(\.\d+)?\b", "N", p)
    return re.sub(r"\s+", " ", p).strip()


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def main() -> None:
    levels = {lang: load_levels(lang) for lang in LANGS}

    section("1. Volume real vs volume anunciado")
    titles = {lang: {p["title"] for l in levels[lang] for p in l["problems"]} for lang in LANGS}
    entries = sum(len(l["problems"]) for lang in LANGS for l in levels[lang])
    unique = set().union(*titles.values())
    print(f"entradas de problema .......... {entries}")
    print(f"tarefas unicas ................ {len(unique)}")
    print(f"racio ......................... {entries / len(unique):.1f}x o mesmo exercicio")

    section("2. Enunciados e verificacao (Exercicios)")
    problems = [p for lang in LANGS for l in levels[lang] for p in l["problems"]]
    desc = [len(p["description"].split()) for p in problems]
    cases = [len(p["testCases"]) for p in problems]
    inputs = [t["input"] for p in problems for t in p["testCases"]]
    hidden = [t for p in problems for t in p["testCases"] if t.get("hidden")]
    print(f"palavras por enunciado ........ mediana {st.median(desc):.0f}  (min {min(desc)}, max {max(desc)})")
    print(f"casos de teste ................ {sum(cases)} no total, max {max(cases)} por problema, min {min(cases)}")
    print(f"casos ocultos ................. {len(hidden)} (expectativa derivada da referencia)")
    print(f"problemas com 1 caso .......... {sum(1 for c in cases if c == 1)} entradas "
          f"({sum(1 for t in titles['python'] if sum(1 for p in problems if p['title'] == t and len(p['testCases']) == 1))} tarefas)")
    print(f"casos com entrada vazia ....... {sum(1 for i in inputs if i.strip() == '')}")
    print(f"casos com negativo ............ {sum(1 for i in inputs if '-' in i)}")
    print(f"casos com numero >= 1000 ...... {sum(1 for i in inputs if biggest_number(i) >= 1000)}")
    print(f"tarefas com < 6 casos ......... "
          f"{sum(1 for t in titles['python'] if sum(1 for p in problems if p['title'] == t and len(p['testCases']) < 6))}")

    section("3. Teoria: profundidade das explicacoes por nivel (Python)")
    for level in levels["python"]:
        theory = level["theory"]
        expl = [len(q["explanation"].split()) for q in theory]
        with_code = sum(1 for q in theory if "\n" in q["prompt"])
        print(f"  nivel {level['id']:>2} {level['title'][:26]:<26} "
              f"q={len(theory):<3} explicacao={st.median(expl):>4.0f}p  com_codigo={with_code}")

    section("4. Teoria: variantes e duplicacao entre linguagens")
    for lang in ("python", "java", "csharp", "rust"):
        theory = [q for l in levels[lang] for q in l["theory"]]
        families = {}
        for q in theory:
            key = normalise(q["prompt"])
            families[key] = families.get(key, 0) + 1
        big = sum(n for n in families.values() if n >= 3)
        print(f"  {lang:<7} questoes={len(theory):<4} familias distintas={len(families):<4} "
              f"em familias de 3+={big} ({big * 100 // len(theory)}%)")
    py = {q["prompt"] for l in levels["python"] for q in l["theory"]}
    jv = {q["prompt"] for l in levels["java"] for q in l["theory"]}
    print(f"  prompts identicos Python/Java .. {len(py & jv)} de {len(py)}")

    section("5. Licoes (Aprender)")
    lessons = json.loads((CONTENT / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]
    sections = [s for l in lessons for s in l["sections"]]
    langs_with_examples = sorted({k for s in sections for k in s.get("examples", {})})
    print(f"licoes ......................... {len(lessons)}  seccoes={len(sections)}")
    print(f"palavras por seccao ............ mediana {st.median([words(s['text']) for s in sections]):.0f}")
    print(f"linguagens com exemplos ........ {', '.join(langs_with_examples)}")
    print(f"seccoes com as 5 linguagens .... {sum(1 for s in sections if len(s.get('examples', {})) >= 5)}/{len(sections)}")
    print(f"licoes com desafio ............. {sum(1 for l in lessons if l.get('challenge'))} (nenhum e executavel)")

    section("6. Frameworks")
    frameworks = json.loads((CONTENT / "frameworks.json").read_text(encoding="utf-8"))["frameworks"]
    modules = [m for f in frameworks for m in f["modules"]]
    reading = [words(r) for m in modules for r in m["reading"]]
    questions = [q for m in modules for q in m["questions"]]
    with_blocks = sum(1 for m in modules if m.get("whyItMatters"))
    sections = [s for m in modules for s in m.get("sections", [])]
    with_code = sum(1 for s in sections if s.get("code"))
    key_points = [len(m.get("keyPoints", [])) for m in modules]
    print(f"tracks ......................... {len(frameworks)}  modulos={len(modules)}  questoes={len(questions)}")
    print(f"modulos no formato novo ........ {with_blocks}/{len(modules)}")
    print(f"seccoes com exemplo de codigo .. {with_code}/{len(sections)}")
    print(f"pontos-chave por modulo ........ media {st.mean(key_points):.1f}" if key_points else "pontos-chave por modulo ........ 0")
    print(f"palavras de leitura por modulo . media {st.mean(reading) * len(reading) / len(modules):.0f}")
    print(f"explicacao mediana ............. {st.median([len(q['explanation'].split()) for q in questions]):.0f}p")
    fw_ex = json.loads((CONTENT / "framework-exercises.json").read_text(encoding="utf-8"))["tracks"]
    exs = [p for t in fw_ex for p in t["problems"]]
    by_lang: dict[str, int] = {}
    for t in fw_ex:
        by_lang[t["language"]] = by_lang.get(t["language"], 0) + len(t["problems"])
    print(f"exercicios executaveis ......... {len(exs)} em {len(fw_ex)} tracks "
          f"({', '.join(f'{lang} {n}' for lang, n in sorted(by_lang.items()))})")


if __name__ == "__main__":
    main()
