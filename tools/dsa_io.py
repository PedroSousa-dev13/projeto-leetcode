"""Modulo 8/8 — Input & Output: 30 questoes de teoria e 3 problemas (5 linguagens).

Cada problema le do stdin, para o mesmo codigo funcionar nas cinco linguagens.
Os tres problemas cobrem o eixo de I/O do curriculo: soma de uma linha, leitura
ate EOF e tabela com largura fixa.
"""

THEORY = [
    ("What does standard input mean for a program?",
     "The stream of data the program can read while it runs",
     ["A file the program must open before reading", "Text the user typed before the program started", "The arguments passed on the command line"],
     "The program pulls from it as it goes, which is why a judge can feed it through a pipe."),

    ("What separates tokens when input is read token by token?",
     "Any run of whitespace",
     ["Exactly one space", "A comma", "A newline only"],
     "Spaces, tabs and newlines all act as separators, so the visual layout of the input rarely matters."),

    ("What does reading a whole line return that reading tokens does not?",
     "The spaces inside the line",
     ["Only the first word of the line", "The position of the line in the file", "Nothing, both reads behave the same"],
     "A line read keeps everything up to the newline, including the blanks that separate the words."),

    ("What is EOF?",
     "The marker that the input has no more data",
     ["A special character the user types last", "An error the reader raises on bad input", "The end of the first line"],
     "Reads past the end return this marker, which is how a loop stops when no count was given."),

    ("Why do many exercises put a count on the first line?",
     "So the program knows how many items follow without relying on EOF",
     ["Because the first line is ignored anyway", "To make the input file longer", "Because tokens cannot be counted"],
     "The count turns an open-ended read into a bounded loop, which is easier to get right."),

    ("What is parsing?",
     "Turning text into a value the program can compute with",
     ["Printing a value as text", "Sorting the input records", "Splitting text on every space"],
     "The text '42' only becomes the number 42 after a conversion step runs."),

    ("What does a parsing failure usually mean?",
     "The text did not have the shape the parser expected",
     ["The program ran out of memory", "The input was completely empty", "The output buffer was full"],
     "A parser walks the characters one by one and reports the spot where the shape broke."),

    ("What happens when text like '12abc' is converted to a whole number?",
     "It fails, because the whole text is not a number",
     ["It returns 12 and ignores the rest", "It returns 0", "It loops forever looking for more digits"],
     "Conversion expects every character to belong to the number, so the trailing letters make the text invalid."),

    ("Why should parsed values be checked before use?",
     "A bad conversion can crash or silently produce a wrong value",
     ["Numbers are always valid", "The compiler rejects bad input before it runs", "The operating system filters the input"],
     "Input comes from outside the program, so nothing about its shape can be taken for granted."),

    ("What is the result of splitting 'a  b   c' on whitespace?",
     "Three pieces: a, b and c",
     ["Five pieces, three of them empty", "One piece with the spaces kept", "Two pieces, a and b c"],
     "A run of whitespace collapses into a single separator, so no empty pieces appear between words."),

    ("What does trimming text before parsing protect against?",
     "Leading or trailing blanks that are not part of the value",
     ["Duplicate letters in the value", "Numbers that are too large to hold", "Input that arrives out of order"],
     "A space before or after the value is not part of the number, so it has to be removed first."),

    ("What does the newline escape sequence mean in output?",
     "End this line and start the next one",
     ["Print an extra blank line", "Insert a tab character", "End the program"],
     "Without it every print lands on the same line and the output becomes impossible to read."),

    ("What does printing a number with a fixed number of decimals do?",
     "Shows the same number of digits after the point every time",
     ["Rounds the value to a whole number", "Adds leading zeros before the point", "Switches the value to scientific notation"],
     "The format decides how many fractional digits appear, which keeps a column of numbers aligned."),

    ("What is padding in formatted output?",
     "Spaces added so every field reaches the same width",
     ["Characters removed from the end of the value", "A border drawn around the output", "A leading zero added to every number"],
     "Padding is what makes a column of values line up, justified left or right as the format asks."),

    ("Why right-justify numbers in a table?",
     "So digits of the same place value line up",
     ["Because the numbers are sorted", "To make the output smaller", "Because left-justifying numbers is not allowed"],
     "The units digit sits at the right edge, which makes magnitudes comparable at a glance."),

    ("What does right-justifying a shorter value add, and on which side?",
     "Spaces, on the left",
     ["Spaces, on the right", "Zeros, on the left", "Zeros, on the right"],
     "The value is pushed toward the right edge, so the empty space stays in front of it."),

    ("What is buffered output?",
     "Text collected in memory before it is written to the destination",
     ["Text encrypted before it is printed", "Text printed twice for safety", "Text sorted before it is printed"],
     "Buffering avoids one write per line, but it also means text can sit unseen until the buffer flushes."),

    ("Why can a program's output appear only at the very end?",
     "The buffer is flushed when it fills or when the program exits",
     ["The output is written to a temporary file", "The judge only reads after the program ends", "Printing is queued by the processor"],
     "Nothing is lost; the text simply waits in the buffer until the runtime decides to write it."),

    ("What is the classic mistake when mixing line reads with token reads?",
     "The newline left by a token read is eaten by the next line read",
     ["Tokens and lines cannot be mixed at all", "The line read returns the count instead", "The read buffer grows without bound"],
     "A token read stops before the newline, so the following line read sees an empty leftover line."),

    ("What is a delimiter?",
     "The text that separates fields in the input",
     ["The first field of the input", "The last character of the file", "A marker that ends the output"],
     "Commas, tabs and spaces are delimiters; knowing the delimiter is the first step of any parser."),

    ("What does CSV stand for?",
     "Comma-separated values",
     ["Character-stream verification", "Computed string values", "Column-separated variables"],
     "Each line holds one record and the commas split that record into its fields."),

    ("Why can a comma inside a CSV field break a naive parser?",
     "The parser cannot tell a separator from part of the value",
     ["Commas are always removed from fields", "The field is silently skipped", "CSV forbids commas inside fields"],
     "Quoting marks which commas are data, which is why CSV readers understand quotes."),

    ("What is the usual shape of line-oriented input?",
     "A count on the first line, then one record per line",
     ["One record spread across many files", "Records in random order ending with a sentinel word", "Binary blocks of a fixed size"],
     "Reading the count first and looping that many times is the pattern most exercises rely on."),

    ("What is a sentinel value in a read loop?",
     "A special value that marks the end of the data",
     ["The largest value in the input", "The first value of the input", "A value chosen at random by the reader"],
     "Instead of counting records, the loop stops as soon as the sentinel appears."),

    ("What do reading a file and reading standard input have in common?",
     "The same reads work on both, line or token at a time",
     ["Nothing, they need completely different code", "Files need a password to open", "Standard input cannot be buffered"],
     "Both are streams: the program pulls bytes through the same interface either way."),

    ("What is a stream?",
     "A sequence of values read or written in order",
     ["A fixed-size array held in memory", "A background thread", "A kind of loop"],
     "The program does not know the length in advance; it just asks for the next piece."),

    ("Why is building output in a buffer before printing often faster?",
     "It avoids a separate write for every piece of output",
     ["It compresses the text", "It sorts the lines alphabetically", "It removes duplicate lines"],
     "One write of a large text costs far less than many small writes, which matters inside a tight loop."),

    ("What is the risk of reading the whole input with no limit on its size?",
     "A huge or endless input exhausts memory",
     ["The program reads only the first line", "The operating system truncates the file", "The parser stops at the first error"],
     "Reading everything at once is convenient, but the whole input has to fit in memory."),

    ("What does the position in a parse error message usually point at?",
     "Where the text stopped matching the expected shape",
     ["The line where the program started", "The end of the file", "The first character of the input"],
     "The message counts characters or lines consumed, so the offending spot is where the counting stopped."),

    ("What is the first step of processing any formatted input?",
     "Decide what the fields are and what separates them",
     ["Convert every token to a number", "Sort the input lines", "Count the total characters"],
     "Once the fields and the delimiter are known, parsing becomes a mechanical step."),
]

