"""Modulo 1/7 — Stacks: 30 questoes de teoria e 3 problemas (5 linguagens).

Cada problema le apenas tokens do stdin, para o mesmo codigo funcionar nas cinco
linguagens sem depender de leitura linha a linha.
"""

THEORY = [
    ("Which end of a stack do push and pop operate on?",
     "The top, the end written most recently",
     ["The bottom, where the first element sits", "Either end, whichever the caller picks", "The element in the middle"],
     "A stack only ever touches its top, which is why the newest element is the first one to leave."),

    ("In what order does a stack hand elements back?",
     "Last in, first out",
     ["First in, first out", "Smallest value first", "The order they were inserted"],
     "Push places an element on top and pop removes from the top, so the most recent arrival leaves first."),

    ("What must code do before calling pop on a stack?",
     "Check that the stack is not empty",
     ["Sort the stack", "Copy the whole stack", "Nothing, pop is always safe"],
     "Popping an empty stack is an underflow: the operation has no element to return."),

    ("What is the cost of push and pop on a stack backed by a dynamic array?",
     "O(1) amortised",
     ["O(n) every time", "O(log n)", "O(n log n)"],
     "Each push is constant work, and the rare resize is paid for across the pushes that caused it."),

    ("Which structure fits checking that brackets are balanced?",
     "A stack",
     ["A queue", "A sorted list", "A hash set"],
     "Every closing bracket must match the most recent opening one, which is exactly the last element pushed."),

    ("What does peek do on a stack?",
     "Returns the top element without removing it",
     ["Removes the top element", "Returns the bottom element", "Empties the stack"],
     "Peek exists so code can inspect the top while leaving the stack unchanged."),

    ("In an array-backed stack, what does the index of the top element also tell you?",
     "How many elements the stack currently holds",
     ["How much memory the array reserved", "The largest value stored", "How many pushes ever happened"],
     "The top index is the count minus one, so it doubles as the size of the stack."),

    ("What happens to the elements under the top when you push?",
     "They stay exactly where they are",
     ["They move down one slot", "They are re-sorted", "They are discarded"],
     "A push only writes a new top; everything already stored keeps its position and order."),

    ("Why does a recursive function grow the call stack?",
     "Each call keeps its own frame until it returns",
     ["Each call copies the previous result", "Recursion allocates a new thread", "The compiler stores calls in a file"],
     "A frame holds the local state of one call, so nested calls pile up until they unwind."),

    ("What is a stack overflow?",
     "Pushing beyond the space reserved for the stack",
     ["Popping from an empty stack", "A stack that holds strings", "Two stacks sharing memory"],
     "The stack has a fixed region; exceeding it is a fatal error rather than a recoverable one."),

    ("Which traversal uses an explicit stack to avoid recursion?",
     "Depth-first search",
     ["Breadth-first search", "Binary search", "Merge sort"],
     "DFS dives as deep as it can and needs to remember the way back, which is a last-in-first-out job."),

    ("What is the value of the postfix expression 3 4 +?",
     "7",
     ["12", "34", "1"],
     "Postfix applies the operator to the two values before it, so 3 and 4 are added."),

    ("Why is postfix easier to evaluate than infix?",
     "It needs no operator precedence rules",
     ["It uses fewer numbers", "It never needs a stack", "It only works with integers"],
     "The order of operations is already encoded in the token sequence, so one left-to-right pass is enough."),

    ("What does a linked-list-backed stack do on push?",
     "Adds a node at the head",
     ["Adds a node at the tail", "Rebuilds the whole list", "Inserts in sorted order"],
     "The head is the top, so inserting there keeps push constant time."),

    ("When is a stack the wrong choice?",
     "When items must be served in arrival order",
     ["When the newest item matters most", "When order must be undone", "When nesting must be tracked"],
     "Serving in arrival order is first-in, first-out, which is the queue contract."),

    ("How many elements can a stack hold?",
     "As many as the memory allocated to it allows",
     ["Exactly 100", "Only as many as its type allows", "One at a time"],
     "The limit is capacity, not a fixed count: an array stack resizes and a linked stack grows per node."),

    ("Which everyday object behaves like a stack?",
     "A pile of plates",
     ["A queue at a till", "A bookshelf sorted by author", "A round table"],
     "You take the plate on top, which is the last one placed there."),

    ("Why is a stack the natural fit for undo?",
     "The most recent action is the first to undo",
     ["Actions are undone alphabetically", "Undo must be random", "The oldest action is the most important"],
     "Undo walks backwards through history, and backwards through history is a stack."),

    ("What does amortised O(1) mean for a stack that grows by doubling?",
     "Occasional resizes average out to constant cost per push",
     ["Every push is guaranteed to be free", "The stack never resizes", "Pushes become slower over time"],
     "Doubling copies n elements once, and that cost is spread over the n pushes it enables."),

    ("What is the minimal set of operations a stack must offer?",
     "Push, pop, and a way to inspect the top",
     ["Push, pop, and a search by value", "Push, pop, and iteration from the bottom", "Insert and remove at any position"],
     "Everything else is built on those three; searching is not part of the contract."),

    ("You push 1, 2 and 3, then pop twice. What remains on the stack?",
     "1",
     ["2", "3", "Nothing"],
     "Popping removes 3 and then 2, so the first element pushed is what is left."),

    ("What is a monotonic stack used for?",
     "Finding next greater or smaller elements in linear time",
     ["Sorting an array in place", "Storing values in sorted order forever", "Reversing a linked list"],
     "Candidates that can no longer win are popped, so each element enters and leaves once."),

    ("Why does backtracking suit a stack?",
     "The last decision made is the first to be undone",
     ["Decisions are independent of each other", "Backtracking never revisits a state", "It avoids storing any state"],
     "Exploring and retreating mirrors push and pop, so the most recent choice is the one reverted."),

    ("Which of these is not a stack operation?",
     "Enqueue",
     ["Push", "Pop", "Peek"],
     "Enqueue belongs to a queue: it adds at the back rather than the top."),

    ("What is the difference between a stack and the call stack?",
     "The call stack is the runtime's own record of active calls",
     ["They are the same object", "A stack holds only numbers", "The call stack is stored on disk"],
     "One is a data structure you build, the other is maintained by the runtime for function calls."),

    ("How does a stack help convert infix to postfix?",
     "It holds operators until precedence allows them out",
     ["It stores the numbers in order", "It sorts the operators alphabetically", "It removes all parentheses first"],
     "Operators wait on the stack while higher-precedence work is emitted ahead of them."),

    ("What is the space cost of a stack holding n elements?",
     "O(n)",
     ["O(1)", "O(log n)", "O(n^2)"],
     "Each element occupies one slot, so memory grows in proportion to how many are stored."),

    ("What should code do when a pop is requested and the stack is empty?",
     "Report or handle the underflow instead of returning garbage",
     ["Return zero silently", "Return the last value ever popped", "Grow the stack"],
     "An empty stack has no top, so the caller must be told rather than given a made-up value."),

    ("Which problem is naturally solved by pushing and popping along a scan?",
     "Matching each element with the nearest previous one that satisfies a condition",
     ["Sorting the input", "Computing every pair of elements", "Finding the median"],
     "Keeping the unresolved candidates on a stack finds the nearest match in a single pass."),

    ("Why does a stack make a good choice for nested structures?",
     "Nesting opens and closes in last-in, first-out order",
     ["Nesting is always two levels deep", "Nested items are unordered", "It flattens the structure"],
     "The innermost structure closes first, which is precisely the top of the stack."),
]

