"""Modulo 7/7 — Dynamic Programming: 30 questoes de teoria e 3 problemas (5 linguagens)."""

THEORY = [
    ("What two properties make a problem suitable for dynamic programming?",
     "Overlapping subproblems and optimal substructure",
     ["A single answer and no recursion", "Sorted input and no duplicates", "A graph and a queue"],
     "Solving each subproblem once only pays off when subproblems repeat, and the optimum must be built from optima."),

    ("What does overlapping subproblems mean?",
     "The same smaller problem is needed more than once",
     ["The input has repeated values", "Two answers are equally good", "The problem has no base case"],
     "Caching the answer turns repeated work into a lookup."),

    ("What does optimal substructure mean?",
     "An optimal solution is built from optimal solutions of its subproblems",
     ["The input must be sorted", "Every subproblem has the same size", "Only one solution exists"],
     "It is what justifies reusing a subproblem's best answer inside the larger one."),

    ("What is memoisation?",
     "Caching results of a recursive function as they are computed",
     ["Sorting the input first", "Rewriting recursion as a loop", "Storing every possible input"],
     "Top-down dynamic programming keeps the recursion and adds a cache keyed by the subproblem."),

    ("What is tabulation?",
     "Filling a table bottom-up, starting from the base cases",
     ["Caching a recursive function", "Sorting the states", "Trying every permutation"],
     "Bottom-up dynamic programming computes each state once in an order where its dependencies already exist."),

    ("What is the difference between memoisation and tabulation in memory use?",
     "Memoisation may store only the states actually reached",
     ["Tabulation always uses less memory", "They use exactly the same memory", "Memoisation stores nothing"],
     "A table allocates every state, while a cache allocates only the ones the recursion visits."),

    ("What is the base case of the climbing-stairs recurrence?",
     "One way for one step and two ways for two steps",
     ["Zero ways for one step", "One way for every step", "Two ways for every step"],
     "Those are the smallest inputs, and the recurrence builds everything above them."),

    ("How many ways are there to climb three steps taking one or two at a time?",
     "Three",
     ["Two", "Four", "Five"],
     "The paths are 1+1+1, 1+2 and 2+1, which is why the count follows the Fibonacci pattern."),

    ("What does the coin-change problem ask for when it minimises the number of coins?",
     "The fewest coins whose values add up to the amount",
     ["The largest coin that fits", "The number of distinct coins", "The coins in sorted order"],
     "Each state is an amount, and the answer for an amount is one more than the best answer for amount minus a coin."),

    ("Why does a greedy choice fail for arbitrary coin systems?",
     "Taking the largest coin first can leave an amount that needs many small coins",
     ["Greedy is always correct", "Greedy uses too much memory", "Coins must be sorted"],
     "With coins 1, 3 and 4, making 6 greedily gives 4+1+1 while 3+3 uses two coins."),

    ("What is the state in the longest increasing subsequence problem?",
     "The length of the longest increasing subsequence ending at each position",
     ["The largest value seen so far", "The number of elements", "The position of the maximum"],
     "Ending at a position makes the recurrence local: extend any shorter subsequence with a smaller last value."),

    ("What is the cost of the simple quadratic solution for the longest increasing subsequence?",
     "O(n^2)",
     ["O(n)", "O(n log n)", "O(2^n)"],
     "Each position is compared with every earlier position, which is the double loop."),

    ("Which structure improves the longest increasing subsequence to O(n log n)?",
     "A sorted array of the smallest possible tail values, searched with binary search",
     ["A queue of values", "A hash set of values", "A stack of indices"],
     "Keeping the smallest tail for each length lets each new value be placed with a binary search."),

    ("What does the knapsack problem choose between?",
     "Taking an item for its value or leaving it behind for its weight",
     ["Sorting items by weight", "Splitting items into halves", "Removing the heaviest item"],
     "Each item is a decision, and the state is the remaining capacity."),

    ("What is the difference between the 0/1 knapsack and the fractional one?",
     "The fractional version may take part of an item, so a greedy choice is optimal there",
     ["They are the same problem", "The 0/1 version allows duplicates", "The fractional version forbids weights"],
     "Taking fractions removes the conflict that makes the 0/1 version need dynamic programming."),

    ("What does the edit-distance table measure?",
     "The fewest insertions, deletions and substitutions turning one string into another",
     ["The number of common letters", "The length difference", "The alphabet size"],
     "Each cell is the best of three neighbouring operations plus the cost of the current pair."),

    ("What does the first row of an edit-distance table represent?",
     "Turning an empty prefix into prefixes of the target, which costs one insertion each",
     ["Turning the whole string into nothing", "The common prefix length", "The alphabet order"],
     "The base cases encode how many operations are needed to build a prefix from nothing."),

    ("Why is the order of evaluation important in tabulation?",
     "A state can only be computed after the states it depends on",
     ["It makes the code shorter", "It avoids all memory use", "It allows parallel threads"],
     "Reading an unfilled cell would silently use a placeholder instead of the real answer."),

    ("What does space optimisation do in a dynamic programming table?",
     "Keeps only the rows or columns the next step needs",
     ["Stores every state twice", "Removes the base cases", "Sorts the table"],
     "When a row only depends on the previous one, older rows can be discarded."),

    ("What is the cost of computing Fibonacci numbers with memoisation?",
     "O(n)",
     ["O(2^n)", "O(log n)", "O(n^2)"],
     "Each value is computed once and reused, which removes the exponential branching of naive recursion."),

    ("What is the cost of naive recursive Fibonacci without memoisation?",
     "O(2^n)",
     ["O(n)", "O(n log n)", "O(1)"],
     "Each call branches into two more, so the same values are recomputed over and over."),

    ("What is the difference between dynamic programming and divide and conquer?",
     "Dynamic programming reuses overlapping subproblems, divide and conquer does not",
     ["Divide and conquer never recurses", "Dynamic programming cannot be recursive", "They are the same technique"],
     "Mergesort's halves are independent; a DP state is shared between branches."),

    ("What is the state in the climbing-stairs problem?",
     "The number of ways to reach each step",
     ["The number of steps taken", "The largest jump", "The parity of the step"],
     "Ways to reach step i is the sum of the ways to reach the two steps below it."),

    ("Why does a DP table for coin change start with zero coins for amount zero?",
     "An amount of zero needs no coins, which anchors every later value",
     ["Zero is the largest value", "The table must start at one", "Coins cannot make zero"],
     "Without that base case every later cell would inherit a meaningless value."),

    ("What does it mean when a DP state is unreachable?",
     "Its value stays at the initial sentinel, such as infinity",
     ["It is computed as zero", "It is removed from the table", "It becomes the answer"],
     "The sentinel signals that no combination of choices reaches that state."),

    ("How many states does the 0/1 knapsack table have?",
     "One per item and capacity pair",
     ["One per item", "One per capacity", "One per pair of items"],
     "Each item adds a row and each capacity a column, so the table is items times capacity."),

    ("What is the cost of the knapsack table?",
     "O(items * capacity)",
     ["O(items + capacity)", "O(items^2)", "O(capacity)"],
     "Every cell is filled once with constant work, and there is one cell per item and capacity pair."),

    ("Why does a recurrence need a well-defined order of states?",
     "Otherwise it is unclear whether a value is final or still a placeholder",
     ["States must be sorted by value", "It avoids using memory", "It removes the base case"],
     "A defined order is what turns a mathematical recurrence into a correct algorithm."),

    ("What does it mean to reconstruct the solution from a DP table?",
     "Walk back through the decisions that produced the final value",
     ["Sort the table", "Copy the last row", "Delete the table"],
     "The stored values say how good each state is; the choices say how it was reached."),

    ("Why must the capacity loop run downwards when the 0/1 knapsack is compressed to one row?",
     "So the same item is never taken twice in one pass",
     ["So the row stays sorted", "So the base case is reached first", "So memory grows with capacity"],
     "Running upwards would read a cell already rewritten in this pass, which quietly turns the problem into the fractional one."),
]