PROBLEMS = [
    {
        "title": "Sum of a line",
        "description": (
            "Read N on the first line, then N whole numbers on the next line. Print their sum. "
            "This is the shape of most beginner input: a count, then one record line."
        ),
        "inputs": [
            "3\n1 2 3\n",
            "5\n10 -4 0 7 2\n",
            "4\n100 200 300 -50\n",
        ],
        "hints": [
            "Read N first, then loop N times",
            "Keep a running total instead of storing the values",
            "Print the total once, after the loop",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = data[1:1 + n]\n"
                "# TODO: add the values and print the total\n"
                "print(0)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long total = 0;\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            // TODO: add each value to the total\n"
                "        }\n"
                "        System.out.println(total);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "long total = 0;\n"
                "for (int i = 0; i < n; i++)\n"
                "{\n"
                "    // TODO: add each value to the total\n"
                "}\n"
                "Console.WriteLine(total);\n"
            ),
            "cpp": (
                "#include <iostream>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    long long total = 0;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        long long value;\n"
                "        std::cin >> value;\n"
                "        // TODO: add the value to the total\n"
                "    }\n"
                "    std::cout << total << std::endl;\n"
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
                "    let mut total: i64 = 0;\n"
                "    for _ in 0..n {\n"
                "        let value: i64 = it.next().unwrap().parse().unwrap();\n"
                "        // TODO: add the value to the total\n"
                "    }\n"
                "    println!(\"{}\", total);\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "total = sum(int(v) for v in data[1:1 + n])\n"
                "print(total)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        long total = 0;\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            total += sc.nextLong();\n"
                "        }\n"
                "        System.out.println(total);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "long total = 0;\n"
                "for (int i = 0; i < n; i++)\n"
                "{\n"
                "    total += long.Parse(tokens[1 + i]);\n"
                "}\n"
                "Console.WriteLine(total);\n"
            ),
            "cpp": (
                "#include <iostream>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    long long total = 0;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        long long value;\n"
                "        std::cin >> value;\n"
                "        total += value;\n"
                "    }\n"
                "    std::cout << total << std::endl;\n"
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
                "    let mut total: i64 = 0;\n"
                "    for _ in 0..n {\n"
                "        let value: i64 = it.next().unwrap().parse().unwrap();\n"
                "        total += value;\n"
                "    }\n"
                "    println!(\"{}\", total);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Read until EOF",
        "description": (
            "Read whole numbers until the input ends and print their sum. No count is given: "
            "the loop ends when there is nothing left to read."
        ),
        "inputs": [
            "1\n2\n3\n",
            "10 20\n30\n",
            "-5\n5\n0\n",
        ],
        "hints": [
            "Keep reading while another token exists",
            "Add each value as it arrives, no count needed",
            "Print the total once the input is exhausted",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "total = 0\n"
                "# TODO: read every remaining number and add it to the total\n"
                "print(total)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        long total = 0;\n"
                "        // TODO: read while there is another token and add it to the total\n"
                "        System.out.println(total);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "long total = 0;\n"
                "foreach (var token in Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries))\n"
                "{\n"
                "    // TODO: add each parsed token to the total\n"
                "}\n"
                "Console.WriteLine(total);\n"
            ),
            "cpp": (
                "#include <iostream>\n\n"
                "int main() {\n"
                "    long long total = 0;\n"
                "    long long value;\n"
                "    // TODO: read until the input ends and add each value to the total\n"
                "    std::cout << total << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut total: i64 = 0;\n"
                "    // TODO: add every number in the input to the total\n"
                "    println!(\"{}\", total);\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "total = 0\n"
                "for token in sys.stdin.read().split():\n"
                "    total += int(token)\n"
                "print(total)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        long total = 0;\n"
                "        while (sc.hasNextLong()) {\n"
                "            total += sc.nextLong();\n"
                "        }\n"
                "        System.out.println(total);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "long total = 0;\n"
                "foreach (var token in Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries))\n"
                "{\n"
                "    total += long.Parse(token);\n"
                "}\n"
                "Console.WriteLine(total);\n"
            ),
            "cpp": (
                "#include <iostream>\n\n"
                "int main() {\n"
                "    long long total = 0;\n"
                "    long long value;\n"
                "    while (std::cin >> value) {\n"
                "        total += value;\n"
                "    }\n"
                "    std::cout << total << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut total: i64 = 0;\n"
                "    for token in input.split_whitespace() {\n"
                "        total += token.parse::<i64>().unwrap();\n"
                "    }\n"
                "    println!(\"{}\", total);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Fixed-width table",
        "description": (
            "Read N, then N records of a name and a whole number. Print each record with the name "
            "left-justified in 10 columns, a vertical bar, and the number right-justified in 5 columns."
        ),
        "inputs": [
            "2\nAlice 30\nBob 5\n",
            "1\nXi 7\n",
            "3\nAnn 100\nJo 4\nK 65\n",
        ],
        "hints": [
            "Read N and loop N times, one record per line",
            "Pad the name with spaces on the right up to 10 columns",
            "Pad the number with spaces on the left up to 5 columns",
        ],
        "starter": {
            "python": (
                "import sys\n\n"
                "lines = sys.stdin.read().split(\"\\n\")\n"
                "n = int(lines[0])\n"
                "for i in range(1, n + 1):\n"
                "    name, value = lines[i].split()\n"
                "    # TODO: print the name padded to 10, then '|', then the number padded to 5\n"
                "    print(\"\")\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        sc.nextLine();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String line = sc.nextLine();\n"
                "            // TODO: split the line and print the name in 10 columns, '|', the number in 5\n"
                "            System.out.println(\"\");\n"
                "        }\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var lines = Console.In.ReadToEnd().Split('\\n', StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(lines[0]);\n"
                "for (int i = 1; i <= n; i++)\n"
                "{\n"
                "    var parts = lines[i].Split(' ');\n"
                "    // TODO: print the name padded to 10, '|', the number padded to 5\n"
                "    Console.WriteLine(\"\");\n"
                "}\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <iomanip>\n"
                "#include <string>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::cin.ignore();\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        std::string line;\n"
                "        std::getline(std::cin, line);\n"
                "        // TODO: split the line and print the name in 10 columns, '|', the number in 5\n"
                "        std::cout << \"\" << std::endl;\n"
                "    }\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut lines = input.lines();\n"
                "    let n: usize = lines.next().unwrap().parse().unwrap();\n"
                "    for _ in 0..n {\n"
                "        let line = lines.next().unwrap();\n"
                "        // TODO: split the line and print the name padded to 10, '|', the number padded to 5\n"
                "        println!(\"\");\n"
                "    }\n"
                "}\n"
            ),
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "lines = sys.stdin.read().split(\"\\n\")\n"
                "n = int(lines[0])\n"
                "for i in range(1, n + 1):\n"
                "    name, value = lines[i].split()\n"
                "    print(f\"{name:<10}|{int(value):>5}\")\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        sc.nextLine();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String line = sc.nextLine();\n"
                "            String[] parts = line.split(\" \");\n"
                "            String name = parts[0];\n"
                "            int value = Integer.parseInt(parts[1]);\n"
                "            System.out.println(String.format(\"%-10s|%5d\", name, value));\n"
                "        }\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var lines = Console.In.ReadToEnd().Split('\\n', StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(lines[0]);\n"
                "for (int i = 1; i <= n; i++)\n"
                "{\n"
                "    var parts = lines[i].Split(' ');\n"
                "    Console.WriteLine($\"{parts[0],-10}|{int.Parse(parts[1]),5}\");\n"
                "}\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <iomanip>\n"
                "#include <string>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::cin.ignore();\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        std::string line;\n"
                "        std::getline(std::cin, line);\n"
                "        std::size_t space = line.find(' ');\n"
                "        std::string name = line.substr(0, space);\n"
                "        int value = std::stoi(line.substr(space + 1));\n"
                "        std::cout << std::left << std::setw(10) << name << \"|\"\n"
                "                  << std::right << std::setw(5) << value << std::endl;\n"
                "    }\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut lines = input.lines();\n"
                "    let n: usize = lines.next().unwrap().parse().unwrap();\n"
                "    for _ in 0..n {\n"
                "        let line = lines.next().unwrap();\n"
                "        let mut parts = line.split_whitespace();\n"
                "        let name = parts.next().unwrap();\n"
                "        let value: i64 = parts.next().unwrap().parse().unwrap();\n"
                "        println!(\"{:<10}|{:>5}\", name, value);\n"
                "    }\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "io",
    "title": "Input & Output",
    "description": (
        "Reading and writing data is the first skill every judge expects: tokens or lines, "
        "a count or EOF, and output formatted so a column of values lines up."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}