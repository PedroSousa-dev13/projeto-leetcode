"""Modulo de Pratica de Entrevista: 30 questoes e 3 problemas (5 linguagens).

O eixo: two pointers e sliding window - os dois padroes que transformam
quadratico em linear - mais o metodo (exemplo primeiro, forca bruta
segundo, complexidade dita em voz alta). Os problemas: par com soma dada
(dois ponteiros sobre vector ordenado), soma maxima de janela fixa
(sliding window) e verificacao de palindromo (dois ponteiros sobre texto).

Formato de cada questao: (enunciado, resposta certa, [3 distratores],
explicacao).
"""

THEORY = [
    ("What is the two pointers technique?",
     "Two indexes that move toward each other or in step over a sorted structure, replacing a nested loop",
     ["Two variables that hold the same value",
      "A pair of loops that run one inside the other",
      "Two threads scanning the same array"],
     "The pair replaces the inner loop, which usually turns quadratic work into linear."),

    ("When does the two pointer technique apply to a sum problem on a sorted array?",
     "When moving the left or the right boundary predictably raises or lowers the sum",
     ["Whenever the array has at least four elements",
      "Only when every number is positive",
      "Only when the target is an even number"],
     "The order is what supplies the rule: too big means step one end inward."),

    ("What does a sliding window keep?",
     "A contiguous run of elements that grows and shrinks while the data is scanned once",
     ["Every element seen so far",
      "The largest element at each position",
      "A queue of all the visited indexes"],
     "The window slides forward, so each element enters and leaves exactly once."),

    ("What is the difference between a fixed and a variable window?",
     "A fixed window has a set size; a variable one grows and shrinks to satisfy a condition",
     ["A fixed window is faster in every case",
      "A variable window never shrinks",
      "They are the same thing with different names"],
     "Fixed size k slides; variable size stops to let the window adapt."),

    ("Why does a sliding window beat the brute force of trying every range?",
     "Each element is visited a constant number of times instead of once per range",
     ["It uses less memory for the input",
      "It sorts the array first",
      "It avoids comparisons altogether"],
     "One pass instead of all pairs of ends turns quadratic work into linear."),

    ("What is the first solution an interviewer expects to hear?",
     "A correct one, even if slow, with its complexity stated out loud",
     ["The optimal one, written in silence",
      "A recursive one, because recursion is elegant",
      "A one-liner using the newest library"],
     "Correct first, fast second: the brute force is the baseline every improvement is measured against."),

    ("Why say the complexity of each version out loud?",
     "It shows the trade-off that the next change is meant to win",
     ["It impresses the interviewer with vocabulary",
      "It is required by the compiler",
      "It makes the code run faster"],
     "Naming the cost before and after turns an edit into an argument."),

    ("What is the value of asking clarifying questions before coding?",
     "It pins down the input shape, the duplicates, and the size the solution must handle",
     ["It delays the coding so the interviewer talks more",
      "It shows doubt about the problem",
      "It removes the need to test"],
     "The answer to one question often halves the work."),

    ("Why write examples before coding?",
     "A worked example exposes the shape of the answer and the awkward cases",
     ["Examples make the code longer",
      "The judge provides the examples anyway",
      "Examples only help with strings"],
     "An example with an answer is a test the code can be checked against."),

    ("What should the first test of a new solution be?",
     "The example from the statement, traced by hand or run as a case",
     ["The largest possible input",
      "An empty input, always first",
      "Random values, to be thorough"],
     "If the example fails, nothing else matters yet."),

    ("Why test the empty input?",
     "The answer for nothing is defined, and many solutions skip it by accident",
     ["It is the fastest case to run",
      "The judge never uses empty inputs",
      "It proves the loop is correct"],
     "Empty is the boundary where a loop that assumes one element shows its flaw."),

    ("Why test a single element?",
     "It is the smallest input a loop that pairs elements must still handle",
     ["It checks the speed of the solution",
      "It proves the input was read correctly",
      "It removes the need for other tests"],
     "One element is where a second pointer runs off the end."),

    ("What does an off-by-one in a window usually cost?",
     "One element too many or too few, which only some inputs reveal",
     ["A crash on every input",
      "It only shows up when the input has fewer than k elements",
      "A wrong answer on empty inputs only"],
     "Window bugs hide at the edges: the first run and the last."),

    ("When is a hash table the better partner for a pair-sum problem?",
     "When the input is unsorted and the order does not matter",
     ["When the array is sorted ascending",
      "When duplicates must be reported",
      "When memory is unlimited"],
     "A hash map finds the complement in one step; two pointers need the order."),

    ("What does monotonic mean in this context?",
     "Moving in one direction never helps once the decision has been taken",
     ["The values are all positive",
      "The values never repeat",
      "The array is sorted descending"],
     "Monotonicity is what lets a pointer move only forward."),

    ("Why keep the brute force around while optimising?",
     "It is the oracle that checks the fast version on random inputs",
     ["The judge requires both versions",
      "It documents the problem for readers",
      "It makes the fast version compile"],
     "Comparing against a known-slow-and-correct version catches the subtle cases."),

    ("What is the risk of optimising before the solution is correct?",
     "The faster version is wrong in a new, harder-to-see way",
     ["The code becomes too short to read",
      "The compiler rejects the change",
      "The judge times out"],
     "A fast wrong answer is still wrong, and now with fewer working parts to compare."),

    ("What does it mean to talk through the code while writing it?",
     "Naming the intent of each step so the interviewer can follow the plan",
     ["Reading every line out loud, character by character",
      "Explaining the syntax of the language",
      "Staying silent until the tests pass"],
     "The explanation is half of the exercise; silence hides the reasoning."),

    ("Why name variables by role rather than by letter?",
     "The name states what the pointer means, which is the whole point of the technique",
     ["Longer names compile to faster code",
      "The judge checks the names",
      "Letters are reserved for loops"],
     "left and right explain the invariant; i and j only enumerate it."),

    ("What is the invariant of a two pointer scan?",
     "The statement about the data that holds between the two pointers at every step",
     ["The claim that the array is sorted",
      "The count of steps taken so far",
      "The sum of all the elements"],
     "The invariant is what makes each move correct rather than hopeful."),

    ("When can a window be shrunk safely?",
     "When the condition it broke can only be restored by dropping the leftmost element",
     ["Whenever an element leaves the window",
      "Only after the whole array is scanned",
      "Never; windows only grow"],
     "Shrinking is the other half of the sweep, and it is what keeps the window valid."),

    ("What does a fixed window of size k need before the first element is counted?",
     "The state of the first k elements, computed once as the seed",
     ["The sum of the previous window, carried over",
      "The sort of the whole array",
      "The maximum element of the array"],
     "The first window is the seed; after that, one element enters and one leaves."),

    ("Why is a single pass usually enough for window problems?",
     "The window carries the state, so nothing has to be recomputed from scratch",
     ["The input is sorted",
      "The window is small",
      "The answer fits in memory"],
     "Enter and leave: one addition and one subtraction replace the whole inner loop."),

    ("What is the best possible complexity for the maximum window sum?",
     "Linear in the size of the input",
     ["Quadratic, because every window must be tried",
      "Constant, because only one window matters",
      "Logarithmic, because the windows halve"],
     "Each element enters and leaves once, so the work is proportional to the input."),

    ("When does the two pointer technique fail on an unsorted array?",
     "The order that lets one pointer decide is missing, so both would have to move",
     ["It never fails; the pointers still work",
      "Only when the array has duplicates",
      "Only when the target is negative"],
     "Without order, the rule for which end to move has no basis."),

    ("What is the role of duplicates in a pair-sum problem?",
     "They must not break the pointer rule or produce the same pair twice",
     ["They always break the technique",
      "They are removed before the scan",
      "They make the answer unique"],
     "Decide the policy - any pair, the first pair - and the code follows it."),

    ("Why report the answer as soon as a two pointer condition holds?",
     "The first match is the earliest one in the scan, and the scan is already optimal",
     ["Reporting later would use more memory",
      "The judge requires the earliest match",
      "The pointers stop moving after that"],
     "The scan visits the candidates in order, so the first hit finishes the job."),

    ("What is a common mistake when moving pointers on the same side?",
     "Advancing past a valid answer because the condition was checked too late",
     ["Moving the wrong pointer backwards",
      "Comparing the pointers to each other",
      "Reading past the end of the array"],
     "Check the condition after every move, not after a batch of moves."),

    ("What is the last step before declaring the solution finished?",
     "Run it against the brute force on many random inputs and compare",
     ["Delete the brute force to keep the file clean",
      "Rename the variables one last time",
      "Add comments to every line"],
     "Random testing against the oracle is what catches the case nobody thought of."),

    ("What do interview problems mainly measure?",
     "How you move from a vague request to a correct, tested, explained solution",
     ["How many library functions you know",
      "How fast you can type",
      "How few lines you can use"],
     "The technique is the smallest part; the method is the job."),
]

