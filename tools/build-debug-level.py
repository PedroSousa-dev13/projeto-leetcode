#!/usr/bin/env python3
"""Cria o nivel de Depuracao & Testes: 30 questoes de teoria e 3 tarefas `Kind = Fix`.

A diferenca dos modulos de DSA: aqui os problemas nao tem codigo por escrever,
tem codigo por arranjar. Cada tarefa copia os casos de teste e a solucao de
referencia de um problema que o `--verify` ja provou; a unica coisa nova e o
codigo de arranque, que compila e corre mas esta errado. Nada de expectativas
inventadas.

Tres familias de defeito, uma por problema: limite de ciclo exclusivo (off-by-one),
condicao invertida (rotulos trocados) e valor inicial errado do acumulador.

O `--selftest` verifica depois o invariante que interessa: em toda a tarefa `fix`,
o arranque TEM de falhar e a referencia TEM de passar. Este gerador ja prova isso
localmente para o Python (a unica linguagem com runtime nesta maquina) e recusa-se
a escrever se algum arranque passar ou alguma referencia falhar.

Uso:
    python tools/build-debug-level.py --dry-run
    python tools/build-debug-level.py
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
LANGS = ["python", "java", "csharp", "cpp", "rust"]
PREFIX = {"python": "python", "java": "java", "csharp": "csharp", "cpp": "cpp", "rust": "ps"}
XP_LEVEL = 140

# regras do --selftest e do TheoryContentValidator, reutilizadas do gerador de DSA
_spec = importlib.util.spec_from_file_location("build_dsa_levels", ROOT / "tools" / "build-dsa-levels.py")
bdl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bdl)

from dsa_debug import LEVEL, THEORY  # noqa: E402


def run_python(code: str, stdin: str) -> str | None:
    try:
        proc = subprocess.run([sys.executable, "-c", code], input=stdin,
                              capture_output=True, text=True, timeout=10)
    except subprocess.TimeoutExpired:
        return None
    return proc.stdout if proc.returncode == 0 else None


def pick(field: dict, lang: str):
    return field.get(lang, field["default"])


PY_LOOP_BUG = """n = int(input())
for i in range(1, n):
    print(i)
"""

CS_LOOP_BUG = """int n = int.Parse(Console.ReadLine());
for (int i = 1; i < n; i++) Console.WriteLine(i);
"""

JAVA_LOOP_BUG = """import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int n = Integer.parseInt(new Scanner(System.in).nextLine());
        for (int i = 1; i < n; i++) System.out.println(i);
    }
}
"""

CPP_LOOP_BUG = """#include <iostream>

int main() {
    long long n;
    std::cin >> n;
    for (long long i = 1; i < n; i++) std::cout << i << std::endl;
    return 0;
}
"""

RS_LOOP_BUG = """use std::io::{self, BufRead};

fn main() {
    let mut line = String::new();
    io::stdin().lock().read_line(&mut line).unwrap();
    let n: i32 = line.trim().parse().unwrap();
    for x in (1..n).rev() {
        println!("{}", x);
    }
}
"""

PY_PARITY_BUG = """n = int(input())
print("Even" if n % 2 == 1 else "Odd")
"""

CS_PARITY_BUG = """int n = int.Parse(Console.ReadLine());
Console.WriteLine(n % 2 == 1 ? "Even" : "Odd");
"""

JAVA_PARITY_BUG = """import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int n = Integer.parseInt(new Scanner(System.in).nextLine());
        System.out.println(n % 2 == 1 ? "Even" : "Odd");
    }
}
"""

CPP_PARITY_BUG = """#include <iostream>

int main() {
    long long n;
    std::cin >> n;
    std::cout << (n % 2 == 1 ? "Even" : "Odd") << std::endl;
    return 0;
}
"""

RS_PARITY_BUG = """use std::io::{self, BufRead};

fn main() {
    let mut line = String::new();
    io::stdin().lock().read_line(&mut line).unwrap();
    let n: i32 = line.trim().parse().unwrap();
    if n % 2 == 1 {
        println!("even");
    } else {
        println!("odd");
    }
}
"""

PY_MAX_BUG = """best = 0
for v in map(int, input().split()):
    if v > best:
        best = v
print(best)
"""

CS_MAX_BUG = """var parts = Console.ReadLine().Split();
int best = 0;
foreach (var part in parts)
{
    int v = int.Parse(part);
    if (v > best) best = v;
}
Console.WriteLine(best);
"""

JAVA_MAX_BUG = """import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String[] p = sc.nextLine().split(" ");
        int best = 0;
        for (String s : p) {
            int v = Integer.parseInt(s);
            if (v > best) best = v;
        }
        System.out.println(best);
    }
}
"""

CPP_MAX_BUG = """#include <iostream>

