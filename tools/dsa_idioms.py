"""Modulo de Idiomas Modernos: 30 questoes de teoria e 3 problemas (5 linguagens).

O eixo: generics, inferencia de tipos, lambdas e closures, funcoes de ordem
superior, map/filter/fold, opcionais, imutabilidade. Os tres problemas
exercitam o trio funcional - transformar, filtrar, reduzir - cada um com a
referencia escrita no idioma proprio de cada linguagem (streams em Java, LINQ
em C#, algoritmos em C++, iteradores em Rust).

Formato de cada questao: (enunciado, resposta certa, [3 distratores],
explicacao).
"""

THEORY = [
    ("What does a generic type parameter buy a function or a class?",
     "One implementation that works for many types, checked by the compiler",
     ["A version of the function for every call, generated at runtime",
      "The ability to change a variable's type while the program runs",
      "Automatic conversion between unrelated types"],
     "The compiler checks each use against the type that was passed in, so one body serves many types."),

    ("What is type inference?",
     "The compiler deduces the type of a variable from the value assigned to it",
     ["The runtime changing a variable's type as needed",
      "A cast inserted wherever the type is unclear",
      "A warning that appears when types do not match"],
     "The type is fixed at that point; the annotation is simply written for you."),

    ("What is a lambda?",
     "A function without a name, written where it is used",
     ["A function that can only be called once",
      "A function stored in a file of its own",
      "A function with no parameters at all"],
     "Lambdas exist to be passed to another function, so they read best right at the call site."),

    ("What is a closure?",
     "A lambda that also captures values from the surrounding scope",
     ["A lambda that returns another lambda",
      "A function that closes over nothing",
      "A class with a single method"],
     "The captured variables travel with the function, which is why later calls still see them."),

    ("What makes a function higher-order?",
     "It takes another function as an argument or returns one",
     ["It is written above the entry point",
      "It calls itself",
      "It has more than three parameters"],
     "Higher-order functions let behaviour be passed in instead of hard-coded."),

    ("What does map apply to every element of a collection?",
     "A function, producing a new collection of the results",
     ["A filter, keeping only the elements that pass",
      "A sum, reducing the collection to one number",
      "A sort, ordering the elements"],
     "The length never changes under map: every input element becomes one output element."),

    ("What does filter keep?",
     "The elements for which the given predicate is true",
     ["The first element that fails the predicate",
      "Every element, transformed",
      "A single combined value"],
     "Filter shrinks or keeps the collection; it never invents new elements."),

    ("What does a fold or a reduce produce?",
     "One value, accumulated from the whole collection",
     ["A collection of the same length",
      "A collection of the passing elements",
      "A sorted copy of the collection"],
     "Each step combines the accumulator with the next element, so the result is a single value."),

    ("Why are iterators often called lazy?",
     "Each element is computed only when it is asked for",
     ["They run on a background thread",
      "They refuse to work on empty collections",
      "They sort elements before yielding them"],
     "Laziness lets a pipeline stop early and never builds the whole intermediate list."),

    ("What is a method reference or a function pointer used for?",
     "Passing an existing function where a lambda would only wrap it",
     ["Creating a copy of a function",
      "Marking a function as private",
      "Calling a function without its arguments"],
     "Where the body just forwards to a named function, the reference is shorter than the lambda."),

    ("What does an optional or nullable type express?",
     "A value that may be absent, checked by the compiler",
     ["A value that can be of any type",
      "A value that is never null",
      "A value stored on the heap"],
     "The point is that absence becomes part of the type, not a surprise at runtime."),

    ("What does a null-coalescing default provide?",
     "A value to use when the optional turns out to be empty",
     ["A way to ignore nulls in comparisons",
      "A cast from null to a number",
      "A faster null check"],
     "One expression covers both branches: use the value if present, the default otherwise."),

    ("What is pattern matching?",
     "Testing a value against several shapes and binding what matches",
     ["Comparing two strings for equality",
      "Sorting values by a pattern",
      "Repeating an action a fixed number of times"],
     "Each arm names the shape it handles, so the compiler can prove the cases were covered."),

    ("What does destructuring a tuple or a record do?",
     "Pulls the parts out into named variables in one step",
     ["Copies the record into a new file",
      "Removes the fields that are zero",
      "Sorts the fields alphabetically"],
     "Instead of indexing part by part, the whole shape is unpacked at once."),

    ("What does immutability buy a program?",
     "Values that cannot change cannot cause surprise later",
     ["Faster arithmetic on every value",
      "Smaller memory use by default",
      "Automatic parallel execution"],
     "When nothing mutates, reading a value never has to worry about who else is writing it."),

    ("What does RAII, using, or try-with-resources guarantee?",
     "A resource is released when its scope ends, even on an error path",
     ["A resource is shared between threads",
      "A resource is released as soon as it is created",
      "A resource is locked while the program runs"],
     "Cleanup is tied to scope, so an early return or an exception cannot leak it."),

    ("What is an extension method or a trait?",
     "New behaviour added to an existing type without changing it",
     ["A subclass that replaces the original type",
      "A method that can only be called once",
      "A field added to every record"],
     "The type stays as it is; the behaviour is attached from the outside."),

    ("What is an expression-bodied member?",
     "A method or a property written as a single expression instead of a block",
     ["A member that returns nothing",
      "A member defined inside a lambda",
      "A member with no parameters"],
     "Short definitions read as a formula, which suits tiny transforms."),

    ("What is the risk of a shared mutable variable in concurrent code?",
     "Two writers can interleave and lose each other's updates",
     ["The variable uses twice the memory",
      "The compiler refuses to compile it",
      "Readers always see partial values"],
     "Interleaving depends on timing, so the bug tends to appear only sometimes."),

    ("What does a pure function promise?",
     "The same input always gives the same output, with no side effects",
     ["It never calls another function",
      "It always runs in constant time",
      "It only works on numbers"],
     "Purity is what makes a function safe to reuse, to cache, and to run in parallel."),

    ("What does composing pipelines mean?",
     "Chaining small transformations so data flows through them",
     ["Merging two collections into one",
      "Sorting a collection in place",
      "Splitting a collection by a predicate"],
     "Each stage takes what the previous one produced, so the whole reads as one sentence."),

    ("What does string interpolation replace?",
     "Building text by concatenation or by format placeholders",
     ["Comparing strings for equality",
      "Converting strings to numbers",
      "Trimming whitespace from strings"],
     "The values sit inside the literal, so the text and its pieces stay together."),

    ("What do named or optional parameters give a caller?",
     "The ability to pass only the arguments that matter, by name",
     ["A way to reorder the parameters arbitrarily",
      "A way to skip type checking",
      "A way to make parameters mutable"],
     "The call reads like the definition, which removes a whole class of silent mistakes."),

    ("What does yield or an iterator protocol provide?",
     "A way to produce a sequence one value at a time",
     ["A way to run two loops at once",
      "A way to exit a loop early",
      "A way to store all values in memory"],
     "The producer pauses after each value, so the consumer never needs the whole list."),

    ("What does enumerating with an index add to a loop?",
     "The position of each element next to the element itself",
     ["A counter of the matching elements",
      "The length of the collection",
      "A sorted order for the elements"],
     "Index-aware code prints ranks, compares neighbours, and skips every other element."),

    ("What does sorting with a key or a comparator do?",
     "Orders elements by a value derived from each element",
     ["Removes the elements that compare equal",
      "Reverses the collection twice",
      "Sorts a copy and leaves the original untouched by accident"],
     "The key function says what before means, instead of relying on the natural order."),

    ("When is a plain loop better than a stream pipeline?",
     "When the body is long or has side effects the pipeline would hide",
     ["Whenever the collection has more than ten elements",
      "Whenever the code must also compile on an older version",
      "Never; a pipeline is always clearer"],
     "Readability is the tie-breaker: a pipeline that hides what happens loses to a loop that shows it."),

    ("What is a record or a data class?",
     "A type whose purpose is holding named values",
     ["A type that stores rows from a database",
      "A type with no fields at all",
      "A type that cannot be compared"],
     "Records trade behaviour for shape: the fields say what it is."),

    ("What does avoiding null with a default empty collection buy?",
     "Callers never have to check for absence before looping",
     ["A collection that cannot be modified",
      "A collection stored on the stack",
      "A collection that sorts itself"],
     "An empty collection behaves like any other, so the special case simply disappears."),

    ("What is the common thread of modern language idioms?",
     "Say what should happen, not the steps of how to do it",
     ["Use the lowest-level construct available",
      "Avoid functions shorter than five lines",
      "Prefer mutation over copying"],
     "The machine still takes the same steps; the source simply stops spelling them out."),
]