PROBLEMS = [
    {
        "title": "Climbing Stairs",
        "description": (
            "Read n, the number of steps, and print how many different ways there are to reach the top when "
            "each move climbs one or two steps. The number of ways to reach step i is the sum of the ways to "
            "reach steps i-1 and i-2, so two running values are enough."
        ),
        "hints": [
            "One step has one way and two steps have two ways; those are the base cases.",
            "You only need the last two values, not the whole table.",
        ],
        "inputs": ["1\n", "2\n", "3\n", "5\n", "10\n"],
        "starter": {
            "python": "import sys\n\nn = int(sys.stdin.read().split()[0])\n# TODO: count the ways with two running values\nprint(0)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        // TODO: count the ways with two running values\n        System.out.println(0);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\n// TODO: count the ways with two running values\nConsole.WriteLine(0);\n",
            "cpp": "#include <iostream>\n\nint main() {\n    int n;\n    std::cin >> n;\n    // TODO: count the ways with two running values\n    std::cout << 0 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let n: i64 = input.split_whitespace().next().unwrap().parse().unwrap();\n    // TODO: count the ways with two running values\n    println!(\"0\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "n = int(sys.stdin.read().split()[0])\n"
                "if n <= 2:\n"
                "    print(n)\n"
                "else:\n"
                "    previous, current = 1, 2\n"
                "    for _ in range(3, n + 1):\n"
                "        previous, current = current, previous + current\n"
                "    print(current)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        if (n <= 2) {\n"
                "            System.out.println(n);\n"
                "            return;\n"
                "        }\n"
                "        long previous = 1, current = 2;\n"
                "        for (int step = 3; step <= n; step++) {\n"
                "            long next = previous + current;\n"
                "            previous = current;\n"
                "            current = next;\n"
                "        }\n"
                "        System.out.println(current);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "if (n <= 2)\n"
                "{\n"
                "    Console.WriteLine(n);\n"
                "    return;\n"
                "}\n"
                "long previous = 1, current = 2;\n"
                "for (int step = 3; step <= n; step++)\n"
                "{\n"
                "    long next = previous + current;\n"
                "    previous = current;\n"
                "    current = next;\n"
                "}\n"
                "Console.WriteLine(current);\n"
            ),
            "cpp": (
                "#include <iostream>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    if (n <= 2) {\n"
                "        std::cout << n << std::endl;\n"
                "        return 0;\n"
                "    }\n"
                "    long long previous = 1, current = 2;\n"
                "    for (int step = 3; step <= n; step++) {\n"
                "        long long next = previous + current;\n"
                "        previous = current;\n"
                "        current = next;\n"
                "    }\n"
                "    std::cout << current << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let n: i64 = input.split_whitespace().next().unwrap().parse().unwrap();\n"
                "    if n <= 2 {\n"
                "        println!(\"{}\", n);\n"
                "        return;\n"
                "    }\n"
                "    let mut previous: i64 = 1;\n"
                "    let mut current: i64 = 2;\n"
                "    for _ in 3..=n {\n"
                "        let next = previous + current;\n"
                "        previous = current;\n"
                "        current = next;\n"
                "    }\n"
                "    println!(\"{}\", current);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Coin Change",
        "description": (
            "Read an amount, then k, then k coin values. Print the fewest coins whose values add up to the "
            "amount exactly, or -1 when no combination reaches it. Build a table where each cell is the best "
            "answer for that amount, extending it with every coin."
        ),
        "hints": [
            "The answer for amount zero is zero coins; every other amount starts unreachable.",
            "For each amount, try every coin that fits and keep the smallest count plus one.",
        ],
        "inputs": [
            "11 3\n1 2 5\n",
            "3 1\n2\n",
            "0 1\n1\n",
            "7 3\n2 4 6\n",
            "27 3\n1 5 10\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\namount = int(data[0])\nk = int(data[1])\ncoins = [int(x) for x in data[2:2 + k]]\n# TODO: fill the table of best answers per amount\nprint(-1)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int amount = sc.nextInt();\n        int k = sc.nextInt();\n        int[] coins = new int[k];\n        for (int i = 0; i < k; i++) coins[i] = sc.nextInt();\n        // TODO: fill the table of best answers per amount\n        System.out.println(-1);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint amount = int.Parse(tokens[0]);\nint k = int.Parse(tokens[1]);\nvar coins = tokens.Skip(2).Take(k).Select(int.Parse).ToArray();\n// TODO: fill the table of best answers per amount\nConsole.WriteLine(-1);\n",
            "cpp": "#include <iostream>\n#include <vector>\n\nint main() {\n    int amount, k;\n    std::cin >> amount >> k;\n    std::vector<int> coins(k);\n    for (int i = 0; i < k; i++) std::cin >> coins[i];\n    // TODO: fill the table of best answers per amount\n    std::cout << -1 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let amount: usize = it.next().unwrap().parse().unwrap();\n    let k: usize = it.next().unwrap().parse().unwrap();\n    let coins: Vec<usize> = (0..k).map(|_| it.next().unwrap().parse().unwrap()).collect();\n    // TODO: fill the table of best answers per amount\n    println!(\"-1\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "amount = int(data[0])\n"
                "k = int(data[1])\n"
                "coins = [int(x) for x in data[2:2 + k]]\n"
                "infinity = amount + 1\n"
                "best = [0] + [infinity] * amount\n"
                "for value in range(1, amount + 1):\n"
                "    for coin in coins:\n"
                "        if coin <= value and best[value - coin] + 1 < best[value]:\n"
                "            best[value] = best[value - coin] + 1\n"
                "print(-1 if best[amount] == infinity else best[amount])\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int amount = sc.nextInt();\n"
                "        int k = sc.nextInt();\n"
                "        int[] coins = new int[k];\n"
                "        for (int i = 0; i < k; i++) coins[i] = sc.nextInt();\n"
                "        int infinity = amount + 1;\n"
                "        int[] best = new int[amount + 1];\n"
                "        Arrays.fill(best, infinity);\n"
                "        best[0] = 0;\n"
                "        for (int value = 1; value <= amount; value++) {\n"
                "            for (int coin : coins) {\n"
                "                if (coin <= value && best[value - coin] + 1 < best[value]) {\n"
                "                    best[value] = best[value - coin] + 1;\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "        System.out.println(best[amount] == infinity ? -1 : best[amount]);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int amount = int.Parse(tokens[0]);\n"
                "int k = int.Parse(tokens[1]);\n"
                "var coins = tokens.Skip(2).Take(k).Select(int.Parse).ToArray();\n"
                "int infinity = amount + 1;\n"
                "var best = Enumerable.Repeat(infinity, amount + 1).ToArray();\n"
                "best[0] = 0;\n"
                "for (int value = 1; value <= amount; value++)\n"
                "{\n"
                "    foreach (int coin in coins)\n"
                "    {\n"
                "        if (coin <= value && best[value - coin] + 1 < best[value])\n"
                "        {\n"
                "            best[value] = best[value - coin] + 1;\n"
                "        }\n"
                "    }\n"
                "}\n"
                "Console.WriteLine(best[amount] == infinity ? -1 : best[amount]);\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int amount, k;\n"
                "    std::cin >> amount >> k;\n"
                "    std::vector<int> coins(k);\n"
                "    for (int i = 0; i < k; i++) std::cin >> coins[i];\n"
                "    int infinity = amount + 1;\n"
                "    std::vector<int> best(amount + 1, infinity);\n"
                "    best[0] = 0;\n"
                "    for (int value = 1; value <= amount; value++) {\n"
                "        for (int coin : coins) {\n"
                "            if (coin <= value && best[value - coin] + 1 < best[value]) {\n"
                "                best[value] = best[value - coin] + 1;\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    std::cout << (best[amount] == infinity ? -1 : best[amount]) << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let amount: usize = it.next().unwrap().parse().unwrap();\n"
                "    let k: usize = it.next().unwrap().parse().unwrap();\n"
                "    let coins: Vec<usize> = (0..k).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    let infinity = amount + 1;\n"
                "    let mut best = vec![infinity; amount + 1];\n"
                "    best[0] = 0;\n"
                "    for value in 1..=amount {\n"
                "        for &coin in coins.iter() {\n"
                "            if coin <= value && best[value - coin] + 1 < best[value] {\n"
                "                best[value] = best[value - coin] + 1;\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", if best[amount] == infinity { -1 } else { best[amount] as i64 });\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Longest Increasing Subsequence",
        "description": (
            "Read n followed by n integers and print the length of the longest strictly increasing "
            "subsequence, counting elements in their original order but not necessarily next to each other. "
            "The state is the length of the best subsequence ending at each position."
        ),
        "hints": [
            "For each position, look back at every earlier position holding a smaller value.",
            "The answer is the largest value in the table, not the value in the last cell.",
        ],
        "inputs": [
            "5\n1 3 2 4 5\n",
            "4\n4 3 2 1\n",
            "1\n7\n",
            "6\n10 9 2 5 3 7\n",
            "8\n1 2 3 4 5 6 7 8\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nvalues = [int(x) for x in data[1:1 + n]]\n# TODO: fill the table of best lengths ending at each position\nprint(0)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int[] values = new int[n];\n        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n        // TODO: fill the table of best lengths ending at each position\n        System.out.println(0);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nvar values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n// TODO: fill the table of best lengths ending at each position\nConsole.WriteLine(0);\n",
            "cpp": "#include <iostream>\n#include <vector>\n\nint main() {\n    int n;\n    std::cin >> n;\n    std::vector<int> values(n);\n    for (int i = 0; i < n; i++) std::cin >> values[i];\n    // TODO: fill the table of best lengths ending at each position\n    std::cout << 0 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n    // TODO: fill the table of best lengths ending at each position\n    println!(\"0\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(x) for x in data[1:1 + n]]\n"
                "best = [1] * n\n"
                "for i in range(n):\n"
                "    for j in range(i):\n"
                "        if values[j] < values[i] and best[j] + 1 > best[i]:\n"
                "            best[i] = best[j] + 1\n"
                "print(max(best))\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[] values = new int[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n"
                "        int[] best = new int[n];\n"
                "        Arrays.fill(best, 1);\n"
                "        int answer = 1;\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            for (int j = 0; j < i; j++) {\n"
                "                if (values[j] < values[i] && best[j] + 1 > best[i]) {\n"
                "                    best[i] = best[j] + 1;\n"
                "                }\n"
                "            }\n"
                "            answer = Math.max(answer, best[i]);\n"
                "        }\n"
                "        System.out.println(answer);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n"
                "var best = Enumerable.Repeat(1, n).ToArray();\n"
                "int answer = 1;\n"
                "for (int i = 0; i < n; i++)\n"
                "{\n"
                "    for (int j = 0; j < i; j++)\n"
                "    {\n"
                "        if (values[j] < values[i] && best[j] + 1 > best[i])\n"
                "        {\n"
                "            best[i] = best[j] + 1;\n"
                "        }\n"
                "    }\n"
                "    answer = Math.Max(answer, best[i]);\n"
                "}\n"
                "Console.WriteLine(answer);\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <algorithm>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<int> values(n);\n"
                "    for (int i = 0; i < n; i++) std::cin >> values[i];\n"
                "    std::vector<int> best(n, 1);\n"
                "    int answer = 1;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        for (int j = 0; j < i; j++) {\n"
                "            if (values[j] < values[i] && best[j] + 1 > best[i]) {\n"
                "                best[i] = best[j] + 1;\n"
                "            }\n"
                "        }\n"
                "        answer = std::max(answer, best[i]);\n"
                "    }\n"
                "    std::cout << answer << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let n: usize = it.next().unwrap().parse().unwrap();\n"
                "    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n"
                "    let mut best = vec![1i64; n];\n"
                "    let mut answer: i64 = 1;\n"
                "    for i in 0..n {\n"
                "        for j in 0..i {\n"
                "            if values[j] < values[i] && best[j] + 1 > best[i] {\n"
                "                best[i] = best[j] + 1;\n"
                "            }\n"
                "        }\n"
                "        answer = answer.max(best[i]);\n"
                "    }\n"
                "    println!(\"{}\", answer);\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "dp",
    "title": "Dynamic Programming",
    "description": (
        "Solve each subproblem once and remember the answer. Stairs, coin change and the longest "
        "increasing subsequence are the same idea wearing three different coats."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}