PROBLEMS = [
    {
        "title": "Balanced Brackets",
        "description": (
            "Read one string made only of the characters ()[]{} and decide whether every bracket is "
            "closed by the matching kind, in the right order. Print yes when the string is balanced and "
            "no otherwise. A stack is the natural tool: an opening bracket waits on top until its "
            "closing partner arrives."
        ),
        "hints": [
            "Push every opening bracket; a closing bracket must match the element on top.",
            "The string is balanced only if the stack is empty at the end as well.",
        ],
        "inputs": ["()[]{}\n", "(]\n", "([{}])\n", "((()))\n", "())(()\n"],
        "starter": {
            "python": "import sys\n\ntokens = sys.stdin.read().split()\ns = tokens[0] if tokens else \"\"\n# TODO: use a stack to check the brackets\nprint(\"?\")\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        String s = sc.hasNext() ? sc.next() : \"\";\n        // TODO: use a stack to check the brackets\n        System.out.println(\"?\");\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nstring s = tokens.Length > 0 ? tokens[0] : \"\";\n// TODO: use a stack to check the brackets\nConsole.WriteLine(\"?\");\n",
            "cpp": "#include <iostream>\n#include <string>\n\nint main() {\n    std::string s;\n    std::cin >> s;\n    // TODO: use a stack to check the brackets\n    std::cout << \"?\" << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let s = input.split_whitespace().next().unwrap_or(\"\");\n    // TODO: use a stack to check the brackets\n    println!(\"?\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "tokens = sys.stdin.read().split()\n"
                "s = tokens[0] if tokens else \"\"\n"
                "stack = []\n"
                "pairs = {')': '(', ']': '[', '}': '{'}\n"
                "ok = True\n"
                "for ch in s:\n"
                "    if ch in '([{':\n"
                "        stack.append(ch)\n"
                "    elif ch in pairs:\n"
                "        if not stack or stack.pop() != pairs[ch]:\n"
                "            ok = False\n"
                "            break\n"
                "    else:\n"
                "        ok = False\n"
                "        break\n"
                "if stack:\n"
                "    ok = False\n"
                "print(\"yes\" if ok else \"no\")\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        String s = sc.hasNext() ? sc.next() : \"\";\n"
                "        Deque<Character> stack = new ArrayDeque<>();\n"
                "        boolean ok = true;\n"
                "        for (char ch : s.toCharArray()) {\n"
                "            if (ch == '(' || ch == '[' || ch == '{') {\n"
                "                stack.push(ch);\n"
                "            } else {\n"
                "                if (stack.isEmpty()) { ok = false; break; }\n"
                "                char top = stack.pop();\n"
                "                if ((ch == ')' && top != '(') || (ch == ']' && top != '[') || (ch == '}' && top != '{')) {\n"
                "                    ok = false;\n"
                "                    break;\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "        if (!stack.isEmpty()) ok = false;\n"
                "        System.out.println(ok ? \"yes\" : \"no\");\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "string s = tokens.Length > 0 ? tokens[0] : \"\";\n"
                "var stack = new Stack<char>();\n"
                "bool ok = true;\n"
                "foreach (char ch in s)\n"
                "{\n"
                "    if (ch == '(' || ch == '[' || ch == '{')\n"
                "    {\n"
                "        stack.Push(ch);\n"
                "    }\n"
                "    else\n"
                "    {\n"
                "        if (stack.Count == 0) { ok = false; break; }\n"
                "        char top = stack.Pop();\n"
                "        if ((ch == ')' && top != '(') || (ch == ']' && top != '[') || (ch == '}' && top != '{'))\n"
                "        {\n"
                "            ok = false;\n"
                "            break;\n"
                "        }\n"
                "    }\n"
                "}\n"
                "if (stack.Count > 0) ok = false;\n"
                "Console.WriteLine(ok ? \"yes\" : \"no\");\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <string>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    std::string s;\n"
                "    std::cin >> s;\n"
                "    std::vector<char> stack;\n"
                "    bool ok = true;\n"
                "    for (char ch : s) {\n"
                "        if (ch == '(' || ch == '[' || ch == '{') {\n"
                "            stack.push_back(ch);\n"
                "        } else {\n"
                "            if (stack.empty()) { ok = false; break; }\n"
                "            char top = stack.back();\n"
                "            stack.pop_back();\n"
                "            if ((ch == ')' && top != '(') || (ch == ']' && top != '[') || (ch == '}' && top != '{')) {\n"
                "                ok = false;\n"
                "                break;\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    if (!stack.empty()) ok = false;\n"
                "    std::cout << (ok ? \"yes\" : \"no\") << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let s = input.split_whitespace().next().unwrap_or(\"\");\n"
                "    let mut stack: Vec<char> = Vec::new();\n"
                "    let mut ok = true;\n"
                "    for ch in s.chars() {\n"
                "        if ch == '(' || ch == '[' || ch == '{' {\n"
                "            stack.push(ch);\n"
                "        } else {\n"
                "            match stack.pop() {\n"
                "                Some(top) if (ch == ')' && top == '(')\n"
                "                    || (ch == ']' && top == '[')\n"
                "                    || (ch == '}' && top == '{') => {}\n"
                "                _ => { ok = false; break; }\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    if !stack.is_empty() { ok = false; }\n"
                "    println!(\"{}\", if ok { \"yes\" } else { \"no\" });\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Next Greater Element",
        "description": (
            "Read n followed by n integers. For each position print the first value to its right that is "
            "strictly greater, or -1 when there is none. Print the answers on one line separated by single "
            "spaces. Scanning with a stack of still-unanswered positions does this in one pass."
        ),
        "hints": [
            "Keep the positions that are still waiting for a greater value, in decreasing value order.",
            "When the current value is greater than the top, it answers that position; pop and repeat.",
        ],
        "inputs": [
            "5\n2 1 2 4 3\n",
            "1\n7\n",
            "3\n3 2 1\n",
            "4\n1 3 2 4\n",
            "6\n5 4 3 2 1 6\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nvalues = [int(x) for x in data[1:1 + n]]\n# TODO: fill in the next greater element for each position\nprint(\" \".join([\"-1\"] * n))\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int[] values = new int[n];\n        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n        // TODO: fill in the next greater element for each position\n        StringBuilder sb = new StringBuilder();\n        for (int i = 0; i < n; i++) { if (i > 0) sb.append(' '); sb.append(-1); }\n        System.out.println(sb);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nvar values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n// TODO: fill in the next greater element for each position\nConsole.WriteLine(string.Join(\" \", values.Select(_ => -1)));\n",
            "cpp": "#include <iostream>\n#include <vector>\n\nint main() {\n    int n;\n    std::cin >> n;\n    std::vector<int> values(n);\n    for (int i = 0; i < n; i++) std::cin >> values[i];\n    // TODO: fill in the next greater element for each position\n    for (int i = 0; i < n; i++) {\n        if (i) std::cout << ' ';\n        std::cout << -1;\n    }\n    std::cout << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n    // TODO: fill in the next greater element for each position\n    let parts: Vec<String> = values.iter().map(|_| \"-1\".to_string()).collect();\n    println!(\"{}\", parts.join(\" \"));\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(x) for x in data[1:1 + n]]\n"
                "result = [-1] * n\n"
                "stack = []\n"
                "for i in range(n):\n"
                "    while stack and values[stack[-1]] < values[i]:\n"
                "        result[stack.pop()] = values[i]\n"
                "    stack.append(i)\n"
                "print(\" \".join(str(v) for v in result))\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[] values = new int[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n"
                "        int[] result = new int[n];\n"
                "        Arrays.fill(result, -1);\n"
                "        Deque<Integer> stack = new ArrayDeque<>();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            while (!stack.isEmpty() && values[stack.peek()] < values[i]) {\n"
                "                result[stack.pop()] = values[i];\n"
                "            }\n"
                "            stack.push(i);\n"
                "        }\n"
                "        StringBuilder sb = new StringBuilder();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            if (i > 0) sb.append(' ');\n"
                "            sb.append(result[i]);\n"
                "        }\n"
                "        System.out.println(sb);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n"
                "var result = Enumerable.Repeat(-1, n).ToArray();\n"
                "var stack = new Stack<int>();\n"
                "for (int i = 0; i < n; i++)\n"
                "{\n"
                "    while (stack.Count > 0 && values[stack.Peek()] < values[i])\n"
                "    {\n"
                "        result[stack.Pop()] = values[i];\n"
                "    }\n"
                "    stack.Push(i);\n"
                "}\n"
                "Console.WriteLine(string.Join(\" \", result));\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<int> values(n);\n"
                "    for (int i = 0; i < n; i++) std::cin >> values[i];\n"
                "    std::vector<int> result(n, -1);\n"
                "    std::vector<int> stack;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        while (!stack.empty() && values[stack.back()] < values[i]) {\n"
                "            result[stack.back()] = values[i];\n"
                "            stack.pop_back();\n"
                "        }\n"
                "        stack.push_back(i);\n"
                "    }\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        if (i) std::cout << ' ';\n"
                "        std::cout << result[i];\n"
                "    }\n"
                "    std::cout << std::endl;\n"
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
                "    let mut result = vec![-1i64; n];\n"
                "    let mut stack: Vec<usize> = Vec::new();\n"
                "    for i in 0..n {\n"
                "        while let Some(&top) = stack.last() {\n"
                "            if values[top] < values[i] {\n"
                "                result[top] = values[i];\n"
                "                stack.pop();\n"
                "            } else {\n"
                "                break;\n"
                "            }\n"
                "        }\n"
                "        stack.push(i);\n"
                "    }\n"
                "    let parts: Vec<String> = result.iter().map(|v| v.to_string()).collect();\n"
                "    println!(\"{}\", parts.join(\" \"));\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Evaluate Postfix",
        "description": (
            "Read n followed by n tokens forming a postfix expression: integers and the operators +, - "
            "and *. Print the integer result. Every operator applies to the two most recent values, so a "
            "stack of operands evaluates the whole expression in one left-to-right pass."
        ),
        "hints": [
            "Numbers are pushed; an operator pops two values, computes, and pushes the result back.",
            "The second value popped is the left operand: order matters for subtraction.",
        ],
        "inputs": [
            "3\n3 4 +\n",
            "3\n2 3 -\n",
            "3\n6 7 *\n",
            "5\n5 1 2 + *\n",
            "7\n9 3 4 * 2 - +\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\nn = int(data[0])\ntokens = data[1:1 + n]\n# TODO: evaluate the postfix expression with a stack\nprint(0)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        Deque<Long> stack = new ArrayDeque<>();\n        // TODO: evaluate the postfix expression with a stack\n        System.out.println(0);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nvar expr = tokens.Skip(1).Take(n).ToArray();\nvar stack = new Stack<long>();\n// TODO: evaluate the postfix expression with a stack\nConsole.WriteLine(0);\n",
            "cpp": "#include <iostream>\n#include <string>\n#include <vector>\n\nint main() {\n    int n;\n    std::cin >> n;\n    std::vector<long long> stack;\n    // TODO: evaluate the postfix expression with a stack\n    std::cout << 0 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let tokens: Vec<String> = it.take(n).map(|v| v.to_string()).collect();\n    // TODO: evaluate the postfix expression with a stack\n    println!(\"0\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "tokens = data[1:1 + n]\n"
                "stack = []\n"
                "for token in tokens:\n"
                "    if token in ('+', '-', '*'):\n"
                "        b = stack.pop()\n"
                "        a = stack.pop()\n"
                "        if token == '+':\n"
                "            stack.append(a + b)\n"
                "        elif token == '-':\n"
                "            stack.append(a - b)\n"
                "        else:\n"
                "            stack.append(a * b)\n"
                "    else:\n"
                "        stack.append(int(token))\n"
                "print(stack[-1])\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        Deque<Long> stack = new ArrayDeque<>();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            String token = sc.next();\n"
                "            if (token.equals(\"+\") || token.equals(\"-\") || token.equals(\"*\")) {\n"
                "                long b = stack.pop();\n"
                "                long a = stack.pop();\n"
                "                if (token.equals(\"+\")) stack.push(a + b);\n"
                "                else if (token.equals(\"-\")) stack.push(a - b);\n"
                "                else stack.push(a * b);\n"
                "            } else {\n"
                "                stack.push(Long.parseLong(token));\n"
                "            }\n"
                "        }\n"
                "        System.out.println(stack.pop());\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var expr = tokens.Skip(1).Take(n).ToArray();\n"
                "var stack = new Stack<long>();\n"
                "foreach (var token in expr)\n"
                "{\n"
                "    if (token is \"+\" or \"-\" or \"*\")\n"
                "    {\n"
                "        long b = stack.Pop();\n"
                "        long a = stack.Pop();\n"
                "        stack.Push(token == \"+\" ? a + b : token == \"-\" ? a - b : a * b);\n"
                "    }\n"
                "    else\n"
                "    {\n"
                "        stack.Push(long.Parse(token));\n"
                "    }\n"
                "}\n"
                "Console.WriteLine(stack.Pop());\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <string>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<long long> stack;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        std::string token;\n"
                "        std::cin >> token;\n"
                "        if (token == \"+\" || token == \"-\" || token == \"*\") {\n"
                "            long long b = stack.back(); stack.pop_back();\n"
                "            long long a = stack.back(); stack.pop_back();\n"
                "            if (token == \"+\") stack.push_back(a + b);\n"
                "            else if (token == \"-\") stack.push_back(a - b);\n"
                "            else stack.push_back(a * b);\n"
                "        } else {\n"
                "            stack.push_back(std::stoll(token));\n"
                "        }\n"
                "    }\n"
                "    std::cout << stack.back() << std::endl;\n"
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
                "    let mut stack: Vec<i64> = Vec::new();\n"
                "    for _ in 0..n {\n"
                "        let token = it.next().unwrap().to_string();\n"
                "        match token.as_str() {\n"
                "            \"+\" | \"-\" | \"*\" => {\n"
                "                let b = stack.pop().unwrap();\n"
                "                let a = stack.pop().unwrap();\n"
                "                let value = match token.as_str() {\n"
                "                    \"+\" => a + b,\n"
                "                    \"-\" => a - b,\n"
                "                    _ => a * b,\n"
                "                };\n"
                "                stack.push(value);\n"
                "            }\n"
                "            other => stack.push(other.parse().unwrap()),\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", stack.pop().unwrap());\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "stacks",
    "title": "Stacks",
    "description": (
        "A stack only ever touches its top, and that single rule solves bracket matching, "
        "postfix arithmetic and the next-greater problem in one pass."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}
