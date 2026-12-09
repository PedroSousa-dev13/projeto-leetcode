"""Modulo 2/7 — Queues: 30 questoes de teoria e 3 problemas (5 linguagens)."""

THEORY = [
    ("In what order does a queue hand elements back?",
     "First in, first out",
     ["Last in, first out", "Largest value first", "Random order"],
     "Elements leave through the front in the same order they arrived at the back."),

    ("Where does an enqueue put the new element?",
     "At the back of the queue",
     ["At the front of the queue", "In sorted position", "Wherever there is space"],
     "Arrivals join the back so that older elements keep their place at the front."),

    ("What does dequeue do?",
     "Removes and returns the element at the front",
     ["Removes the element at the back", "Returns the back element without removing it", "Empties the whole queue"],
     "The front is the oldest element, so removing it preserves arrival order."),

    ("Which algorithm relies on a queue to visit level by level?",
     "Breadth-first search",
     ["Depth-first search", "Binary search", "Quicksort"],
     "BFS discovers neighbours in rings, and a first-in-first-out queue keeps those rings in order."),

    ("What is a circular buffer used for?",
     "Reusing a fixed array as a queue without shifting elements",
     ["Storing elements in sorted order", "Avoiding all memory allocation", "Keeping a stack of recent calls"],
     "Two indices wrap around the array, so the front moves without any element being copied."),

    ("What is the cost of enqueue and dequeue in a well-implemented queue?",
     "O(1)",
     ["O(n)", "O(log n)", "O(n^2)"],
     "Both ends are tracked directly, so neither operation depends on how many elements are stored."),

    ("Why is removing from the front of an array-based queue expensive?",
     "Every remaining element has to shift one position",
     ["The array must be sorted again", "The front element is the largest", "Arrays cannot store duplicates"],
     "Shifting n elements turns a constant operation into linear work, which is why circular buffers exist."),

    ("What is a deque?",
     "A queue that allows insertion and removal at both ends",
     ["A queue with two priorities", "Two separate queues joined together", "A queue that stores only integers"],
     "Double-ended queue: both the front and the back accept pushes and pops."),

    ("How does a priority queue differ from an ordinary queue?",
     "The next element is chosen by priority, not by arrival",
     ["It stores more elements", "It never blocks", "It is always faster"],
     "An ordinary queue is first-in, first-out; a priority queue serves the highest-priority element regardless of age."),

    ("What does the front operation do?",
     "Returns the oldest element without removing it",
     ["Removes the oldest element", "Returns the newest element", "Reverses the queue"],
     "Inspection is separate from removal, exactly like peek on a stack."),

    ("Which real-world system behaves like a queue?",
     "A checkout line",
     ["A pile of plates", "A sorted bookshelf", "A set of keys"],
     "Whoever arrived first is served first, which is the queue contract."),

    ("What should dequeue do when the queue is empty?",
     "Report or handle the underflow",
     ["Return zero", "Return the last element removed", "Block forever without a way out"],
     "There is no front element, so the caller must be told rather than handed a made-up value."),

    ("What is the space cost of a queue holding n elements?",
     "O(n)",
     ["O(1)", "O(log n)", "O(n^2)"],
     "Each element occupies one slot, so memory grows with the number stored."),

    ("Why does a breadth-first search find the shortest path in an unweighted graph?",
     "It visits nodes in order of distance from the start",
     ["It sorts the edges by weight", "It tries every path at once", "It visits the farthest nodes first"],
     "Because the queue releases nearer nodes first, the first time a node is reached it is by a shortest route."),

    ("What happens to an element's position when a new element is enqueued?",
     "It keeps its place and waits",
     ["It moves one step forward", "It is re-sorted", "It is removed"],
     "Enqueue only touches the back, so everything already waiting is untouched."),

    ("What is a blocking queue used for?",
     "Coordinating producers and consumers that run at different speeds",
     ["Sorting elements as they arrive", "Storing values without any limit", "Replacing a stack"],
     "When the queue is full or empty, the caller waits instead of failing, which paces the two sides."),

    ("Which structure would you use to simulate a printer that handles jobs in order?",
     "A queue",
     ["A stack", "A heap", "A hash table"],
     "Jobs are printed in the order they were submitted, which is first-in, first-out."),

    ("What is the difference between a queue and a stack in one sentence?",
     "A queue removes the oldest element, a stack the newest",
     ["A queue is faster than a stack", "A stack stores only numbers", "They are the same structure"],
     "The removal end is the whole difference: front for a queue, top for a stack."),

    ("Why does a sliding-window maximum use a deque?",
     "It keeps candidates at both ends, dropping the useless ones",
     ["It needs sorted storage", "It must store every value forever", "It avoids comparisons"],
     "New values enter at the back and expired values leave at the front, so the maximum stays at one end."),

    ("What is a queue's head also called?",
     "The front",
     ["The top", "The root", "The tail"],
     "The front is where elements leave; the back, or tail, is where they arrive."),

    ("What does it mean that a queue is a fair structure?",
     "Every element waits for the same amount of turns",
     ["It uses the least memory", "It never rejects an element", "It sorts by value"],
     "Arrival order is respected, so no element is served ahead of one that has waited longer."),

    ("When is a queue a poor fit?",
     "When the most recent item must be handled first",
     ["When order of arrival matters", "When work must be buffered", "When levels must be visited in order"],
     "Handling the newest first is last-in, first-out, which is what a stack provides."),

    ("How many elements does dequeue change?",
     "One: the element at the front is removed",
     ["Every remaining element moves", "Nothing, it only reads", "Two: front and back"],
     "A proper queue removes one element; shifting the rest is the array implementation's mistake."),

    ("What is the result of enqueueing 1, 2, 3 and then dequeueing twice?",
     "The values 1 and 2, in that order",
     ["The values 3 and 2, in that order", "The value 3 twice", "Nothing, the queue is empty"],
     "First in, first out: the oldest two elements are the ones that leave."),

    ("Why does a task scheduler often use a queue?",
     "Tasks should run in the order they were submitted",
     ["Tasks must run by priority only", "Tasks must run in reverse order", "Tasks must never wait"],
     "A fair first-come, first-served policy is exactly the queue discipline."),

    ("What does it mean when a queue is bounded?",
     "It has a maximum number of elements",
     ["It can only store numbers", "It is stored on disk", "It has no front"],
     "A bounded queue must decide what to do when full: reject the new element or make the caller wait."),

    ("Which operation reads the back of the queue?",
     "Inspecting the last element added, without removing it",
     ["Removing the last element added", "Removing the first element added", "Sorting the queue"],
     "The back is the most recent arrival, and inspecting it leaves the queue unchanged."),

    ("What is the main advantage of a linked list queue over an array queue?",
     "Removing from the front needs no shifting",
     ["It uses less memory per element", "It keeps elements sorted", "It allows random access"],
     "A linked list simply moves the head pointer, while an array must move every remaining element."),

    ("What does a queue guarantee about two elements enqueued in order?",
     "The first one is dequeued first",
     ["The larger one is dequeued first", "The newer one is dequeued first", "Their order is undefined"],
     "That ordering guarantee is the defining property of a queue."),

    ("Why can a queue be used to buffer input that arrives faster than it is processed?",
     "It holds the arrivals in order until the consumer catches up",
     ["It discards the extra input", "It speeds up the producer", "It sorts the input by size"],
     "The queue absorbs the burst, and the consumer drains it in the original order."),
]

