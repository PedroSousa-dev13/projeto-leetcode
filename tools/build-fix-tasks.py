#!/usr/bin/env python3
"""Cria as tarefas de depuracao (`Kind: "fix"`) a partir de problemas ja verificados.

Porque assim: a solucao de referencia e os casos de teste sao os de um problema que
o `--verify` ja provou nas cinco linguagens. A unica coisa nova e o codigo de
arranque, que compila e corre mas esta errado. Nada de expectativas inventadas.

O `--selftest` verifica depois o invariante que interessa: em toda a tarefa `fix`,
o codigo de arranque TEM de falhar e a referencia TEM de passar.

Uso:
    python tools/build-fix-tasks.py --dry-run
    python tools/build-fix-tasks.py
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "CodeQuest" / "Content"

PY_LOOP = """n = int(input())
for i in range(1, n):
    print(i)
"""

PY_SUM = """values = input().split()[1:]
print(sum(map(int, values)))
"""

PY_PARITY = """n = int(input())
print("Even" if n % 2 == 1 else "Odd")
"""

CS_LOOP = """int n = int.Parse(Console.ReadLine());
for (int i = 1; i < n; i++) Console.WriteLine(i);
"""

CS_SUM = """int n = int.Parse(Console.ReadLine());
int total = 0;
for (int i = 1; i < n; i++) total += i;
Console.WriteLine(total);
"""

CS_PARITY = """int n = int.Parse(Console.ReadLine());
Console.WriteLine(n % 2 == 1 ? "Even" : "Odd");
"""

JAVA_LOOP = """import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int n = Integer.parseInt(new Scanner(System.in).nextLine());
        for (int i = 1; i < n; i++) System.out.println(i);
    }
}
"""

JAVA_PARITY = """import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int n = Integer.parseInt(new Scanner(System.in).nextLine());
        System.out.println(n % 2 == 1 ? "Even" : "Odd");
    }
}
"""

JAVA_SORT = """import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String[] parts = sc.nextLine().split(" ");
        int[] nums = new int[parts.length];
        for (int i = 0; i < parts.length; i++) nums[i] = Integer.parseInt(parts[i]);
        Arrays.sort(nums);
        StringBuilder sb = new StringBuilder();
        for (int i = nums.length - 1; i >= 0; i--) sb.append(nums[i]).append(' ');
        System.out.println(sb.toString().trim());
    }
}
"""

CPP_MAX = """#include <iostream>

int main() {
    long long x, best = 0;
    while (std::cin >> x) best = std::max(best, x);
    std::cout << best << std::endl;
    return 0;
}
"""

CPP_THREE = """#include <iostream>
#include <algorithm>

int main() {
    long long a, b, c;
    std::cin >> a >> b >> c;
    std::cout << std::max(a, b) << std::endl;
    return 0;
}
"""

RS_PARITY = """use std::io::{self, BufRead};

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

RS_COUNTDOWN = """use std::io::{self, BufRead};

fn main() {
    let mut line = String::new();
    io::stdin().lock().read_line(&mut line).unwrap();
    let n: i32 = line.trim().parse().unwrap();
    for x in (1..n).rev() {
        println!("{}", x);
    }
}
"""

