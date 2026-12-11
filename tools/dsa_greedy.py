"""Modulo Greedy / Dividir e Conquistar: 30 questoes de teoria e 3 problemas (5 linguagens).

O eixo: escolha gulosa (propriedade da escolha gulosa, subestrutura otima,
argumento de troca), onde o greedy falha (mochila 0/1, sistemas de moedas nao
canonicos) e dividir e conquistar (dividir, resolver, combinar; merge sort;
pesquisa binaria; potencia por quadrado; par mais proximo; contagem de
inversoes; arvore de recursao; teorema mestre).

Problemas: selecao de atividades (greedy classico), minimo de plataformas
(greedy com duas linhas temporais) e potencia modular (dividir e conquistar por
quadrado-e-multiplica).

Formato de cada questao: (enunciado, resposta certa, [3 distratores],
explicacao).
"""

THEORY = [
    ("What is a greedy algorithm?",
     "It builds the solution step by step, always taking the best option available at that moment",
     ["It tries every combination and keeps the best one",
      "It splits the problem into smaller copies of itself",
      "It starts from the answer and works backwards"],
     "Each choice is final: nothing is revisited, which is why the local option has to be safe."),

    ("Which two properties make a greedy rule correct?",
     "The greedy choice property and optimal substructure",
     ["Overlapping subproblems and memoisation",
      "A sorted input and a divide step",
      "A base case and a recurrence"],
     "Without the first, the first step can already be wrong; without the second, a good first step still cannot be finished."),

    ("What does optimal substructure mean?",
     "An optimal solution is built from optimal solutions to its subproblems",
     ["The input arrives already sorted",
      "Each step must look ahead at every remaining option",
      "The problem has exactly one optimal answer"],
     "Substructure is the licence to decide one piece at a time without losing the best whole."),

    ("What is the exchange argument?",
     "A proof that swapping any other first choice for the greedy one cannot improve the result",
     ["A loop that swaps neighbours until the sequence is sorted",
      "A way to trade elements between two arrays of equal size",
      "A proof that averages two answers to get a third"],
     "The exchange shows the greedy step is safe, not merely convenient."),

    ("Which of these problems is solved greedily?",
     "Choosing the activity that finishes earliest among those still compatible",
     ["0/1 knapsack with arbitrary weights",
      "Longest common subsequence",
      "Edit distance between two words"],
     "The other three are dynamic programming: the subproblems overlap, so greedy cannot see the whole picture."),

    ("Why does greedy fail on the 0/1 knapsack?",
     "A locally best item can block a better combination of lighter items",
     ["The weights cannot be put in order",
      "The values are too small to compare",
      "It needs a priority queue to work at all"],
     "Taking the best density first can fill the bag in a way that no later item can improve."),

    ("What is the first step of activity selection?",
     "Sort the activities by finishing time",
     ["Sort the activities by starting time",
      "Sort the activities by duration",
      "Sort the activities by value"],
     "Finishing earliest leaves the most room for everything that comes after."),

    ("When does greedy coin change return the fewest coins?",
     "When the smallest fitting coin is always at least as good as any combination below it",
     ["Always, whatever the denominations are",
      "Only when every denomination divides the next",
      "Never; coin change is always dynamic programming"],
     "Canonical systems make the shortcut safe; others need the full table."),

    ("What is divide and conquer?",
     "Split the problem into smaller copies of itself, solve them, and combine the answers",
     ["Take the best local option at every step",
      "Try all possible orders and keep the best",
      "Reduce the problem to a search on a graph"],
     "The three phases - divide, conquer, combine - are the whole shape of the technique."),

    ("What are the three phases of divide and conquer, in order?",
     "Divide, conquer, combine",
     ["Sort, scan, print",
      "Split, hash, reduce",
      "Divide, explore, prune"],
     "Exploring and pruning belong to search; divide and conquer solves both halves the same way."),

    ("Which classic sort is divide and conquer?",
     "Merge sort",
     ["Insertion sort",
      "Selection sort",
      "Bubble sort"],
     "Merge sort splits in half, sorts each half, and merges; the others work in place on the whole sequence."),

    ("What is the base case of a recursion for?",
     "To stop when the piece is small enough to answer directly",
     ["To choose the pivot element",
      "To decide which half to keep",
      "To count the total number of steps"],
     "Without a base case the division never ends; with it, the direct answer is the seed."),

    ("What does the combine phase of merge sort do?",
     "Merges two sorted halves into one sorted sequence",
     ["Picks a pivot and partitions around it",
      "Swaps neighbouring pairs until sorted",
      "Counts the elements in each half"],
     "Both halves are already ordered, so one pass with two pointers produces the whole."),

    ("Why is the merge of two sorted halves linear?",
     "Each step advances the pointer in one of the two halves",
     ["Both halves are already the final answer",
      "The two halves always have the same length",
      "Merging runs on a background thread"],
     "Every comparison consumes one element, so the number of steps equals the number of elements."),

    ("What does the master theorem describe?",
     "How the running time of a divide-and-conquer recurrence behaves",
     ["Which pivot produces the most balanced partition",
      "The maximum depth of any recursion",
      "How to sort without comparisons"],
     "The recurrence says how the work splits; the theorem turns it into a cost."),

    ("A recurrence of T(n) = 2T(n/2) + O(n) describes the cost of which algorithm?",
     "Merge sort",
     ["Binary search",
      "Insertion into a sorted array",
      "Naive recursive Fibonacci"],
     "Two halves plus a linear merge is exactly the merge sort shape."),

    ("What does binary search divide?",
     "The range of positions that could still hold the target",
     ["The array into two halves that are both searched",
      "The comparisons into two separate passes",
      "The problem into independent subproblems"],
     "Only one half survives each step, which is where the logarithm comes from."),

    ("Which computation is done by square-and-multiply?",
     "A large power with a logarithmic number of multiplications",
     ["A square root to many decimal places",
      "A test for whether a number is a perfect square",
      "A count of the divisors of a number"],
     "Halving the exponent each squaring is divide and conquer applied to arithmetic."),

    ("What does modular exponentiation avoid?",
     "Numbers that grow beyond any useful size during the calculation",
     ["Negative exponents",
      "The need for the base to be prime",
      "Division by zero"],
     "The modulus is applied at every step, so the operands never leave a fixed range."),

    ("What is the closest pair of points problem?",
     "Finding the two nearest points among a set in the plane",
     ["Grouping the points by their coordinates",
      "Finding a pair whose distance equals a given value",
      "Counting how many pairs share an x coordinate"],
     "The clever part is the combine: only a narrow strip beside the dividing line needs checking."),

    ("What makes the combine step of closest pair work?",
     "Only points within the current best distance of the dividing line need checking",
     ["Both halves are re-sorted by y on every merge",
      "Every pair is compared one final time",
      "The points are rounded to integers"],
     "Better than the best half-pair is impossible outside the strip, so the strip is all the combine sees."),

    ("What does inversion counting measure?",
     "How far a sequence is from being sorted, counted in pairs that are out of order",
     ["How many times each value appears",
      "The number of distinct values",
      "The length of the longest run"],
     "Each inversion is a pair that a sort would have to swap relative to each other."),

    ("Which sort's combine step can count inversions as it runs?",
     "Merge sort",
     ["Quick sort",
      "Heap sort",
      "Counting sort by key alone"],
     "While merging, every element taken from the right half before the left one is an inversion."),

    ("What is tail recursion?",
     "A recursion whose last action is the recursive call, so no work waits for it to return",
     ["A recursion that calls itself twice",
      "A recursion with no base case",
      "A recursion that only works on lists"],
     "Nothing is pending, so the current frame can be replaced instead of stacked."),

    ("Why can a compiler turn tail recursion into a loop?",
     "No pending work remains, so the stack frame can be reused",
     ["It detects the pattern and caches the answer",
      "The recursion is bounded by a constant",
      "Each call is independent of the previous one"],
     "A loop that updates the parameters expresses exactly the same steps."),

    ("What separates greedy from dynamic programming?",
     "Greedy commits to each choice; dynamic programming keeps every viable choice alive",
     ["Greedy is recursive and dynamic programming is not",
      "Dynamic programming always runs faster",
      "Greedy needs the input sorted and dynamic programming does not"],
     "One decision per step versus one table per subproblem: that is the whole difference."),

    ("When is divide and conquer the wrong tool?",
     "When the subproblems share pieces, so the same work is done twice",
     ["When the input is too large to sort",
      "When the answer is a single number",
      "When the combine step is cheap"],
     "Shared pieces mean overlapping subproblems, which is the case for dynamic programming instead."),

    ("What does the recursion tree show?",
     "The size of each subproblem and how the work is distributed across the levels",
     ["The exact number of comparisons at runtime",
      "The order in which values are printed",
      "The memory layout of the call stack"],
     "The tree turns the recurrence into a picture: cost per level times number of levels."),

    ("Which problem is the greedy classic with deadlines?",
     "Choosing jobs by profit, each before its deadline",
     ["Running the shortest job last",
      "Giving every job the same time slice",
      "Starting every job at the same time"],
     "Pick the best job that still fits a free slot before its deadline; the slot, not the order, is the resource."),

    ("What does a fractional knapsack allow that a 0/1 knapsack does not?",
     "Taking part of an item",
     ["Taking the items in any order",
      "Skipping the lightest item",
      "Carrying more than the capacity"],
     "Fractions make the density order safe: taking the best density first never blocks a better whole."),
]

