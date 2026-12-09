#!/usr/bin/env python3
"""Cria o nivel 13 — Complexidade & Big-O — nas cinco linguagens.

Custo de conteudo: 30 questoes de teoria por modulo (exigencia do `--selftest`) mais
3 problemas com solucao de referencia. As questoes sao as mesmas em todas as linguagens
(o conceito nao muda com a sintaxe); os problemas tem codigo por linguagem.

As posicoes da resposta certa sao distribuidas 0,1,2,3,... porque o `--selftest` exige
que as quatro posicoes sejam usadas em cada modulo.

Uso:
    python tools/build-big-o-level.py --dry-run
    python tools/build-big-o-level.py
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"
LANGS = ["python", "java", "csharp", "cpp", "rust"]
PREFIX = {"python": "python", "java": "java", "csharp": "csharp", "cpp": "cpp", "rust": "ps"}

LEVEL_ID = 13


def level_id_for(lang: str) -> int:
    """Rust tem 4 niveis, por isso o novo modulo entra como 5; nas outras linguagens como 13."""
    return 5 if lang == "rust" else LEVEL_ID

LEVEL_TITLE = "Complexity & Big-O"
LEVEL_DESCRIPTION = (
    "Estimar o custo antes de escrever o codigo. Contar passos, reconhecer as formas "
    "que crescem depressa e saber porque O(n log n) vence O(n^2) a partir de um certo n."
)

# (enunciado, resposta certa, [distratores], explicacao)
QUESTIONS = [
    ("What does Big-O notation describe about an algorithm?",
     "How its cost grows as the input grows",
     ["How many lines of code it has", "How fast the computer is", "How much memory the process uses at start-up"],
     "Big-O describes growth, not seconds: it answers 'if n doubles, what happens to the work?'."),

    ("An algorithm runs in O(1). What does that mean?",
     "The work does not depend on the input size",
     ["It always takes one second", "It runs exactly one instruction", "It only works on one element"],
     "O(1) means constant work: the input can be ten or ten million items and the cost is the same."),

    ("What is the cost of reading one element by index from an array?",
     "O(1)",
     ["O(n)", "O(log n)", "O(n^2)"],
     "Indexing computes an address directly, so one element costs the same regardless of array length."),

    ("What is the cost of a single loop that visits every element of a list of n items?",
     "O(n)",
     ["O(1)", "O(log n)", "O(n^2)"],
     "The work is proportional to n: twice the items, twice the visits."),

    ("What is the cost of two nested loops, each running n times over the same list?",
     "O(n^2)",
     ["O(n)", "O(2n)", "O(log n)"],
     "The inner loop runs n times for each of the n outer steps, so the total is n times n."),

    ("What is the cost of two separate loops over the same list, one after the other?",
     "O(n)",
     ["O(n^2)", "O(2n^2)", "O(1)"],
     "Sequential loops add up: n + n = 2n, and constants are dropped, leaving O(n)."),

    ("What is the running time of binary search on a sorted array?",
     "O(log n)",
     ["O(n)", "O(1)", "O(n log n)"],
     "Each step discards half of what is left, so the number of steps is the number of times you can halve n."),

    ("What is the cost of a loop that halves its counter every step, such as while n > 0: n = n // 2?",
     "O(log n)",
     ["O(n)", "O(n/2)", "O(n^2)"],
     "Halving reaches zero in about log2(n) steps: 1000 items need roughly 10 halvings."),

    ("What is the running time of merge sort?",
     "O(n log n)",
     ["O(n)", "O(n^2)", "O(log n)"],
     "It splits the input log n times and merges n items at each level, giving n log n."),

    ("What is the running time of bubble sort in its usual form?",
     "O(n^2)",
     ["O(n)", "O(n log n)", "O(log n)"],
     "Every element is compared with every other element, so the work grows with the square of the input."),

    ("What is the average cost of looking up a key in a hash map?",
     "O(1)",
     ["O(n)", "O(log n)", "O(n^2)"],
     "The hash computes the bucket directly; the average case does not scan the other keys."),

    ("Which of these grows fastest as n becomes large?",
     "O(2^n)",
     ["O(n^2)", "O(n log n)", "O(n)"],
     "Exponential growth dwarfs every polynomial: each extra element doubles the work."),

    ("Which of these grows slowest as n becomes large?",
     "O(1)",
     ["O(log n)", "O(n)", "O(n log n)"],
     "Constant work never grows at all; everything else increases with n."),

    ("For large n, which is better?",
     "O(log n)",
     ["O(n)", "O(n log n)", "O(n^2)"],
     "Fewer steps at scale means a faster program; log n is the smallest of the three that still grows."),

    ("3n + 5 simplifies to which Big-O class?",
     "O(n)",
     ["O(3n)", "O(5)", "O(n^2)"],
     "Constants are dropped: multiplying every step by 3 does not change the shape of the growth."),

    ("n^2 + n simplifies to which Big-O class?",
     "O(n^2)",
     ["O(n)", "O(2n)", "O(n^3)"],
     "The largest term dominates; when n is a million, n^2 is a million times bigger than n."),

    ("Which class describes T(n) = 2T(n/2) + n, two recursive calls on half the input plus linear work?",
     "O(n log n)",
     ["O(n)", "O(log n)", "O(n^2)"],
     "Two halves with linear merge work at each of the log n levels gives n log n - the merge sort shape."),

    ("Which class describes T(n) = T(n - 1) + 1, one recursive call on n - 1 plus constant work?",
     "O(n)",
     ["O(log n)", "O(1)", "O(n^2)"],
     "Subtracting one instead of halving means n calls before the base case: the chain is linear."),

    ("How much extra space does copying a list of n items into a new list need?",
     "O(n)",
     ["O(1)", "O(log n)", "O(n^2)"],
     "The copy holds one extra slot per element, so the memory grows with the input."),

    ("How much extra space does reversing a list in place, with a temporary variable, need?",
     "O(1)",
     ["O(n)", "O(log n)", "O(n^2)"],
     "Only a couple of variables are needed no matter how long the list is."),

    ("Why is an O(2^n) algorithm usually unusable for n = 50?",
     "The number of steps is astronomically large",
     ["It needs too much source code", "It cannot be compiled", "It uses too many variables"],
     "2^50 is about a quadrillion steps; no machine finishes that in a human lifetime."),

    ("Roughly how many steps does an O(n^2) algorithm take for n = 1000?",
     "One million",
     ["One thousand", "Ten thousand", "One billion"],
     "n^2 with n = 1000 is 1000 x 1000 = 1 000 000 - noticeable but still fast."),

    ("Which pair is ordered from cheaper to more expensive?",
     "O(log n), O(n), O(n^2)",
     ["O(n), O(log n), O(1)", "O(n^2), O(n), O(log n)", "O(1), O(n^2), O(n)"],
     "Growth order runs constant, logarithmic, linear, n log n, quadratic, exponential."),

    ("Doubling the input of an O(n) algorithm does what to the work?",
     "It doubles",
     ["It stays the same", "It quadruples", "It grows by one"],
     "Linear means proportional: twice the input, twice the work."),

    ("Doubling the input of an O(n^2) algorithm does what to the work?",
     "It quadruples",
     ["It doubles", "It stays the same", "It grows by two"],
     "The input is squared, so doubling n multiplies the work by four."),

    ("What must be true before binary search can be used?",
     "The data must be sorted",
     ["The data must be unique", "The data must be numbers", "The data must fit in memory twice"],
     "Discarding half only works if the order tells you which half to keep."),

    ("Linear search finds the element at the first position. What is its best case?",
     "O(1)",
     ["O(n)", "O(log n)", "O(n^2)"],
     "The best case is a single comparison; Big-O usually quotes the worst case, which is O(n)."),

    ("Linear search never finds the element. What is its worst case?",
     "O(n)",
     ["O(1)", "O(log n)", "O(n^2)"],
     "Every element is inspected once before the answer is known."),

    ("Appending to a dynamic array is described as amortized O(1). What does amortized mean?",
     "Occasional expensive resizes averaged over many cheap appends",
     ["The operation is always instant", "The array never resizes", "The operation is O(n) every time"],
     "Most appends are constant; the rare resize copies everything, and the average over many appends stays constant."),

    ("Two algorithms solve the same problem: O(n log n) and O(n^2). For small n they feel the same. Why prefer the first?",
     "Its cost grows far more slowly as the input grows",
     ["It always uses less memory", "It has fewer lines of code", "It never needs sorting"],
     "At n = 10 000 the difference is roughly 130 000 steps against 100 000 000."),
]

# Codigo por linguagem: (starter, referencia)
PROBLEMS = [
    {
        "slug": "halving-steps",
        "title": "Halving Steps",
        "description": "Read n and print how many times you can halve it before it reaches 0 or below. "
                       "Start at n, replace it with n // 2 each step, and count the steps. "
                       "This is the shape of a binary search.",
        "hints": ["Count before or after halving, but be consistent.",
                  "n = 1 needs one step; n = 0 needs none."],
        "starter": {
            "python": "n = int(input())\nsteps = 0\nwhile n > 0:\n    steps += 1\nprint(steps)\n",
            "java": "import java.util.Scanner;\n\npublic class Main {\n    public static void main(String[] args) {\n        int n = Integer.parseInt(new Scanner(System.in).nextLine().trim());\n        int steps = 0;\n        while (n > 0) {\n            steps++;\n        }\n        System.out.println(steps);\n    }\n}\n",
            "csharp": "int n = int.Parse(Console.ReadLine()!);\nint steps = 0;\nwhile (n > 0)\n{\n    steps++;\n}\nConsole.WriteLine(steps);\n",
            "cpp": "#include <iostream>\n\nint main() {\n    long long n;\n    std::cin >> n;\n    int steps = 0;\n    while (n > 0) {\n        steps++;\n    }\n    std::cout << steps << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, BufRead};\n\nfn main() {\n    let mut line = String::new();\n    io::stdin().lock().read_line(&mut line).unwrap();\n    let mut n: i64 = line.trim().parse().unwrap();\n    let mut steps = 0;\n    while n > 0 {\n        steps += 1;\n    }\n    println!(\"{}\", steps);\n}\n",
        },
        "reference": {
            "python": "n = int(input())\nsteps = 0\nwhile n > 0:\n    n //= 2\n    steps += 1\nprint(steps)\n",
            "java": "import java.util.Scanner;\n\npublic class Main {\n    public static void main(String[] args) {\n        int n = Integer.parseInt(new Scanner(System.in).nextLine().trim());\n        int steps = 0;\n        while (n > 0) {\n            n /= 2;\n            steps++;\n        }\n        System.out.println(steps);\n    }\n}\n",
            "csharp": "int n = int.Parse(Console.ReadLine()!);\nint steps = 0;\nwhile (n > 0)\n{\n    n /= 2;\n    steps++;\n}\nConsole.WriteLine(steps);\n",
            "cpp": "#include <iostream>\n\nint main() {\n    long long n;\n    std::cin >> n;\n    int steps = 0;\n    while (n > 0) {\n        n /= 2;\n        steps++;\n    }\n    std::cout << steps << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, BufRead};\n\nfn main() {\n    let mut line = String::new();\n    io::stdin().lock().read_line(&mut line).unwrap();\n    let mut n: i64 = line.trim().parse().unwrap();\n    let mut steps = 0;\n    while n > 0 {\n        n /= 2;\n        steps += 1;\n    }\n    println!(\"{}\", steps);\n}\n",
        },
        "inputs": ["0\n", "1\n", "5\n", "10\n", "1000\n"],
    },
    {
        "slug": "pair-count",
        "title": "Pair Count",
        "description": "Read n and print how many unordered pairs of distinct items you can form from n items. "
                       "This is the work done by a loop that compares every item with every later item.",
        "hints": ["Each pair is chosen once, so divide the ordered count by two.",
                  "With n = 3 there are three pairs."],
        "starter": {
            "python": "n = int(input())\nprint(n * n)\n",
            "java": "import java.util.Scanner;\n\npublic class Main {\n    public static void main(String[] args) {\n        long n = Long.parseLong(new Scanner(System.in).nextLine().trim());\n        System.out.println(n * n);\n    }\n}\n",
            "csharp": "long n = long.Parse(Console.ReadLine()!);\nConsole.WriteLine(n * n);\n",
            "cpp": "#include <iostream>\n\nint main() {\n    long long n;\n    std::cin >> n;\n    std::cout << n * n << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, BufRead};\n\nfn main() {\n    let mut line = String::new();\n    io::stdin().lock().read_line(&mut line).unwrap();\n    let n: i64 = line.trim().parse().unwrap();\n    println!(\"{}\", n * n);\n}\n",
        },
        "reference": {
            "python": "n = int(input())\nprint(n * (n - 1) // 2)\n",
            "java": "import java.util.Scanner;\n\npublic class Main {\n    public static void main(String[] args) {\n        long n = Long.parseLong(new Scanner(System.in).nextLine().trim());\n        System.out.println(n * (n - 1) / 2);\n    }\n}\n",
            "csharp": "long n = long.Parse(Console.ReadLine()!);\nConsole.WriteLine(n * (n - 1) / 2);\n",
            "cpp": "#include <iostream>\n\nint main() {\n    long long n;\n    std::cin >> n;\n    std::cout << n * (n - 1) / 2 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, BufRead};\n\nfn main() {\n    let mut line = String::new();\n    io::stdin().lock().read_line(&mut line).unwrap();\n    let n: i64 = line.trim().parse().unwrap();\n    println!(\"{}\", n * (n - 1) / 2);\n}\n",
        },
        "inputs": ["1\n", "3\n", "10\n", "1000\n"],
    },
    {
        "slug": "sum-of-squares",
        "title": "Sum of Squares",
        "description": "Read n and print 1^2 + 2^2 + ... + n^2. A loop would take n steps; there is a closed "
                       "formula that takes a constant number of operations, which is the whole point of Big-O.",
        "hints": ["The closed form is n(n + 1)(2n + 1) / 6.",
                  "Use a 64-bit integer: n = 1000 gives a result above a billion."],
        "starter": {
            "python": "n = int(input())\ntotal = 0\nfor i in range(1, n + 1):\n    total += i * i\nprint(total)\n",
            "java": "import java.util.Scanner;\n\npublic class Main {\n    public static void main(String[] args) {\n        long n = Long.parseLong(new Scanner(System.in).nextLine().trim());\n        long total = 0;\n        for (long i = 1; i <= n; i++) total += i * i;\n        System.out.println(total);\n    }\n}\n",
            "csharp": "long n = long.Parse(Console.ReadLine()!);\nlong total = 0;\nfor (long i = 1; i <= n; i++) total += i * i;\nConsole.WriteLine(total);\n",
            "cpp": "#include <iostream>\n\nint main() {\n    long long n;\n    std::cin >> n;\n    long long total = 0;\n    for (long long i = 1; i <= n; i++) total += i * i;\n    std::cout << total << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, BufRead};\n\nfn main() {\n    let mut line = String::new();\n    io::stdin().lock().read_line(&mut line).unwrap();\n    let n: i64 = line.trim().parse().unwrap();\n    let mut total: i64 = 0;\n    for i in 1..=n {\n        total += i * i;\n    }\n    println!(\"{}\", total);\n}\n",
        },
        "reference": {
            "python": "n = int(input())\nprint(n * (n + 1) * (2 * n + 1) // 6)\n",
            "java": "import java.util.Scanner;\n\npublic class Main {\n    public static void main(String[] args) {\n        long n = Long.parseLong(new Scanner(System.in).nextLine().trim());\n        System.out.println(n * (n + 1) * (2 * n + 1) / 6);\n    }\n}\n",
            "csharp": "long n = long.Parse(Console.ReadLine()!);\nConsole.WriteLine(n * (n + 1) * (2 * n + 1) / 6);\n",
            "cpp": "#include <iostream>\n\nint main() {\n    long long n;\n    std::cin >> n;\n    std::cout << n * (n + 1) * (2 * n + 1) / 6 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, BufRead};\n\nfn main() {\n    let mut line = String::new();\n    io::stdin().lock().read_line(&mut line).unwrap();\n    let n: i64 = line.trim().parse().unwrap();\n    println!(\"{}\", n * (n + 1) * (2 * n + 1) / 6);\n}\n",
        },
        "inputs": ["0\n", "1\n", "3\n", "10\n", "1000\n"],
    },
]


def run_python(code: str, stdin: str) -> str | None:
    try:
        proc = subprocess.run([sys.executable, "-c", code], input=stdin,
                              capture_output=True, text=True, timeout=10)
    except subprocess.TimeoutExpired:
        return None
    return proc.stdout if proc.returncode == 0 else None


def build_theory(prefix: str, level_id: int) -> list[dict]:
    out = []
    for i, (prompt, correct, distractors, explanation) in enumerate(QUESTIONS):
        position = i % 4
        choices = list(distractors)
        choices.insert(position, correct)
        out.append({
            "id": f"{prefix}-{level_id}-t{i + 1}",
            "prompt": prompt,
            "choices": choices,
            "correctIndex": position,
            "explanation": explanation,
            "xpReward": 15,
        })
    return out


def build_problems(lang: str, prefix: str, level_id: int) -> list[dict]:
    out = []
    for index, spec in enumerate(PROBLEMS):
        cases = []
        for stdin in spec["inputs"]:
            expected = run_python(spec["reference"]["python"], stdin)
            if expected is None:
                raise SystemExit(f"referencia falhou: {spec['slug']} {stdin!r}")
            cases.append({"input": stdin, "expectedOutput": expected})

        # o maior caso fica oculto: a expectativa e derivada em execucao
        cases[-1] = {"input": spec["inputs"][-1], "hidden": True}

        out.append({
            "id": f"{prefix}-{level_id}-{index + 1}",
            "title": spec["title"],
            "description": spec["description"],
            "starterCode": spec["starter"][lang],
            "xpReward": 30,
            "testCases": cases,
            "hints": spec["hints"],
            "referenceSolution": spec["reference"][lang],
        })
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    for lang in LANGS:
        path = CONTENT / "levels" / f"{lang}.json"
        data = json.loads(path.read_text(encoding="utf-8"))

        level_id = level_id_for(lang)
        if any(level["id"] == level_id for level in data["levels"]):
            print(f"SKIP  {lang}: nivel {level_id} ja existe")
            continue

        data["levels"].append({
            "id": level_id,
            "title": LEVEL_TITLE,
            "description": LEVEL_DESCRIPTION,
            "xpReward": 130,
            "problems": build_problems(lang, PREFIX[lang], level_id),
            "theory": build_theory(PREFIX[lang], level_id),
        })

        print(f"OK    {lang}: nivel {level_id} com "
              f"{len(PROBLEMS)} problemas e {len(QUESTIONS)} questoes")

        if not args.dry_run:
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\n{'PLANO' if args.dry_run else 'APLICADO'}")


if __name__ == "__main__":
    main()