# (ficheiro, id de origem, novo id, titulo, enunciado, codigo errado, pistas)
SPECS = [
    ("python", "py-4-1", "py-4-1-fix", "Fix the Count Up",
     "This loop prints 1 up to n-1. It should print every number from 1 to n, inclusive. "
     "Find the defect and repair it without rewriting the loop.",
     PY_LOOP,
     ["Look closely at where the range ends.", "The upper bound of a range is exclusive."]),

    ("python", "py-6-1", "py-6-1-fix", "Fix the Sum",
     "This program should add every number on the line, but the total is always short. "
     "Find the defect and repair it.",
     PY_SUM,
     ["Count how many values the slice keeps.", "A slice starting at 1 drops one element."]),

    ("python", "py-3-1", "py-3-1-fix", "Fix Even or Odd",
     "The labels are swapped: even numbers are reported as odd and the other way round. "
     "Repair the condition.",
     PY_PARITY,
     ["What does n % 2 == 0 mean?", "Check the remainder that an even number leaves."]),

    ("csharp", "cs-4-1", "cs-4-1-fix", "Fix the Count Up",
     "This loop stops one number too early. It should print every number from 1 to n, inclusive.",
     CS_LOOP,
     ["Look at the loop condition, not the body.", "<= and < differ by exactly one iteration."]),

    ("csharp", "cs-4-2", "cs-4-2-fix", "Fix the Sum to N",
     "The sum is always missing its last term. Repair the loop so it adds every number from 1 to n.",
     CS_SUM,
     ["Write the terms out for n = 3 and compare.", "The loop bound is the suspect."]),

    ("csharp", "cs-3-1", "cs-3-1-fix", "Fix Even or Odd",
     "The labels are inverted. Repair the condition so even numbers print Even.",
     CS_PARITY,
     ["Which remainder does an even number leave?", "The comparison operator is the defect."]),

    ("java", "java-4-1", "java-4-1-fix", "Fix the Count Up",
     "This loop stops one number too early. It should print every number from 1 to n, inclusive.",
     JAVA_LOOP,
     ["Look at the loop condition.", "Inclusive bounds use <=."]),

    ("java", "java-3-1", "java-3-1-fix", "Fix Even or Odd",
     "The labels are inverted. Repair the condition so even numbers print Even.",
     JAVA_PARITY,
     ["Which remainder does an even number leave?", "The comparison operator is the defect."]),

    ("java", "java-10-1", "java-10-1-fix", "Fix the Sort",
     "The numbers come out in descending order. They should come out ascending. "
     "The sort itself is correct — the defect is after it.",
     JAVA_SORT,
     ["Read the output loop, not the sort call.", "A descending walk over a sorted array reverses it."]),

    ("cpp", "cpp-6-2", "cpp-6-2-fix", "Fix the Biggest of the Line",
     "The program reports 0 whenever every number on the line is negative. Repair it.",
     CPP_MAX,
     ["What value does the accumulator start at?", "A maximum needs a starting point below every input."]),

    ("cpp", "cpp-3-2", "cpp-3-2-fix", "Fix the Largest of Three",
     "The program ignores one of its three inputs. Repair it.",
     CPP_THREE,
     ["Count how many values the maximum call receives.", "Three inputs need two nested comparisons."]),

    ("rust", "ps-3-1", "ps-3-1-fix", "Fix Even or Odd",
     "The labels are inverted. Repair the condition so even numbers print even.",
     RS_PARITY,
     ["Which remainder does an even number leave?", "The comparison operator is the defect."]),

    ("rust", "ps-4-1", "ps-4-1-fix", "Fix the Countdown",
     "The countdown skips both ends. It should print n down to 1, inclusive.",
     RS_COUNTDOWN,
     ["Look at the range, not the reversal.", "Rust ranges are half-open at the top."]),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    files = {name: CONTENT / "levels" / f"{name}.json" for name in {s[0] for s in SPECS}}
    data = {name: json.loads(path.read_text(encoding="utf-8")) for name, path in files.items()}

    by_id = {
        (name, p["id"]): (level, p)
        for name, doc in data.items()
        for level in doc["levels"]
        for p in level["problems"]
    }

    added = 0
    for lang, source_id, new_id, title, description, buggy, hints in SPECS:
        if (lang, new_id) in by_id:
            print(f"SKIP  {new_id}: ja existe")
            continue
        if (lang, source_id) not in by_id:
            print(f"FAIL  {new_id}: origem {source_id} nao encontrada em {lang}")
            continue

        level, source = by_id[(lang, source_id)]

        task = {
            "id": new_id,
            "title": title,
            "description": description,
            "starterCode": buggy,
            "xpReward": source["xpReward"],
            "kind": "fix",
            "testCases": [dict(c) for c in source["testCases"]],
            "hints": hints,
            "referenceSolution": source["referenceSolution"],
        }

        level["problems"].append(task)
        by_id[(lang, new_id)] = (level, task)
        added += 1
        print(f"OK    {new_id}: nivel {level['id']} de {lang} ({len(level['problems'])} problemas)")

    if not args.dry_run:
        for name, path in files.items():
            path.write_text(json.dumps(data[name], ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")

    print(f"\n{'PLANO' if args.dry_run else 'APLICADO'}: {added} tarefas fix")


if __name__ == "__main__":
    main()