PROBLEMS = [
    {
        "title": "Activity Selection",
        "description": (
            "Read N, then N intervals given as 'start end' on separate lines. Two intervals "
            "overlap when one starts before the other ends; touching endpoints do not overlap. "
            "Choose the largest set of intervals that do not overlap and print how many were "
            "chosen. The classic sweep: order by finishing time and take each interval that "
            "starts after the last one taken."
        ),
        "inputs": [
            "3\n1 3\n2 5\n4 6\n",
            "4\n1 2\n3 4\n0 6\n5 7\n",
            "2\n5 9\n1 2\n",
        ],
        "hints": [
            "Sort the intervals by their end",
            "Keep the first interval that starts at or after the end of the last one taken",
            "The count of kept intervals is the answer",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "intervals = []\n"
                "for i in range(n):\n"
                "    start = int(data[1 + 2 * i])\n"
                "    end = int(data[2 + 2 * i])\n"
                "    intervals.append((start, end))\n"
                "# TODO: sweep by finishing time and print the count\n"
                "print(0)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[][] intervals = new int[n][2];\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            intervals[i][0] = sc.nextInt();\n"
                "            intervals[i][1] = sc.nextInt();\n"
                "        }\n"
                "        // TODO: sweep by finishing time and print the count\n"
                "        System.out.println(0);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split(\" \\n\".ToCharArray(), StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var intervals = new List<(int start, int end)>();\n"
                "for (int i = 0; i < n; i++)\n"
                "    intervals.Add((int.Parse(tokens[1 + 2 * i]), int.Parse(tokens[2 + 2 * i])));\n"
                "// TODO: sweep by finishing time and print the count\n"
                "Console.WriteLine(0);\n"
            ),
            "cpp": (
                "#include <algorithm>\n"
                "#include <iostream>\n"
                "#include <utility>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<std::pair<long long, long long>> intervals(n);\n"
                "    for (auto& iv : intervals) std::cin >> iv.first >> iv.second;\n"
                "    // TODO: sweep by finishing time and print the count\n"
                "    std::cout << 0 << \"\\n\";\n"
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
                "    let mut intervals: Vec<(i64, i64)> = (0..n)\n"
                "        .map(|_| (\n"
                "            it.next().unwrap().parse().unwrap(),\n"
                "            it.next().unwrap().parse().unwrap(),\n"
                "        ))\n"
                "        .collect();\n"
                "    // TODO: sweep by finishing time and print the count\n"
                "    println!(\"0\");\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "intervals = []\n"
                "for i in range(n):\n"
                "    start = int(data[1 + 2 * i])\n"
                "    end = int(data[2 + 2 * i])\n"
                "    intervals.append((start, end))\n"
                "intervals.sort(key=lambda iv: iv[1])\n"
                "count = 0\n"
                "last_end = None\n"
                "for start, end in intervals:\n"
                "    if last_end is None or start >= last_end:\n"
                "        count += 1\n"
                "        last_end = end\n"
                "print(count)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[][] intervals = new int[n][2];\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            intervals[i][0] = sc.nextInt();\n"
                "            intervals[i][1] = sc.nextInt();\n"
                "        }\n"
                "        Arrays.sort(intervals, (a, b) -> Integer.compare(a[1], b[1]));\n"
                "        int count = 0;\n"
                "        long lastEnd = Long.MIN_VALUE;\n"
                "        for (int[] iv : intervals) {\n"
                "            if (iv[0] >= lastEnd) {\n"
                "                count++;\n"
                "                lastEnd = iv[1];\n"
                "            }\n"
                "        }\n"
                "        System.out.println(count);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split(\" \\n\".ToCharArray(), StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var intervals = new List<(long start, long end)>();\n"
                "for (int i = 0; i < n; i++)\n"
                "    intervals.Add((long.Parse(tokens[1 + 2 * i]), long.Parse(tokens[2 + 2 * i])));\n"
                "intervals.Sort((a, b) => a.end.CompareTo(b.end));\n"
                "long count = 0;\n"
                "long lastEnd = long.MinValue;\n"
                "foreach (var iv in intervals)\n"
                "{\n"
                "    if (iv.start >= lastEnd)\n"
                "    {\n"
                "        count++;\n"
                "        lastEnd = iv.end;\n"
                "    }\n"
                "}\n"
                "Console.WriteLine(count);\n"
            ),
            "cpp": (
                "#include <algorithm>\n"
                "#include <iostream>\n"
                "#include <utility>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<std::pair<long long, long long>> intervals(n);\n"
                "    for (auto& iv : intervals) std::cin >> iv.first >> iv.second;\n"
                "    std::sort(intervals.begin(), intervals.end(),\n"
                "        [](const std::pair<long long, long long>& a,\n"
                "           const std::pair<long long, long long>& b) { return a.second < b.second; });\n"
                "    long long count = 0;\n"
                "    long long lastEnd = -1;\n"
                "    bool first = true;\n"
                "    for (const auto& iv : intervals) {\n"
                "        if (first || iv.first >= lastEnd) {\n"
                "            count++;\n"
                "            lastEnd = iv.second;\n"
                "            first = false;\n"
                "        }\n"
                "    }\n"
                "    std::cout << count << \"\\n\";\n"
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
                "    let mut intervals: Vec<(i64, i64)> = (0..n)\n"
                "        .map(|_| (\n"
                "            it.next().unwrap().parse().unwrap(),\n"
                "            it.next().unwrap().parse().unwrap(),\n"
                "        ))\n"
                "        .collect();\n"
                "    intervals.sort_by_key(|iv| iv.1);\n"
                "    let mut count: i64 = 0;\n"
                "    let mut last_end = i64::MIN;\n"
                "    for (start, end) in intervals {\n"
                "        if start >= last_end {\n"
                "            count += 1;\n"
                "            last_end = end;\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", count);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Fewest Platforms",
        "description": (
            "Read N, then a line with N arrival times, then a line with N departure times, "
            "given as four-digit clock values (arrival strictly before departure). A train "
            "occupies a platform from its arrival to its departure. Print the smallest number "
            "of platforms that serves every train without any train waiting for a free one."
        ),
        "inputs": [
            "3\n0900 0940 0950\n0910 1200 1120\n",
            "2\n1000 1010\n1020 1030\n",
            "4\n0900 0940 0950 1100\n0910 1200 1120 1130\n",
        ],
        "hints": [
            "Sort the arrivals and the departures, each on its own",
            "Walk both lists at once: an arrival before the next departure needs a new platform",
            "The peak of the running count is the answer",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "arrivals = [int(v) for v in data[1:1 + n]]\n"
                "departures = [int(v) for v in data[1 + n:1 + 2 * n]]\n"
                "# TODO: walk both sorted lists and print the peak\n"
                "print(0)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[] arrivals = new int[n];\n"
                "        int[] departures = new int[n];\n"
                "        for (int i = 0; i < n; i++) arrivals[i] = sc.nextInt();\n"
                "        for (int i = 0; i < n; i++) departures[i] = sc.nextInt();\n"
                "        // TODO: walk both sorted lists and print the peak\n"
                "        System.out.println(0);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split(\" \\n\".ToCharArray(), StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var arrivals = tokens.Skip(1).Take(n).Select(int.Parse).ToList();\n"
                "var departures = tokens.Skip(1 + n).Take(n).Select(int.Parse).ToList();\n"
                "// TODO: walk both sorted lists and print the peak\n"
                "Console.WriteLine(0);\n"
            ),
            "cpp": (
                "#include <algorithm>\n"
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<long long> arrivals(n), departures(n);\n"
                "    for (auto& v : arrivals) std::cin >> v;\n"
                "    for (auto& v : departures) std::cin >> v;\n"
                "    // TODO: walk both sorted lists and print the peak\n"
                "    std::cout << 0 << \"\\n\";\n"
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
                "    let arrivals: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    let departures: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    // TODO: walk both sorted lists and print the peak\n"
                "    println!(\"0\");\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "arrivals = [int(v) for v in data[1:1 + n]]\n"
                "departures = [int(v) for v in data[1 + n:1 + 2 * n]]\n"
                "arrivals.sort()\n"
                "departures.sort()\n"
                "used = 0\n"
                "peak = 0\n"
                "i = j = 0\n"
                "while i < n:\n"
                "    if j < n and departures[j] < arrivals[i]:\n"
                "        used -= 1\n"
                "        j += 1\n"
                "    else:\n"
                "        used += 1\n"
                "        i += 1\n"
                "        peak = max(peak, used)\n"
                "print(peak)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[] arrivals = new int[n];\n"
                "        int[] departures = new int[n];\n"
                "        for (int i = 0; i < n; i++) arrivals[i] = sc.nextInt();\n"
                "        for (int i = 0; i < n; i++) departures[i] = sc.nextInt();\n"
                "        Arrays.sort(arrivals);\n"
                "        Arrays.sort(departures);\n"
                "        int used = 0;\n"
                "        int peak = 0;\n"
                "        int i = 0;\n"
                "        int j = 0;\n"
                "        while (i < n) {\n"
                "            if (j < n && departures[j] < arrivals[i]) {\n"
                "                used--;\n"
                "                j++;\n"
                "            } else {\n"
                "                used++;\n"
                "                i++;\n"
                "                peak = Math.max(peak, used);\n"
                "            }\n"
                "        }\n"
                "        System.out.println(peak);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split(\" \\n\".ToCharArray(), StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var arrivals = tokens.Skip(1).Take(n).Select(int.Parse).OrderBy(v => v).ToList();\n"
                "var departures = tokens.Skip(1 + n).Take(n).Select(int.Parse).OrderBy(v => v).ToList();\n"
                "int used = 0;\n"
                "int peak = 0;\n"
                "int i = 0;\n"
                "int j = 0;\n"
                "while (i < n)\n"
                "{\n"
                "    if (j < n && departures[j] < arrivals[i])\n"
                "    {\n"
                "        used--;\n"
                "        j++;\n"
                "    }\n"
                "    else\n"
                "    {\n"
                "        used++;\n"
                "        i++;\n"
                "        peak = Math.Max(peak, used);\n"
                "    }\n"
                "}\n"
                "Console.WriteLine(peak);\n"
            ),
            "cpp": (
                "#include <algorithm>\n"
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<long long> arrivals(n), departures(n);\n"
                "    for (auto& v : arrivals) std::cin >> v;\n"
                "    for (auto& v : departures) std::cin >> v;\n"
                "    std::sort(arrivals.begin(), arrivals.end());\n"
                "    std::sort(departures.begin(), departures.end());\n"
                "    long long used = 0;\n"
                "    long long peak = 0;\n"
                "    size_t i = 0;\n"
                "    size_t j = 0;\n"
                "    while (i < static_cast<size_t>(n)) {\n"
                "        if (j < static_cast<size_t>(n) && departures[j] < arrivals[i]) {\n"
                "            used--;\n"
                "            j++;\n"
                "        } else {\n"
                "            used++;\n"
                "            i++;\n"
                "            if (used > peak) peak = used;\n"
                "        }\n"
                "    }\n"
                "    std::cout << peak << \"\\n\";\n"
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
                "    let mut arrivals: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    let mut departures: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    arrivals.sort();\n"
                "    departures.sort();\n"
                "    let mut used: i64 = 0;\n"
                "    let mut peak: i64 = 0;\n"
                "    let mut i = 0usize;\n"
                "    let mut j = 0usize;\n"
                "    while i < n {\n"
                "        if j < n && departures[j] < arrivals[i] {\n"
                "            used -= 1;\n"
                "            j += 1;\n"
                "        } else {\n"
                "            used += 1;\n"
                "            i += 1;\n"
                "            if used > peak {\n"
                "                peak = used;\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", peak);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Power Modulo",
        "description": (
            "Read a, b and m with m at least 2. Print a to the power b, modulo m. "
            "The exponent can be large, so repeated multiplication one factor at a time "
            "is too slow: halve the exponent, square the half result, and multiply by the "
            "base only when the exponent is odd."
        ),
        "inputs": [
            "2 10 1000\n",
            "3 5 7\n",
            "7 0 13\n",
        ],
        "hints": [
            "Any even exponent splits into two equal halves",
            "Square the result of the smaller power, then multiply by the base if the exponent was odd",
            "Apply the modulus at every step to keep the numbers small",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "a = int(data[0])\n"
                "b = int(data[1])\n"
                "m = int(data[2])\n"
                "# TODO: print a**b % m by halving the exponent\n"
                "print(0)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        long a = sc.nextLong();\n"
                "        long b = sc.nextLong();\n"
                "        long m = sc.nextLong();\n"
                "        // TODO: print a**b % m by halving the exponent\n"
                "        System.out.println(0);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split(\" \\n\".ToCharArray(), StringSplitOptions.RemoveEmptyEntries);\n"
                "long a = long.Parse(tokens[0]);\n"
                "long b = long.Parse(tokens[1]);\n"
                "long m = long.Parse(tokens[2]);\n"
                "// TODO: print a**b % m by halving the exponent\n"
                "Console.WriteLine(0);\n"
            ),
            "cpp": (
                "#include <iostream>\n\n"
                "int main() {\n"
                "    long long a, b, m;\n"
                "    std::cin >> a >> b >> m;\n"
                "    // TODO: print a**b % m by halving the exponent\n"
                "    std::cout << 0 << \"\\n\";\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let a: u64 = it.next().unwrap().parse().unwrap();\n"
                "    let b: u64 = it.next().unwrap().parse().unwrap();\n"
                "    let m: u64 = it.next().unwrap().parse().unwrap();\n"
                "    // TODO: print a**b % m by halving the exponent\n"
                "    println!(\"0\");\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "a = int(data[0])\n"
                "b = int(data[1])\n"
                "m = int(data[2])\n"
                "\n"
                "result = 1 % m\n"
                "base = a % m\n"
                "exp = b\n"
                "while exp > 0:\n"
                "    if exp % 2 == 1:\n"
                "        result = (result * base) % m\n"
                "    base = (base * base) % m\n"
                "    exp //= 2\n"
                "print(result)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        long a = sc.nextLong();\n"
                "        long b = sc.nextLong();\n"
                "        long m = sc.nextLong();\n"
                "        long result = 1 % m;\n"
                "        long base = a % m;\n"
                "        long exp = b;\n"
                "        while (exp > 0) {\n"
                "            if (exp % 2 == 1) result = (result * base) % m;\n"
                "            base = (base * base) % m;\n"
                "            exp /= 2;\n"
                "        }\n"
                "        System.out.println(result);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split(\" \\n\".ToCharArray(), StringSplitOptions.RemoveEmptyEntries);\n"
                "long a = long.Parse(tokens[0]);\n"
                "long b = long.Parse(tokens[1]);\n"
                "long m = long.Parse(tokens[2]);\n"
                "long result = 1 % m;\n"
                "long factor = a % m;\n"  # "base" é palavra reservada em C#
                "long exp = b;\n"
                "while (exp > 0)\n"
                "{\n"
                "    if (exp % 2 == 1) result = (result * factor) % m;\n"
                "    factor = (factor * factor) % m;\n"
                "    exp /= 2;\n"
                "}\n"
                "Console.WriteLine(result);\n"
            ),
            "cpp": (
                "#include <iostream>\n\n"
                "int main() {\n"
                "    long long a, b, m;\n"
                "    std::cin >> a >> b >> m;\n"
                "    long long result = 1 % m;\n"
                "    long long base = a % m;\n"
                "    long long exp = b;\n"
                "    while (exp > 0) {\n"
                "        if (exp % 2 == 1) result = (result * base) % m;\n"
                "        base = (base * base) % m;\n"
                "        exp /= 2;\n"
                "    }\n"
                "    std::cout << result << \"\\n\";\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let a: u64 = it.next().unwrap().parse().unwrap();\n"
                "    let b: u64 = it.next().unwrap().parse().unwrap();\n"
                "    let m: u64 = it.next().unwrap().parse().unwrap();\n"
                "    let mut result: u64 = 1 % m;\n"
                "    let mut base: u64 = a % m;\n"
                "    let mut exp: u64 = b;\n"
                "    while exp > 0 {\n"
                "        if exp % 2 == 1 { result = (result * base) % m; }\n"
                "        base = (base * base) % m;\n"
                "        exp /= 2;\n"
                "    }\n"
                "    println!(\"{}\", result);\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "greedy",
    "title": "Greedy & Divide and Conquer",
    "description": (
        "Greedy commits to the best local option and proves it safe; divide and conquer "
        "splits the problem into smaller copies of itself. The level covers the two "
        "properties that justify a greedy rule, the classic counterexamples where it "
        "fails, and the divide-conquer-combine pattern behind merge sort, binary "
        "search and fast exponentiation."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}