PROBLEMS = [
    {
        "title": "Pair with a Sum",
        "description": (
            "Read N, then N whole numbers in ascending order, then a target. If two of the numbers "
            "add up to the target, print them separated by a space, smaller first; when several "
            "pairs work, print the one with the smaller first element. If none works, print none. "
            "One pass, no nested loops."
        ),
        "inputs": [
            "4\n-3 -1 1 5\n0\n",
            "5\n1 2 3 4 5\n9\n",
            "3\n1 2 3\n100\n",
        ],
        "hints": [
            "Start one pointer at each end of the sorted list",
            "Too small means move the left pointer; too big means move the right one",
            "Each element is visited once, so the scan is linear",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(v) for v in data[1:1 + n]]\n"
                "target = int(data[1 + n])\n"
                "# TODO: scan from both ends; print the pair or 'none'\n"
                "print(\"none\")\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        long target = sc.nextLong();\n"
                "        // TODO: scan from both ends; print the pair or 'none'\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(long.Parse).ToList();\n"
                "long target = long.Parse(tokens[1 + n]);\n"
                "// TODO: scan from both ends; print the pair or 'none'\n"
                "Console.WriteLine(\"none\");\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    long long target;\n"
                "    std::cin >> target;\n"
                "    // TODO: scan from both ends; print the pair or 'none'\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let nums: Vec<i64> = input.split_whitespace()\n"
                "        .map(|s| s.parse().unwrap()).collect();\n"
                "    let n = nums[0] as usize;\n"
                "    let values: Vec<i64> = nums[1..1 + n].to_vec();\n"
                "    let target = nums[1 + n];\n"
                "    // TODO: scan from both ends; print the pair or 'none'\n"
                "    println!(\"none\");\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(v) for v in data[1:1 + n]]\n"
                "target = int(data[1 + n])\n"
                "left, right = 0, n - 1\n"
                "while left < right:\n"
                "    total = values[left] + values[right]\n"
                "    if total == target:\n"
                "        print(f\"{values[left]} {values[right]}\")\n"
                "        break\n"
                "    if total < target:\n"
                "        left += 1\n"
                "    else:\n"
                "        right -= 1\n"
                "else:\n"
                "    print(\"none\")\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        long target = sc.nextLong();\n"
                "        int left = 0;\n"
                "        int right = n - 1;\n"
                "        boolean found = false;\n"
                "        while (left < right) {\n"
                "            long total = values[left] + values[right];\n"
                "            if (total == target) {\n"
                "                System.out.println(values[left] + \" \" + values[right]);\n"
                "                found = true;\n"
                "                break;\n"
                "            }\n"
                "            if (total < target) left++;\n"
                "            else right--;\n"
                "        }\n"
                "        if (!found) System.out.println(\"none\");\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(long.Parse).ToList();\n"
                "long target = long.Parse(tokens[1 + n]);\n"
                "int left = 0, right = n - 1;\n"
                "bool found = false;\n"
                "while (left < right)\n"
                "{\n"
                "    long total = values[left] + values[right];\n"
                "    if (total == target)\n"
                "    {\n"
                "        Console.WriteLine($\"{values[left]} {values[right]}\");\n"
                "        found = true;\n"
                "        break;\n"
                "    }\n"
                "    if (total < target) left++;\n"
                "    else right--;\n"
                "}\n"
                "if (!found) Console.WriteLine(\"none\");\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    long long target;\n"
                "    std::cin >> target;\n"
                "    int left = 0;\n"
                "    int right = n - 1;\n"
                "    bool found = false;\n"
                "    while (left < right) {\n"
                "        long long total = values[left] + values[right];\n"
                "        if (total == target) {\n"
                "            std::cout << values[left] << \" \" << values[right] << \"\\n\";\n"
                "            found = true;\n"
                "            break;\n"
                "        }\n"
                "        if (total < target) left++;\n"
                "        else right--;\n"
                "    }\n"
                "    if (!found) std::cout << \"none\\n\";\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let nums: Vec<i64> = input.split_whitespace()\n"
                "        .map(|s| s.parse().unwrap()).collect();\n"
                "    let n = nums[0] as usize;\n"
                "    let values: Vec<i64> = nums[1..1 + n].to_vec();\n"
                "    let target = nums[1 + n];\n"
                "    let mut left = 0usize;\n"
                "    let mut right = n - 1;\n"
                "    let mut found = false;\n"
                "    while left < right {\n"
                "        let total = values[left] + values[right];\n"
                "        if total == target {\n"
                "            println!(\"{} {}\", values[left], values[right]);\n"
                "            found = true;\n"
                "            break;\n"
                "        }\n"
                "        if total < target {\n"
                "            left += 1;\n"
                "        } else {\n"
                "            right -= 1;\n"
                "        }\n"
                "    }\n"
                "    if !found {\n"
                "        println!(\"none\");\n"
                "    }\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Max Window Sum",
        "description": (
            "Read N, then k, then N whole numbers. Print the largest sum of any k consecutive "
            "numbers. If k is greater than N, print none. Slide the window instead of summing "
            "every range."
        ),
        "inputs": [
            "5\n2\n1 3 -2 4 5\n",
            "4\n1\n7 -3 0 2\n",
            "3\n5\n1 2 3\n",
        ],
        "hints": [
            "Sum the first k numbers once as the seed",
            "Each step adds the entering number and drops the leaving one",
            "If k is larger than N there is no window at all",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "k = int(data[1])\n"
                "values = [int(v) for v in data[2:2 + n]]\n"
                "# TODO: slide a window of size k and print the largest sum, or 'none'\n"
                "print(\"none\")\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int k = sc.nextInt();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        // TODO: slide a window of size k and print the largest sum, or 'none'\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "int k = int.Parse(tokens[1]);\n"
                "var values = tokens.Skip(2).Take(n).Select(long.Parse).ToList();\n"
                "// TODO: slide a window of size k and print the largest sum, or 'none'\n"
                "Console.WriteLine(\"none\");\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n, k;\n"
                "    std::cin >> n >> k;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    // TODO: slide a window of size k and print the largest sum, or 'none'\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let nums: Vec<i64> = input.split_whitespace()\n"
                "        .map(|s| s.parse().unwrap()).collect();\n"
                "    let n = nums[0] as usize;\n"
                "    let k = nums[1] as usize;\n"
                "    let values: Vec<i64> = nums[2..2 + n].to_vec();\n"
                "    // TODO: slide a window of size k and print the largest sum, or 'none'\n"
                "    println!(\"none\");\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "k = int(data[1])\n"
                "values = [int(v) for v in data[2:2 + n]]\n"
                "if k > n:\n"
                "    print(\"none\")\n"
                "else:\n"
                "    window = sum(values[:k])\n"
                "    best = window\n"
                "    for i in range(k, n):\n"
                "        window += values[i] - values[i - k]\n"
                "        if window > best:\n"
                "            best = window\n"
                "    print(best)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int k = sc.nextInt();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        if (k > n) {\n"
                "            System.out.println(\"none\");\n"
                "            return;\n"
                "        }\n"
                "        long window = 0;\n"
                "        for (int i = 0; i < k; i++) window += values[i];\n"
                "        long best = window;\n"
                "        for (int i = k; i < n; i++) {\n"
                "            window += values[i] - values[i - k];\n"
                "            if (window > best) best = window;\n"
                "        }\n"
                "        System.out.println(best);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "int k = int.Parse(tokens[1]);\n"
                "var values = tokens.Skip(2).Take(n).Select(long.Parse).ToList();\n"
                "if (k > n)\n"
                "{\n"
                "    Console.WriteLine(\"none\");\n"
                "    return;\n"
                "}\n"
                "long window = values.Take(k).Sum();\n"
                "long best = window;\n"
                "for (int i = k; i < n; i++)\n"
                "{\n"
                "    window += values[i] - values[i - k];\n"
                "    if (window > best) best = window;\n"
                "}\n"
                "Console.WriteLine(best);\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n, k;\n"
                "    std::cin >> n >> k;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    if (k > n) {\n"
                "        std::cout << \"none\\n\";\n"
                "        return 0;\n"
                "    }\n"
                "    long long window = 0;\n"
                "    for (int i = 0; i < k; i++) window += values[i];\n"
                "    long long best = window;\n"
                "    for (int i = k; i < n; i++) {\n"
                "        window += values[i] - values[i - k];\n"
                "        if (window > best) best = window;\n"
                "    }\n"
                "    std::cout << best << \"\\n\";\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let nums: Vec<i64> = input.split_whitespace()\n"
                "        .map(|s| s.parse().unwrap()).collect();\n"
                "    let n = nums[0] as usize;\n"
                "    let k = nums[1] as usize;\n"
                "    let values: Vec<i64> = nums[2..2 + n].to_vec();\n"
                "    if k > n {\n"
                "        println!(\"none\");\n"
                "        return;\n"
                "    }\n"
                "    let mut window: i64 = values[..k].iter().sum();\n"
                "    let mut best = window;\n"
                "    for i in k..n {\n"
                "        window += values[i] - values[i - k];\n"
                "        if window > best {\n"
                "            best = window;\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", best);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Palindrome Check",
        "description": (
            "Read a word made of lowercase letters. Print yes if it reads the same backwards, "
            "otherwise no. Compare from both ends instead of building the reverse."
        ),
        "inputs": [
            "level\n",
            "world\n",
            "a\n",
        ],
        "hints": [
            "One pointer starts at the first letter, the other at the last",
            "Mismatch means no; meeting in the middle means yes",
            "A single letter is a palindrome of itself",
        ],
        "starter": {
            "python": (
                "word = input().strip()\n"
                "# TODO: compare from both ends and print 'yes' or 'no'\n"
                "print(\"no\")\n"
            ),
            "java": (
                "import java.util.Scanner;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        String word = new Scanner(System.in).nextLine();\n"
                "        // TODO: compare from both ends and print 'yes' or 'no'\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var word = Console.ReadLine() ?? \"\";\n"
                "// TODO: compare from both ends and print 'yes' or 'no'\n"
                "Console.WriteLine(\"no\");\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <string>\n\n"
                "int main() {\n"
                "    std::string word;\n"
                "    std::getline(std::cin, word);\n"
                "    // TODO: compare from both ends and print 'yes' or 'no'\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, BufRead};\n\n"
                "fn main() {\n"
                "    let mut line = String::new();\n"
                "    io::stdin().lock().read_line(&mut line).unwrap();\n"
                "    let word: Vec<char> = line.trim().chars().collect();\n"
                "    // TODO: compare from both ends and print 'yes' or 'no'\n"
                "    println!(\"no\");\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "word = input().strip()\n"
                "left, right = 0, len(word) - 1\n"
                "answer = \"yes\"\n"
                "while left < right:\n"
                "    if word[left] != word[right]:\n"
                "        answer = \"no\"\n"
                "        break\n"
                "    left += 1\n"
                "    right -= 1\n"
                "print(answer)\n"
            ),
            "java": (
                "import java.util.Scanner;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        String word = new Scanner(System.in).nextLine();\n"
                "        int left = 0;\n"
                "        int right = word.length() - 1;\n"
                "        String answer = \"yes\";\n"
                "        while (left < right) {\n"
                "            if (word.charAt(left) != word.charAt(right)) {\n"
                "                answer = \"no\";\n"
                "                break;\n"
                "            }\n"
                "            left++;\n"
                "            right--;\n"
                "        }\n"
                "        System.out.println(answer);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var word = Console.ReadLine() ?? \"\";\n"
                "int left = 0, right = word.Length - 1;\n"
                "string answer = \"yes\";\n"
                "while (left < right)\n"
                "{\n"
                "    if (word[left] != word[right])\n"
                "    {\n"
                "        answer = \"no\";\n"
                "        break;\n"
                "    }\n"
                "    left++;\n"
                "    right--;\n"
                "}\n"
                "Console.WriteLine(answer);\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <string>\n\n"
                "int main() {\n"
                "    std::string word;\n"
                "    std::getline(std::cin, word);\n"
                "    if (word.empty()) {\n"
                "        std::cout << \"yes\\n\";\n"
                "        return 0;\n"
                "    }\n"
                "    std::size_t left = 0;\n"
                "    std::size_t right = word.size() - 1;\n"
                "    std::string answer = \"yes\";\n"
                "    while (left < right) {\n"
                "        if (word[left] != word[right]) {\n"
                "            answer = \"no\";\n"
                "            break;\n"
                "        }\n"
                "        left++;\n"
                "        right--;\n"
                "    }\n"
                "    std::cout << answer << \"\\n\";\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, BufRead};\n\n"
                "fn main() {\n"
                "    let mut line = String::new();\n"
                "    io::stdin().lock().read_line(&mut line).unwrap();\n"
                "    let word: Vec<char> = line.trim().chars().collect();\n"
                "    let mut left = 0usize;\n"
                "    let mut right = word.len().saturating_sub(1);\n"
                "    let mut answer = \"yes\";\n"
                "    while left < right {\n"
                "        if word[left] != word[right] {\n"
                "            answer = \"no\";\n"
                "            break;\n"
                "        }\n"
                "        left += 1;\n"
                "        right -= 1;\n"
                "    }\n"
                "    println!(\"{}\", answer);\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "interview",
    "title": "Interview Practice",
    "description": (
        "Two pointers and sliding windows: the two patterns that turn a quadratic "
        "interview into a linear one. Add the method - examples first, brute force "
        "second, complexity said out loud - and the practice problems follow the same "
        "shape a whiteboard would ask for."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}