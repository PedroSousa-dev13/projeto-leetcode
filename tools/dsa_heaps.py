"""Modulo 5/7 — Heaps: 30 questoes de teoria e 3 problemas (5 linguagens)."""

THEORY = [
    ("What property must every node satisfy in a min-heap?",
     "It is smaller than or equal to both of its children",
     ["It is smaller than its parent only", "It is larger than both of its children", "It is equal to its sibling"],
     "The parent is never larger than a child, which puts the smallest value at the root."),

    ("Where does the smallest value live in a min-heap?",
     "At the root",
     ["In the last leaf", "In the leftmost leaf", "Anywhere on the last level"],
     "Every path from the root only grows, so the root holds the minimum."),

    ("What shape must a heap have?",
     "A complete binary tree",
     ["A full binary tree", "A balanced search tree", "Any binary tree"],
     "Completeness is what allows the heap to live in a plain array with no gaps."),

    ("How do you find the left child of index i in an array-backed heap?",
     "Index 2i+1",
     ["Index 2i", "Index i+1", "Index i/2"],
     "The array layout of a complete tree gives the children at 2i+1 and 2i+2."),

    ("How do you find the parent of index i in an array-backed heap?",
     "Index (i-1)/2",
     ["Index i-1", "Index i/2+1", "Index 2i"],
     "That is the inverse of the children formula, so it walks back towards the root."),

    ("What is the cost of inserting into a heap of n elements?",
     "O(log n)",
     ["O(1)", "O(n)", "O(n log n)"],
     "The new element bubbles up one level per step, and the height is logarithmic."),

    ("What is the cost of removing the root of a heap?",
     "O(log n)",
     ["O(1)", "O(n)", "O(n^2)"],
     "The last element moves to the root and sifts down, again one level per step."),

    ("What is the cost of building a heap from n unsorted values?",
     "O(n)",
     ["O(n log n)", "O(log n)", "O(n^2)"],
     "Sifting down from the middle towards the root does less work at the bottom, and the total is linear."),

    ("Which of these does a heap not guarantee?",
     "A fully sorted array",
     ["The minimum at the root", "A complete tree shape", "Logarithmic insertion"],
     "Only the parent-child relation holds; siblings and cousins may be in any order."),

    ("What is a heap used for in a priority queue?",
     "Returning the highest-priority element without scanning everything",
     ["Storing elements in sorted order", "Keeping insertion order", "Avoiding comparisons"],
     "The root always holds the best candidate, so each extraction is logarithmic instead of linear."),

    ("What is the difference between a min-heap and a max-heap?",
     "The comparison direction between parent and children",
     ["The tree shape", "The array layout", "The number of children"],
     "One keeps the smallest at the root, the other the largest; everything else is identical."),

    ("What is sift-up used for?",
     "Restoring the heap property after inserting at the end",
     ["Removing the root", "Sorting the whole array", "Searching for a value"],
     "The new element is at the bottom and climbs until its parent is no larger."),

    ("What is sift-down used for?",
     "Restoring the heap property after the root is replaced",
     ["Inserting a new element", "Building the array", "Counting the elements"],
     "The element at the root swaps with its smaller child until both children are larger."),

    ("What is the first step of heapsort?",
     "Rearranging the array into a heap",
     ["Sorting the array", "Reversing the array", "Splitting the array in half"],
     "Once the array is a heap, repeatedly moving the root to the end produces sorted output."),

    ("What is the cost of heapsort in the worst case?",
     "O(n log n)",
     ["O(n)", "O(n^2)", "O(log n)"],
     "Building is linear and each of the n removals costs a logarithmic sift-down."),

    ("Is heapsort stable?",
     "No, equal elements may change relative order",
     ["Yes, always", "Only for integers", "Only when the input is sorted"],
     "Long-distance swaps move equal elements past each other, which breaks stability."),

    ("Why is a heap a good structure for finding the k largest elements?",
     "A heap of size k keeps only the best candidates",
     ["It sorts the entire input first", "It stores every element twice", "It avoids comparisons"],
     "Each new value is compared with the smallest kept, so the memory stays at k."),

    ("What kind of heap finds the k largest elements in one pass?",
     "A min-heap of size k",
     ["A max-heap of size k", "A sorted array of size n", "A stack of size k"],
     "The root is the weakest of the current best k, which is exactly the one to replace."),

    ("What does the root of a min-heap of size k hold when scanning for the k largest?",
     "The smallest of the k best values seen so far",
     ["The largest of the k best values", "The most recent value", "The first value"],
     "That weakest value is the only one worth evicting when a larger value arrives."),

    ("In an array-backed heap, where are the leaves?",
     "In the second half of the array, from index n/2 onwards",
     ["In the first half of the array", "Only at index n-1", "Scattered across the array"],
     "Nodes past the midpoint have no children, which is why building starts there."),

    ("What happens if you remove an element from the middle of a heap?",
     "The structure has to be repaired from that position",
     ["Nothing, heaps allow it", "The heap becomes sorted", "The heap is destroyed permanently"],
     "Both the path up and the path down may need fixing, so it is rarely worth it."),

    ("What is the difference between a heap and a binary search tree?",
     "A heap orders parents against children, a search tree orders whole subtrees",
     ["A heap cannot store integers", "A search tree is always complete", "A heap has three children per node"],
     "The heap's weaker invariant is enough for a priority queue and cheaper to maintain."),

    ("Which real system relies on a heap?",
     "A task scheduler that always runs the highest-priority job",
     ["A first-in, first-out print queue", "A stack of browser history", "A hash table of users"],
     "Picking the best element repeatedly is exactly what a heap is built for."),

    ("What does the array representation of a heap avoid?",
     "Storing pointers between nodes",
     ["Storing the values", "Comparing values", "Any arithmetic on indices"],
     "The index arithmetic encodes the parent and child links, so no extra memory is needed."),

    ("What is the cost of peeking at the minimum of a min-heap?",
     "O(1)",
     ["O(log n)", "O(n)", "O(n log n)"],
     "The minimum sits at index zero, so reading it needs no work at all."),

    ("Why does building a heap start from the last parent rather than the root?",
     "Leaves are already valid heaps and the sift-downs at the bottom are cheap",
     ["The root is empty at that point", "It sorts the array on the way", "It avoids using recursion"],
     "Working backwards guarantees that both subtrees are already heaps when a node is fixed."),

    ("What happens when two values in a heap are equal?",
     "The heap property still holds, so no swap is required",
     ["The heap is invalid", "They must be swapped", "One of them is removed"],
     "The property uses less-than-or-equal, so equality never violates it."),

    ("What does a heap guarantee about the second smallest value in a min-heap?",
     "It is one of the root's children",
     ["It is at index two", "It is the last element", "It is the leftmost leaf"],
     "Only the two children are directly comparable to the root, so the runner-up must be one of them."),

    ("What is the space cost of a heap holding n elements?",
     "O(n)",
     ["O(1)", "O(log n)", "O(n log n)"],
     "One slot per element, with no pointers or auxiliary structures."),

    ("Why does heapsort use a max-heap to sort ascending?",
     "It moves the largest value to the end of the array each round",
     ["It keeps the array stable", "It avoids sift-down", "It needs a sorted input"],
     "Placing the maximum at the shrinking end builds the sorted array from the back."),
]