PROBLEMS = [
    {
        "title": "Double the Line",
        "description": (
            "Read N, then N whole numbers. Print each of them doubled, one per line. "
            "The doubling is one expression applied to every value, not a hand-written loop body."
        ),
        "inputs": [
            "3\n1 2 3\n",
            "4\n-1 0 5 10\n",
            "2\n100 -50\n",
        ],
        "hints": [
            "Read N and then that many numbers",
            "A map applies one expression to every value",
            "Print one result per line",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(v) for v in data[1:1 + n]]\n"
                "# TODO: print each value doubled, one per line\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        // TODO: print each value doubled, one per line\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(long.Parse).ToList();\n"
                "// TODO: print each value doubled, one per line\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    // TODO: print each value doubled, one per line\n"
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
                "    let values: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    // TODO: print each value doubled, one per line\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(v) for v in data[1:1 + n]]\n"
                "for doubled in map(lambda v: v * 2, values):\n"
                "    print(doubled)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        java.util.Arrays.stream(values).map(v -> v * 2).forEach(System.out::println);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(long.Parse).ToList();\n"
                "foreach (var doubled in values.Select(v => v * 2)) Console.WriteLine(doubled);\n"
            ),
            "cpp": (
                "#include <algorithm>\n"
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    std::for_each(values.begin(), values.end(), [](long long v) { std::cout << 2 * v << \"\\n\"; });\n"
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
                "    let values: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    for doubled in values.iter().map(|v| v * 2) {\n"
                "        println!(\"{}\", doubled);\n"
                "    }\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Keep the Big Ones",
        "description": (
            "Read N, then a threshold, then N whole numbers. Print only the numbers greater than "
            "or equal to the threshold, one per line, in the original order."
        ),
        "inputs": [
            "3\n0\n-5 3 8\n",
            "4\n5\n1 5 9 2\n",
            "2\n-1\n-3 -1\n",
        ],
        "hints": [
            "The threshold comes before the numbers",
            "A filter keeps the values whose predicate is true",
            "Keep the original order and print one per line",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "threshold = int(data[1])\n"
                "values = [int(v) for v in data[2:2 + n]]\n"
                "# TODO: print the values that are >= threshold, one per line\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long threshold = sc.nextLong();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        // TODO: print the values that are >= threshold, one per line\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "long threshold = long.Parse(tokens[1]);\n"
                "var values = tokens.Skip(2).Take(n).Select(long.Parse).ToList();\n"
                "// TODO: print the values that are >= threshold, one per line\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    long long threshold;\n"
                "    std::cin >> threshold;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    // TODO: print the values that are >= threshold, one per line\n"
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
                "    let threshold: i64 = it.next().unwrap().parse().unwrap();\n"
                "    let values: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    // TODO: print the values that are >= threshold, one per line\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "threshold = int(data[1])\n"
                "values = [int(v) for v in data[2:2 + n]]\n"
                "for kept in filter(lambda v: v >= threshold, values):\n"
                "    print(kept)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long threshold = sc.nextLong();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        java.util.Arrays.stream(values).filter(v -> v >= threshold).forEach(System.out::println);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "long threshold = long.Parse(tokens[1]);\n"
                "var values = tokens.Skip(2).Take(n).Select(long.Parse).ToList();\n"
                "foreach (var kept in values.Where(v => v >= threshold)) Console.WriteLine(kept);\n"
            ),
            "cpp": (
                "#include <algorithm>\n"
                "#include <iostream>\n"
                "#include <iterator>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    long long threshold;\n"
                "    std::cin >> threshold;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    std::copy_if(values.begin(), values.end(),\n"
                "                 std::ostream_iterator<long long>(std::cout, \"\\n\"),\n"
                "                 [threshold](long long v) { return v >= threshold; });\n"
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
                "    let threshold: i64 = it.next().unwrap().parse().unwrap();\n"
                "    let values: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    for kept in values.iter().filter(|v| **v >= threshold) {\n"
                "        println!(\"{}\", kept);\n"
                "    }\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Sum of Squares",
        "description": (
            "Read N, then N whole numbers. Print the sum of the squares of those numbers."
        ),
        "inputs": [
            "3\n1 2 3\n",
            "2\n-2 4\n",
            "1\n5\n",
        ],
        "hints": [
            "Square each value before adding it",
            "A fold or a reduce accumulates a single number",
            "Pick a type wide enough: squares outgrow 32 bits quickly",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(v) for v in data[1:1 + n]]\n"
                "# TODO: print the sum of the squares\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        // TODO: print the sum of the squares\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(long.Parse).ToList();\n"
                "// TODO: print the sum of the squares\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    // TODO: print the sum of the squares\n"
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
                "    let values: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    // TODO: print the sum of the squares\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(v) for v in data[1:1 + n]]\n"
                "print(sum(v * v for v in values))\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long[] values = new long[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextLong();\n"
                "        System.out.println(java.util.Arrays.stream(values).map(v -> v * v).sum());\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(long.Parse).ToList();\n"
                "Console.WriteLine(values.Select(v => v * v).Sum());\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <numeric>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<long long> values(n);\n"
                "    for (auto& v : values) std::cin >> v;\n"
                "    std::cout << std::accumulate(values.begin(), values.end(), 0LL,\n"
                "                                 [](long long acc, long long v) { return acc + v * v; })\n"
                "              << \"\\n\";\n"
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
                "    let values: Vec<i64> = (0..n).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    let total: i64 = values.iter().map(|v| v * v).sum();\n"
                "    println!(\"{}\", total);\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "idioms",
    "title": "Modern Idioms",
    "description": (
        "Modern languages trade ceremony for intent: generics, type inference, lambdas "
        "and streams, optionals, and immutability. The problems put the functional trio "
        "to work - map, filter, fold - in the idiom of each language."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}