int main() {
    long long x, best = 0;
    while (std::cin >> x) best = std::max(best, x);
    std::cout << best << std::endl;
    return 0;
}
"""

RS_SUM_BUG = """use std::io::{self, BufRead};

fn main() {
    let mut line = String::new();
    io::stdin().lock().read_line(&mut line).unwrap();
    let n: i32 = line.trim().parse().unwrap();
    let mut total = 1;
    for x in 1..=n {
        total += x;
    }
    println!("{}", total);
}
"""

FIX_SPECS = [
    {
        "key": "loop-bound",
        "title": {"default": "Fix the Count Up", "rust": "Fix the Countdown"},
        "description": {
            "default": ("This loop should print every number from 1 to n, inclusive, but the last "
                        "value never appears. Find the defect and repair it without changing what "
                        "the loop prints."),
            "rust": ("The countdown should print n down to 1, inclusive, but it starts at n - 1. "
                     "Find the defect and repair the range."),
        },
        "hints": {
            "default": ["Look closely at where the range or the loop condition ends.",
                        "An inclusive bound needs <= or ..=; the exclusive form stops one value early."],
            "rust": ["Look at the range, not the reversal.",
                     "Rust ranges are half-open at the top unless they carry the ="],
        },
        "sources": {"python": "py-4-1", "csharp": "cs-4-1", "java": "java-4-1",
                    "cpp": "cpp-4-1", "rust": "ps-4-1"},
        "starters": {"python": PY_LOOP_BUG, "csharp": CS_LOOP_BUG, "java": JAVA_LOOP_BUG,
                     "cpp": CPP_LOOP_BUG, "rust": RS_LOOP_BUG},
    },
    {
        "key": "swapped-labels",
        "title": {"default": "Fix Even or Odd"},
        "description": {
            "default": ("The labels are swapped: even numbers are reported as odd and the other "
                        "way round. Repair the condition so every number gets its true label."),
        },
        "hints": {
            "default": ["What does the remainder of an even number equal?",
                        "Check which comparison the Even branch uses."],
        },
        "sources": {"python": "py-3-1", "csharp": "cs-3-1", "java": "java-3-1",
                    "cpp": "cpp-3-1", "rust": "ps-3-1"},
        "starters": {"python": PY_PARITY_BUG, "csharp": CS_PARITY_BUG, "java": JAVA_PARITY_BUG,
                     "cpp": CPP_PARITY_BUG, "rust": RS_PARITY_BUG},
    },
    {
        "key": "bad-initial-value",
        "title": {"default": "Fix the Biggest of the Line", "rust": "Fix the Sum to N"},
        "description": {
            "default": ("The program reports 0 whenever every number on the line is negative. "
                        "Repair the accumulator so it starts below every possible input."),
            "rust": ("The total is always one more than the correct answer. Find where the extra "
                     "one enters."),
        },
        "hints": {
            "default": ["What value does the accumulator start at?",
                        "A maximum needs a starting point below every input."],
            "rust": ["Print the total before the loop and after it.",
                     "Check the initial value of the accumulator."],
        },
        "sources": {"python": "py-6-2", "csharp": "cs-6-2", "java": "java-6-2",
                    "cpp": "cpp-6-2", "rust": "ps-4-2"},
        "starters": {"python": PY_MAX_BUG, "csharp": CS_MAX_BUG, "java": JAVA_MAX_BUG,
                     "cpp": CPP_MAX_BUG, "rust": RS_SUM_BUG},
    },
]


def load_catalogs() -> dict:
    return {name: json.loads((CONTENT / "levels" / f"{name}.json").read_text(encoding="utf-8"))
            for name in LANGS}


def find_problem(data: dict, problem_id: str):
    for level in data["levels"]:
        for problem in level["problems"]:
            if problem["id"] == problem_id:
                return level, problem
    return None, None


def synthetic_module(sources: dict) -> dict:
    """Modulo no molde dos DSA, so para reutilizar as regras do check_module."""
    problems = []
    for spec in FIX_SPECS:
        source = sources["python"][spec["key"]]
        problems.append({
            "title": spec["key"],
            "inputs": [case["input"] for case in source["testCases"]],
            "hints": spec["hints"]["default"],
            "starter": dict(spec["starters"]),
            "reference": {lang: sources[lang][spec["key"]]["referenceSolution"] for lang in LANGS},
        })
    return {"key": LEVEL["key"], "theory": THEORY, "problems": problems}


def check_python_behaviour(spec: dict, source: dict) -> list[str]:
    """Regra do --selftest para tarefas fix, provada localmente no Python."""
    issues = []
    cases = source["testCases"]
    expected = []
    for case in cases:
        if case.get("hidden") and case.get("expectedOutput") is None:
            derived = run_python(source["referenceSolution"], case["input"])
            if derived is None:
                issues.append(f"{spec['key']}: referencia nao derivou o caso oculto")
                return issues
            expected.append(derived)
        else:
            expected.append(case.get("expectedOutput"))

    reference_ok = True
    for case, want in zip(cases, expected):
        got = run_python(source["referenceSolution"], case["input"])
        if got != want:
            reference_ok = False
            issues.append(f"{spec['key']}: referencia falha no caso {case['input']!r}")

    starter_failures = 0
    for case, want in zip(cases, expected):
        got = run_python(spec["starters"]["python"], case["input"])
        if got != want:
            starter_failures += 1
    if starter_failures == 0:
        issues.append(f"{spec['key']}: arranque python passa em todos os casos "
                      "(a tarefa nao ensina nada)")
    return issues


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    catalogs = load_catalogs()

    # 1. casos e referencia de origem, por linguagem
    sources: dict[str, dict] = {}
    missing = []
    for lang in LANGS:
        sources[lang] = {}
        for spec in FIX_SPECS:
            _, problem = find_problem(catalogs[lang], spec["sources"][lang])
            if problem is None:
                missing.append(f"{spec['key']}: origem {spec['sources'][lang]} nao encontrada em {lang}")
                continue
            sources[lang][spec["key"]] = problem
    if missing:
        for issue in missing:
            print(f"ERRO  {issue}")
        raise SystemExit("origens em falta; nada foi escrito")

    # 2. regras de conteudo (enunciado, opcoes, explicacao, 30 questoes, 3 problemas)
    issues = bdl.check_module(synthetic_module(sources))
    if issues:
        for issue in issues:
            print(f"ERRO  {issue}")
        raise SystemExit(f"{len(issues)} problema(s) de conteudo; nada foi escrito")

    # 3. o arranque python tem de falhar e a referencia de passar (regra do --selftest)
    behaviour_issues: list[str] = []
    for spec in FIX_SPECS:
        behaviour_issues.extend(check_python_behaviour(spec, sources["python"][spec["key"]]))
    for issue in behaviour_issues:
        print(f"ERRO  {issue}")
    if behaviour_issues:
        raise SystemExit("comportamento python invalido; nada foi escrito")

    # 4. escrever: um nivel novo por linguagem, todas as tarefas Kind = Fix
    if any(level["title"] == LEVEL["title"]
           for data in catalogs.values() for level in data["levels"]):
        print(f"SKIP  '{LEVEL['title']}' ja existe em todas as linguagens")
        return

    for lang in LANGS:
        data = catalogs[lang]
        next_id = max(level["id"] for level in data["levels"]) + 1
        problems = []
        for index, spec in enumerate(FIX_SPECS):
            source = sources[lang][spec["key"]]
            problems.append({
                "id": f"{PREFIX[lang]}-{next_id}-{index + 1}",
                "title": pick(spec["title"], lang),
                "description": pick(spec["description"], lang),
                "starterCode": spec["starters"][lang],
                "xpReward": source["xpReward"],
                "kind": "fix",
                "testCases": [dict(case) for case in source["testCases"]],
                "hints": pick(spec["hints"], lang),
                "referenceSolution": source["referenceSolution"],
            })
        data["levels"].append({
            "id": next_id,
            "title": LEVEL["title"],
            "description": LEVEL["description"],
            "xpReward": XP_LEVEL,
            "problems": problems,
            "theory": bdl.build_theory(PREFIX[lang], next_id, THEORY),
        })
        print(f"OK    {lang}: nivel {next_id} '{LEVEL['title']}' com "
              f"{len(problems)} tarefas fix e {len(THEORY)} questoes")

    if not args.dry_run:
        for lang in LANGS:
            path = CONTENT / "levels" / f"{lang}.json"
            path.write_text(json.dumps(catalogs[lang], ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")

    print(f"\n{'PLANO' if args.dry_run else 'APLICADO'}")


if __name__ == "__main__":
    main()