PROBLEMS = [
    {
        "title": "K-th Largest",
        "description": (
            "Read n and k, then n integers. Print the k-th largest value, counting duplicates as separate "
            "positions. A min-heap of size k does it in one pass: push each value, and whenever the heap "
            "grows past k, drop its smallest element."
        ),
        "hints": [
            "After the scan the heap holds the k largest values, and its root is the smallest of them.",
            "A min-heap is the right choice here even though the question asks for the largest.",
        ],
        "inputs": [
            "5 2\n3 1 4 1 5\n",
            "1 1\n7\n",
            "6 3\n10 20 30 40 50 60\n",
            "4 4\n4 3 2 1\n",
            "5 1\n1 2 3 4 5\n",
        ],
        "starter": {
            "python": "import sys\nimport heapq\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nk = int(data[1])\nvalues = [int(x) for x in data[2:2 + n]]\nheap = []\n# TODO: keep only the k largest values in a min-heap\nprint(0)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int k = sc.nextInt();\n        PriorityQueue<Integer> heap = new PriorityQueue<>();\n        // TODO: keep only the k largest values in a min-heap\n        System.out.println(0);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nint k = int.Parse(tokens[1]);\nvar heap = new PriorityQueue<int, int>();\n// TODO: keep only the k largest values in a min-heap\nConsole.WriteLine(0);\n",
            "cpp": "#include <iostream>\n#include <vector>\n#include <queue>\n#include <functional>\n\nint main() {\n    int n, k;\n    std::cin >> n >> k;\n    std::priority_queue<int, std::vector<int>, std::greater<int>> heap;\n    // TODO: keep only the k largest values in a min-heap\n    std::cout << 0 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::cmp::Reverse;\nuse std::collections::BinaryHeap;\nuse std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let k: usize = it.next().unwrap().parse().unwrap();\n    let mut heap: BinaryHeap<Reverse<i64>> = BinaryHeap::new();\n    // TODO: keep only the k largest values in a min-heap\n    println!(\"0\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n"
                "import heapq\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "k = int(data[1])\n"
                "values = [int(x) for x in data[2:2 + n]]\n"
                "heap = []\n"
                "for value in values:\n"
                "    heapq.heappush(heap, value)\n"
                "    if len(heap) > k:\n"
                "        heapq.heappop(heap)\n"
                "print(heap[0])\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int k = sc.nextInt();\n"
                "        PriorityQueue<Integer> heap = new PriorityQueue<>();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            heap.add(sc.nextInt());\n"
                "            if (heap.size() > k) heap.poll();\n"
                "        }\n"
                "        System.out.println(heap.peek());\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "int k = int.Parse(tokens[1]);\n"
                "var heap = new PriorityQueue<int, int>();\n"
                "for (int i = 0; i < n; i++)\n"
                "{\n"
                "    int value = int.Parse(tokens[2 + i]);\n"
                "    heap.Enqueue(value, value);\n"
                "    if (heap.Count > k) heap.Dequeue();\n"
                "}\n"
                "Console.WriteLine(heap.Peek());\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <queue>\n"
                "#include <functional>\n\n"
                "int main() {\n"
                "    int n, k;\n"
                "    std::cin >> n >> k;\n"
                "    std::priority_queue<int, std::vector<int>, std::greater<int>> heap;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        int value;\n"
                "        std::cin >> value;\n"
                "        heap.push(value);\n"
                "        if ((int)heap.size() > k) heap.pop();\n"
                "    }\n"
                "    std::cout << heap.top() << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::cmp::Reverse;\n"
                "use std::collections::BinaryHeap;\n"
                "use std::io::{self, Read};\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let n: usize = it.next().unwrap().parse().unwrap();\n"
                "    let k: usize = it.next().unwrap().parse().unwrap();\n"
                "    let mut heap: BinaryHeap<Reverse<i64>> = BinaryHeap::new();\n"
                "    for _ in 0..n {\n"
                "        let value: i64 = it.next().unwrap().parse().unwrap();\n"
                "        heap.push(Reverse(value));\n"
                "        if heap.len() > k {\n"
                "            heap.pop();\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", heap.peek().unwrap().0);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Is It a Min-Heap?",
        "description": (
            "Read n followed by n integers stored in array order. Print yes when the array satisfies the "
            "min-heap property, meaning every parent is smaller than or equal to both of its children, and "
            "no otherwise. Only indices with children need checking."
        ),
        "hints": [
            "For each index i, the children are 2i+1 and 2i+2, and they only exist while below n.",
            "One violation is enough to answer no.",
        ],
        "inputs": [
            "5\n3 1 4 1 5\n",
            "1\n7\n",
            "6\n10 20 30 40 50 60\n",
            "4\n4 3 2 1\n",
            "5\n1 2 3 4 5\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nvalues = [int(x) for x in data[1:1 + n]]\n# TODO: check every parent against its children\nprint(\"no\")\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int[] values = new int[n];\n        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n        // TODO: check every parent against its children\n        System.out.println(\"no\");\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nvar values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n// TODO: check every parent against its children\nConsole.WriteLine(\"no\");\n",
            "cpp": "#include <iostream>\n#include <vector>\n\nint main() {\n    int n;\n    std::cin >> n;\n    std::vector<int> values(n);\n    for (int i = 0; i < n; i++) std::cin >> values[i];\n    // TODO: check every parent against its children\n    std::cout << \"no\" << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n    // TODO: check every parent against its children\n    println!(\"no\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(x) for x in data[1:1 + n]]\n"
                "ok = True\n"
                "for i in range(n):\n"
                "    left = 2 * i + 1\n"
                "    right = 2 * i + 2\n"
                "    if left < n and values[left] < values[i]:\n"
                "        ok = False\n"
                "        break\n"
                "    if right < n and values[right] < values[i]:\n"
                "        ok = False\n"
                "        break\n"
                "print(\"yes\" if ok else \"no\")\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[] values = new int[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n"
                "        boolean ok = true;\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            int left = 2 * i + 1;\n"
                "            int right = 2 * i + 2;\n"
                "            if (left < n && values[left] < values[i]) { ok = false; break; }\n"
                "            if (right < n && values[right] < values[i]) { ok = false; break; }\n"
                "        }\n"
                "        System.out.println(ok ? \"yes\" : \"no\");\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n"
                "bool ok = true;\n"
                "for (int i = 0; i < n; i++)\n"
                "{\n"
                "    int left = 2 * i + 1;\n"
                "    int right = 2 * i + 2;\n"
                "    if (left < n && values[left] < values[i]) { ok = false; break; }\n"
                "    if (right < n && values[right] < values[i]) { ok = false; break; }\n"
                "}\n"
                "Console.WriteLine(ok ? \"yes\" : \"no\");\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<int> values(n);\n"
                "    for (int i = 0; i < n; i++) std::cin >> values[i];\n"
                "    bool ok = true;\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        int left = 2 * i + 1;\n"
                "        int right = 2 * i + 2;\n"
                "        if (left < n && values[left] < values[i]) { ok = false; break; }\n"
                "        if (right < n && values[right] < values[i]) { ok = false; break; }\n"
                "    }\n"
                "    std::cout << (ok ? \"yes\" : \"no\") << std::endl;\n"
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
                "    let mut ok = true;\n"
                "    for i in 0..n {\n"
                "        let left = 2 * i + 1;\n"
                "        let right = 2 * i + 2;\n"
                "        if left < n && values[left] < values[i] { ok = false; break; }\n"
                "        if right < n && values[right] < values[i] { ok = false; break; }\n"
                "    }\n"
                "    println!(\"{}\", if ok { \"yes\" } else { \"no\" });\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Heap Sort",
        "description": (
            "Read n followed by n integers and print them in ascending order separated by single spaces, "
            "using heapsort. First turn the array into a max-heap by sifting down from the last parent, "
            "then repeatedly swap the root to the end and shrink the heap by one."
        ),
        "hints": [
            "Sift down starting at index (n-2)/2 and walking back to zero.",
            "After each swap the sorted part grows at the end, and the heap part shrinks.",
        ],
        "inputs": [
            "5\n3 1 4 1 5\n",
            "1\n7\n",
            "6\n10 20 30 40 50 60\n",
            "4\n4 3 2 1\n",
            "5\n1 2 3 4 5\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nvalues = [int(x) for x in data[1:1 + n]]\n# TODO: heapsort the array, then print it\nprint(\" \".join(str(v) for v in values))\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int[] values = new int[n];\n        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n        // TODO: heapsort the array, then print it\n        StringBuilder sb = new StringBuilder();\n        for (int i = 0; i < n; i++) { if (i > 0) sb.append(' '); sb.append(values[i]); }\n        System.out.println(sb);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nvar values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n// TODO: heapsort the array, then print it\nConsole.WriteLine(string.Join(\" \", values));\n",
            "cpp": "#include <iostream>\n#include <vector>\n\nint main() {\n    int n;\n    std::cin >> n;\n    std::vector<int> values(n);\n    for (int i = 0; i < n; i++) std::cin >> values[i];\n    // TODO: heapsort the array, then print it\n    for (int i = 0; i < n; i++) {\n        if (i) std::cout << ' ';\n        std::cout << values[i];\n    }\n    std::cout << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n    // TODO: heapsort the array, then print it\n    let parts: Vec<String> = values.iter().map(|v| v.to_string()).collect();\n    println!(\"{}\", parts.join(\" \"));\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(x) for x in data[1:1 + n]]\n\n"
                "def sift(start, end):\n"
                "    root = start\n"
                "    while 2 * root + 1 <= end:\n"
                "        child = 2 * root + 1\n"
                "        if child + 1 <= end and values[child] < values[child + 1]:\n"
                "            child += 1\n"
                "        if values[root] < values[child]:\n"
                "            values[root], values[child] = values[child], values[root]\n"
                "            root = child\n"
                "        else:\n"
                "            return\n\n"
                "for start in range((n - 2) // 2, -1, -1):\n"
                "    sift(start, n - 1)\n"
                "for end in range(n - 1, 0, -1):\n"
                "    values[0], values[end] = values[end], values[0]\n"
                "    sift(0, end - 1)\n"
                "print(\" \".join(str(v) for v in values))\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    static int[] values;\n\n"
                "    static void sift(int start, int end) {\n"
                "        int root = start;\n"
                "        while (2 * root + 1 <= end) {\n"
                "            int child = 2 * root + 1;\n"
                "            if (child + 1 <= end && values[child] < values[child + 1]) child++;\n"
                "            if (values[root] < values[child]) {\n"
                "                int temp = values[root];\n"
                "                values[root] = values[child];\n"
                "                values[child] = temp;\n"
                "                root = child;\n"
                "            } else {\n"
                "                return;\n"
                "            }\n"
                "        }\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        values = new int[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n"
                "        for (int start = (n - 2) / 2; start >= 0; start--) sift(start, n - 1);\n"
                "        for (int end = n - 1; end > 0; end--) {\n"
                "            int temp = values[0];\n"
                "            values[0] = values[end];\n"
                "            values[end] = temp;\n"
                "            sift(0, end - 1);\n"
                "        }\n"
                "        StringBuilder sb = new StringBuilder();\n"
                "        for (int i = 0; i < n; i++) {\n"
                "            if (i > 0) sb.append(' ');\n"
                "            sb.append(values[i]);\n"
                "        }\n"
                "        System.out.println(sb);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n\n"
                "void Sift(int start, int end)\n"
                "{\n"
                "    int root = start;\n"
                "    while (2 * root + 1 <= end)\n"
                "    {\n"
                "        int child = 2 * root + 1;\n"
                "        if (child + 1 <= end && values[child] < values[child + 1]) child++;\n"
                "        if (values[root] < values[child])\n"
                "        {\n"
                "            (values[root], values[child]) = (values[child], values[root]);\n"
                "            root = child;\n"
                "        }\n"
                "        else\n"
                "        {\n"
                "            return;\n"
                "        }\n"
                "    }\n"
                "}\n\n"
                "for (int start = (n - 2) / 2; start >= 0; start--) Sift(start, n - 1);\n"
                "for (int end = n - 1; end > 0; end--)\n"
                "{\n"
                "    (values[0], values[end]) = (values[end], values[0]);\n"
                "    Sift(0, end - 1);\n"
                "}\n"
                "Console.WriteLine(string.Join(\" \", values));\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "std::vector<int> values;\n\n"
                "void sift(int start, int end) {\n"
                "    int root = start;\n"
                "    while (2 * root + 1 <= end) {\n"
                "        int child = 2 * root + 1;\n"
                "        if (child + 1 <= end && values[child] < values[child + 1]) child++;\n"
                "        if (values[root] < values[child]) {\n"
                "            std::swap(values[root], values[child]);\n"
                "            root = child;\n"
                "        } else {\n"
                "            return;\n"
                "        }\n"
                "    }\n"
                "}\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    values.resize(n);\n"
                "    for (int i = 0; i < n; i++) std::cin >> values[i];\n"
                "    for (int start = (n - 2) / 2; start >= 0; start--) sift(start, n - 1);\n"
                "    for (int end = n - 1; end > 0; end--) {\n"
                "        std::swap(values[0], values[end]);\n"
                "        sift(0, end - 1);\n"
                "    }\n"
                "    for (int i = 0; i < n; i++) {\n"
                "        if (i) std::cout << ' ';\n"
                "        std::cout << values[i];\n"
                "    }\n"
                "    std::cout << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn sift(values: &mut Vec<i64>, start: usize, end: usize) {\n"
                "    let mut root = start;\n"
                "    while 2 * root + 1 <= end {\n"
                "        let mut child = 2 * root + 1;\n"
                "        if child + 1 <= end && values[child] < values[child + 1] {\n"
                "            child += 1;\n"
                "        }\n"
                "        if values[root] < values[child] {\n"
                "            values.swap(root, child);\n"
                "            root = child;\n"
                "        } else {\n"
                "            return;\n"
                "        }\n"
                "    }\n"
                "}\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let n: usize = it.next().unwrap().parse().unwrap();\n"
                "    let mut values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n"
                "    if n > 1 {\n"
                "        let mut start = (n - 2) / 2;\n"
                "        loop {\n"
                "            sift(&mut values, start, n - 1);\n"
                "            if start == 0 { break; }\n"
                "            start -= 1;\n"
                "        }\n"
                "    }\n"
                "    let mut end = n;\n"
                "    while end > 1 {\n"
                "        end -= 1;\n"
                "        values.swap(0, end);\n"
                "        if end > 0 {\n"
                "            sift(&mut values, 0, end - 1);\n"
                "        }\n"
                "    }\n"
                "    let parts: Vec<String> = values.iter().map(|v| v.to_string()).collect();\n"
                "    println!(\"{}\", parts.join(\" \"));\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "heaps",
    "title": "Heaps",
    "description": (
        "A complete tree with one rule: no parent is larger than its children. That is enough "
        "for priority queues, the k largest values and an in-place sort."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}