PROBLEMS = [
    {
        "title": "Queue Operations",
        "description": (
            "Read n followed by n operations. Each operation is either push X, which puts X at the back, "
            "or pop, which removes the element at the front. For every pop print the value removed, or "
            "empty when there is nothing to remove. Print each answer on its own line."
        ),
        "hints": [
            "A pop with no elements must print empty instead of failing.",
            "push is followed by its value, so the reader must consume two tokens.",
        ],
        "inputs": [
            "5\npush 1\npush 2\npop\npop\npop\n",
            "3\npop\npush 9\npop\n",
            "4\npush 5\npush 6\npush 7\npop\n",
            "6\npush 1\npop\npush 2\npop\npush 3\npop\n",
            "7\npush 10\npush 20\npop\npush 30\npop\npop\npop\n",
        ],
        "starter": {
            "python": "import sys\nfrom collections import deque\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nqueue = deque()\n# TODO: run the operations and print each popped value\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        Deque<Integer> queue = new ArrayDeque<>();\n        // TODO: run the operations and print each popped value\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nvar queue = new Queue<int>();\n// TODO: run the operations and print each popped value\n",
            "cpp": "#include <iostream>\n#include <string>\n#include <deque>\n\nint main() {\n    int n;\n    std::cin >> n;\n    std::deque<int> queue;\n    // TODO: run the operations and print each popped value\n    return 0;\n}\n",
            "rust": "use std::collections::VecDeque;\nuse std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let mut queue: VecDeque<i64> = VecDeque::new();\n    // TODO: run the operations and print each popped value\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n"
                "from collections import deque\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "queue = deque()\n"
                "out = []\n"
                "i = 1\n"
                "for _ in range(n):\n"
                "    op = data[i]\n"
                "    i += 1\n"
                "    if op == 'push':\n"
                "        queue.append(int(data[i]))\n"
                "        i += 1\n"
                "    else:\n"
                "        out.append(str(queue.popleft()) if queue else 'empty')\n"
                "print(\"\\n\".join(out))\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        Deque<Integer> queue = new ArrayDeque<>();\n"
                "        StringBuilder out = new StringBuilder();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String op = sc.next();\n"
                "            if (op.equals(\"push\")) {\n"
                "                queue.addLast(sc.nextInt());\n"
                "            } else {\n"
                "                if (out.length() > 0) out.append('\\n');\n"
                "                out.append(queue.isEmpty() ? \"empty\" : String.valueOf(queue.pollFirst()));\n"
                "            }\n"
                "        }\n"
                "        System.out.println(out);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var queue = new Queue<int>();\n"
                "var output = new List<string>();\n"
                "int i = 1;\n"
                "for (int step = 0; step < n; step++)\n"
                "{\n"
                "    string op = tokens[i++];\n"
                "    if (op == \"push\")\n"
                "    {\n"
                "        queue.Enqueue(int.Parse(tokens[i++]));\n"
                "    }\n"
                "    else\n"
                "    {\n"
                "        output.Add(queue.Count > 0 ? queue.Dequeue().ToString() : \"empty\");\n"
                "    }\n"
                "}\n"
                "Console.WriteLine(string.Join(\"\\n\", output));\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <string>\n"
                "#include <deque>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::deque<int> queue;\n"
                "    std::vector<std::string> out;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        std::string op;\n"
                "        std::cin >> op;\n"
                "        if (op == \"push\") {\n"
                "            int value;\n"
                "            std::cin >> value;\n"
                "            queue.push_back(value);\n"
                "        } else {\n"
                "            if (queue.empty()) {\n"
                "                out.push_back(\"empty\");\n"
                "            } else {\n"
                "                out.push_back(std::to_string(queue.front()));\n"
                "                queue.pop_front();\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    for (size_t i = 0; i < out.size(); i++) {\n"
                "        if (i) std::cout << '\\n';\n"
                "        std::cout << out[i];\n"
                "    }\n"
                "    std::cout << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::collections::VecDeque;\n"
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let n: usize = it.next().unwrap().parse().unwrap();\n"
                "    let mut queue: VecDeque<i64> = VecDeque::new();\n"
                "    let mut out: Vec<String> = Vec::new();\n"
                "    for _ in 0..n {\n"
                "        let op = it.next().unwrap().to_string();\n"
                "        if op == \"push\" {\n"
                "            queue.push_back(it.next().unwrap().parse().unwrap());\n"
                "        } else {\n"
                "            out.push(match queue.pop_front() {\n"
                "                Some(v) => v.to_string(),\n"
                "                None => \"empty\".to_string(),\n"
                "            });\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", out.join(\"\\n\"));\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Hot Potato",
        "description": (
            "Read n, then k, then n names. The names stand in a circle and every k-th one is eliminated, "
            "starting the count at the first name. Print the last name remaining. Passing the potato is a "
            "queue rotation: move k-1 names to the back, then remove the one at the front."
        ),
        "hints": [
            "Rotating k-1 times and then removing the front gives the same elimination order as counting.",
            "Stop when a single name is left; that name is the answer.",
        ],
        "inputs": [
            "3 2\nana bruno carla\n",
            "1 5\nso\n",
            "2 3\na b\n",
            "5 3\na b c d e\n",
            "4 2\nw x y z\n",
        ],
        "starter": {
            "python": "import sys\nfrom collections import deque\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nk = int(data[1])\nnames = data[2:2 + n]\nqueue = deque(names)\n# TODO: rotate and eliminate until one name is left\nprint(\"?\")\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int k = sc.nextInt();\n        Deque<String> queue = new ArrayDeque<>();\n        for (int i = 0; i < n; i++) queue.addLast(sc.next());\n        // TODO: rotate and eliminate until one name is left\n        System.out.println(\"?\");\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nint k = int.Parse(tokens[1]);\nvar queue = new Queue<string>(tokens.Skip(2).Take(n));\n// TODO: rotate and eliminate until one name is left\nConsole.WriteLine(\"?\");\n",
            "cpp": "#include <iostream>\n#include <string>\n#include <deque>\n\nint main() {\n    int n, k;\n    std::cin >> n >> k;\n    std::deque<std::string> queue;\n    for (int i = 0; i < n; i++) {\n        std::string name;\n        std::cin >> name;\n        queue.push_back(name);\n    }\n    // TODO: rotate and eliminate until one name is left\n    std::cout << \"?\" << std::endl;\n    return 0;\n}\n",
            "rust": "use std::collections::VecDeque;\nuse std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let k: usize = it.next().unwrap().parse().unwrap();\n    let mut queue: VecDeque<String> = (0..n).map(|_| it.next().unwrap().to_string()).collect();\n    // TODO: rotate and eliminate until one name is left\n    println!(\"?\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n"
                "from collections import deque\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "k = int(data[1])\n"
                "names = data[2:2 + n]\n"
                "queue = deque(names)\n"
                "while len(queue) > 1:\n"
                "    for _ in range(k - 1):\n"
                "        queue.append(queue.popleft())\n"
                "    queue.popleft()\n"
                "print(queue[0])\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int k = sc.nextInt();\n"
                "        Deque<String> queue = new ArrayDeque<>();\n"
                "        for (int i = 0; i < n; i++) queue.addLast(sc.next());\n"
                "        while (queue.size() > 1) {\n"
                "            for (int i = 0; i < k - 1; i++) queue.addLast(queue.pollFirst());\n"
                "            queue.pollFirst();\n"
                "        }\n"
                "        System.out.println(queue.peekFirst());\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "int k = int.Parse(tokens[1]);\n"
                "var queue = new Queue<string>(tokens.Skip(2).Take(n));\n"
                "while (queue.Count > 1)\n"
                "{\n"
                "    for (int i = 0; i < k - 1; i++)\n"
                "    {\n"
                "        queue.Enqueue(queue.Dequeue());\n"
                "    }\n"
                "    queue.Dequeue();\n"
                "}\n"
                "Console.WriteLine(queue.Peek());\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <string>\n"
                "#include <deque>\n\n"
                "int main() {\n"
                "    int n, k;\n"
                "    std::cin >> n >> k;\n"
                "    std::deque<std::string> queue;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        std::string name;\n"
                "        std::cin >> name;\n"
                "        queue.push_back(name);\n"
                "    }\n"
                "    while (queue.size() > 1) {\n"
                "        for (int i = 0; i < k - 1; i++) {\n"
                "            queue.push_back(queue.front());\n"
                "            queue.pop_front();\n"
                "        }\n"
                "        queue.pop_front();\n"
                "    }\n"
                "    std::cout << queue.front() << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::collections::VecDeque;\n"
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let n: usize = it.next().unwrap().parse().unwrap();\n"
                "    let k: usize = it.next().unwrap().parse().unwrap();\n"
                "    let mut queue: VecDeque<String> = (0..n).map(|_| it.next().unwrap().to_string()).collect();\n"
                "    while queue.len() > 1 {\n"
                "        for _ in 0..k - 1 {\n"
                "            if let Some(front) = queue.pop_front() {\n"
                "                queue.push_back(front);\n"
                "            }\n"
                "        }\n"
                "        queue.pop_front();\n"
                "    }\n"
                "    println!(\"{}\", queue.front().unwrap());\n"
                "}\n"
            ),
        },
    },
    {
        "title": "First Unique Character",
        "description": (
            "Read one word and print the first character that appears exactly once in it, or a single "
            "dash when every character repeats. Counting is the queue-friendly part: a first pass tallies "
            "occurrences, a second pass takes the first character whose tally is one."
        ),
        "hints": [
            "Two passes are enough: count, then look for the first character with a count of one.",
            "When nothing is unique, the answer is a single dash.",
        ],
        "inputs": ["aabbc\n", "abcabd\n", "aabb\n", "zzz\n", "aabbccddeeffg\n"],
        "starter": {
            "python": "import sys\n\ntokens = sys.stdin.read().split()\nword = tokens[0] if tokens else \"\"\n# TODO: find the first character that appears exactly once\nprint(\"-\")\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        String word = sc.hasNext() ? sc.next() : \"\";\n        // TODO: find the first character that appears exactly once\n        System.out.println(\"-\");\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nstring word = tokens.Length > 0 ? tokens[0] : \"\";\n// TODO: find the first character that appears exactly once\nConsole.WriteLine(\"-\");\n",
            "cpp": "#include <iostream>\n#include <string>\n\nint main() {\n    std::string word;\n    std::cin >> word;\n    // TODO: find the first character that appears exactly once\n    std::cout << '-' << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let word = input.split_whitespace().next().unwrap_or(\"\");\n    // TODO: find the first character that appears exactly once\n    println!(\"-\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n"
                "from collections import Counter\n\n"
                "tokens = sys.stdin.read().split()\n"
                "word = tokens[0] if tokens else \"\"\n"
                "counts = Counter(word)\n"
                "answer = '-'\n"
                "for ch in word:\n"
                "    if counts[ch] == 1:\n"
                "        answer = ch\n"
                "        break\n"
                "print(answer)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        String word = sc.hasNext() ? sc.next() : \"\";\n"
                "        Map<Character, Integer> counts = new HashMap<>();\n"
                "        for (char ch : word.toCharArray()) counts.merge(ch, 1, Integer::sum);\n"
                "        char answer = '-';\n"
                "        for (char ch : word.toCharArray()) {\n"
                "            if (counts.get(ch) == 1) { answer = ch; break; }\n"
                "        }\n"
                "        System.out.println(answer);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "string word = tokens.Length > 0 ? tokens[0] : \"\";\n"
                "var counts = new Dictionary<char, int>();\n"
                "foreach (char ch in word)\n"
                "{\n"
                "    counts[ch] = counts.TryGetValue(ch, out int seen) ? seen + 1 : 1;\n"
                "}\n"
                "char answer = '-';\n"
                "foreach (char ch in word)\n"
                "{\n"
                "    if (counts[ch] == 1) { answer = ch; break; }\n"
                "}\n"
                "Console.WriteLine(answer);\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <string>\n"
                "#include <map>\n\n"
                "int main() {\n"
                "    std::string word;\n"
                "    std::cin >> word;\n"
                "    std::map<char, int> counts;\n"
                "    for (char ch : word) counts[ch]++;\n"
                "    char answer = '-';\n"
                "    for (char ch : word) {\n"
                "        if (counts[ch] == 1) { answer = ch; break; }\n"
                "    }\n"
                "    std::cout << answer << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::collections::HashMap;\n"
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let word = input.split_whitespace().next().unwrap_or(\"\");\n"
                "    let mut counts: HashMap<char, usize> = HashMap::new();\n"
                "    for ch in word.chars() {\n"
                "        *counts.entry(ch).or_insert(0) += 1;\n"
                "    }\n"
                "    let mut answer = '-';\n"
                "    for ch in word.chars() {\n"
                "        if counts[&ch] == 1 {\n"
                "            answer = ch;\n"
                "            break;\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", answer);\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "queues",
    "title": "Queues",
    "description": (
        "Arrivals join the back and leave through the front. That one rule drives buffers, "
        "schedulers and the level-by-level visit that makes breadth-first search correct."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}
