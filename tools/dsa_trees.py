"""Modulo 3/7 — Trees: 30 questoes de teoria e 3 problemas (5 linguagens).

Os tres problemas partilham o mesmo formato de entrada: n seguido de n valores em
nivel (ordem por niveis), com -1 a marcar um filho ausente. Assim o trabalho de
construir a arvore aparece uma vez e a pergunta muda.
"""

THEORY = [
    ("What is the root of a tree?",
     "The single node that has no parent",
     ["The node with the largest value", "Any node with two children", "The leftmost leaf"],
     "Every other node descends from the root, which is why it is the entry point of the structure."),

    ("What is a leaf?",
     "A node with no children",
     ["A node with one child", "The root of the tree", "Any node at the last level"],
     "Leaves terminate the branches: nothing hangs below them."),

    ("What does the height of a tree measure?",
     "The number of nodes on the longest path from root to leaf",
     ["How many nodes the tree has", "How many leaves it has", "The widest level"],
     "Height follows one path down, so it counts levels rather than the whole population."),

    ("What does the depth of a node measure?",
     "The number of edges from the root to that node",
     ["The number of children it has", "The number of nodes below it", "Its value"],
     "Depth is measured upwards towards the root, and the root itself has depth zero."),

    ("In a binary tree, how many children can a node have?",
     "At most two",
     ["Exactly two", "At most three", "Any number"],
     "Binary only limits the children to a left and a right slot; fewer is allowed."),

    ("Which traversal visits left subtree, then node, then right subtree?",
     "In-order",
     ["Pre-order", "Post-order", "Level-order"],
     "In-order puts the node between its subtrees, which is what makes it useful on search trees."),

    ("What does an in-order traversal of a binary search tree produce?",
     "The values in ascending order",
     ["The values in insertion order", "The values by level", "The values in descending order"],
     "The search-tree property puts smaller values left and larger right, so in-order reads them sorted."),

    ("Which traversal visits a node before its children?",
     "Pre-order",
     ["In-order", "Post-order", "Level-order"],
     "Pre-order is the natural order for copying a tree, because a parent is created before its children."),

    ("Which traversal visits both subtrees before the node?",
     "Post-order",
     ["Pre-order", "In-order", "Level-order"],
     "Post-order is used to free or evaluate children before touching the parent."),

    ("How is a level-order traversal implemented?",
     "With a queue",
     ["With a stack", "With a hash set", "With recursion only"],
     "A queue releases nodes in the order they were discovered, which is exactly level by level."),

    ("What is the cost of visiting every node of a tree with n nodes?",
     "O(n)",
     ["O(1)", "O(log n)", "O(n^2)"],
     "Each node is entered once, so the work is proportional to the number of nodes."),

    ("What is the cost of a lookup in a balanced binary search tree?",
     "O(log n)",
     ["O(1)", "O(n)", "O(n log n)"],
     "Each comparison discards roughly half of the remaining nodes, so the depth is logarithmic."),

    ("What is the worst case for a lookup in an unbalanced binary search tree?",
     "O(n), when the tree degenerates into a chain",
     ["O(1), because it is a tree", "O(log n), always", "O(n^2)"],
     "If every node has a single child, the structure behaves like a linked list."),

    ("What property defines a binary search tree?",
     "Left descendants are smaller and right descendants are larger than the node",
     ["Every node has two children", "All leaves are at the same level", "The root holds the smallest value"],
     "That ordering is the invariant every search, insert and delete relies on."),

    ("What is a complete binary tree?",
     "Every level is full except possibly the last, which fills from the left",
     ["Every node has two children", "All leaves have the same depth", "Every level is full"],
     "Completeness is what allows an array to store the tree without gaps."),

    ("How is a complete binary tree stored in an array?",
     "Children of index i sit at 2i+1 and 2i+2",
     ["Children of index i sit at i+1 and i+2", "Nodes are stored in sorted order", "It cannot be stored in an array"],
     "That arithmetic is why heaps can live in a plain array with no pointers."),

    ("What is a balanced tree?",
     "One whose left and right subtrees stay within a bounded height difference",
     ["One with an equal number of nodes on each side", "One where every node has two children", "One with an even number of nodes"],
     "Balance keeps the height logarithmic, which is what preserves fast lookups."),

    ("What is the parent of the node at index i in an array-backed heap?",
     "Index (i-1)/2",
     ["Index i-1", "Index 2i", "Index i/2+1"],
     "The inverse of the children formula walks back up the tree."),

    ("What does a tree have that a graph may not?",
     "A single root and no cycles",
     ["More than one edge", "Any number of nodes", "Weighted edges"],
     "A tree is a connected acyclic graph with one distinguished entry point."),

    ("How many edges does a tree with n nodes have?",
     "n-1",
     ["n", "n+1", "2n"],
     "Every node except the root is attached by exactly one edge."),

    ("Why does a recursive traversal use stack space?",
     "Each pending subtree keeps a frame until it is finished",
     ["It copies the tree first", "Recursion always uses a queue", "The compiler stores it on disk"],
     "The call stack holds the way back, so its depth follows the height of the tree."),

    ("What happens when you insert into a binary search tree?",
     "The new value descends left or right until an empty slot is found",
     ["It always becomes the new root", "It is appended to the last level", "The tree is rebuilt"],
     "Insertion follows the same comparisons as search and stops at the first empty child."),

    ("What are the three cases when deleting a node with two children?",
     "Replace its value with the successor or predecessor, then delete that node",
     ["Delete both children as well", "Move the whole subtree up one level", "Deleting is impossible"],
     "Copying the in-order successor keeps the ordering intact and reduces the problem to an easier case."),

    ("Which node comes next in-order after a node with a right subtree?",
     "The leftmost node of that right subtree",
     ["Its parent", "Its left child", "The root"],
     "In-order visits the right subtree before returning upwards, and the leftmost node there is the smallest larger value."),

    ("What is a full binary tree?",
     "Every node has either zero or two children",
     ["Every level is full", "Every node has two children", "All leaves are at the same depth"],
     "Full describes the children count, not the shape of the levels."),

    ("Why is a tree a good structure for a file system?",
     "Directories nest, and each item has exactly one parent",
     ["Files are always sorted", "It avoids all recursion", "It stores files in memory"],
     "Nesting with a single parent is precisely the tree shape."),

    ("What does the lowest common ancestor of two nodes mean?",
     "The deepest node that has both as descendants",
     ["The root of the tree", "The node with the smallest value", "The first node found by level order"],
     "It is the meeting point of the two paths back to the root."),

    ("Which traversal would you use to serialise a tree so it can be rebuilt?",
     "Pre-order with explicit markers for missing children",
     ["In-order alone", "Level-order without markers", "Any traversal without markers"],
     "Recording the parent before its children, plus the gaps, is enough to reconstruct the exact shape."),

    ("What is the difference between a tree and a linked list?",
     "A tree node may have several children, a list node has one successor",
     ["A tree stores more data", "A list cannot be recursive", "A tree has no root"],
     "A list is the degenerate case of a tree where every node has a single child."),

    ("Why does an in-order traversal of a tree with duplicate keys need a tie rule?",
     "Without a rule, equal keys may sit on either side and order is no longer guaranteed",
     ["Duplicates are forbidden in trees", "It changes the height", "It removes the duplicates"],
     "The search-tree property needs a consistent decision for equal values, usually left or right only."),
]

PROBLEMS = [
    {
        "title": "Tree Height",
        "description": (
            "Read n followed by n values describing a binary tree in level order, where -1 marks a "
            "missing child. Print the height: the number of nodes on the longest path from the root down "
            "to a leaf. A single node has height 1. Build the tree once, then recurse into both children."
        ),
        "hints": [
            "Attach children in pairs as you walk the level-order values with a queue.",
            "The height of a missing child is 0, so a leaf is 1 plus two zeros.",
        ],
        "inputs": [
            "7\n1 2 3 4 5 -1 6\n",
            "1\n5\n",
            "3\n1 2 -1\n",
            "5\n10 5 15 3 7\n",
            "7\n4 2 6 1 3 5 7\n",
        ],
        "starter": {
            "python": "import sys\nfrom collections import deque\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nvalues = [int(x) for x in data[1:1 + n]]\n# TODO: build the tree, then compute its height\nprint(0)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int[] values = new int[n];\n        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n        // TODO: build the tree, then compute its height\n        System.out.println(0);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nvar values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n// TODO: build the tree, then compute its height\nConsole.WriteLine(0);\n",
            "cpp": "#include <iostream>\n#include <vector>\n\nint main() {\n    int n;\n    std::cin >> n;\n    std::vector<int> values(n);\n    for (int i = 0; i < n; i++) std::cin >> values[i];\n    // TODO: build the tree, then compute its height\n    std::cout << 0 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n    // TODO: build the tree, then compute its height\n    println!(\"0\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n"
                "from collections import deque\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(x) for x in data[1:1 + n]]\n"
                "left = [-1] * n\n"
                "right = [-1] * n\n"
                "count = 1\n"
                "queue = deque([0])\n"
                "i = 1\n"
                "while queue and i < n:\n"
                "    node = queue.popleft()\n"
                "    if i < n:\n"
                "        if values[i] != -1:\n"
                "            left[node] = count\n"
                "            queue.append(count)\n"
                "            count += 1\n"
                "        i += 1\n"
                "    if i < n:\n"
                "        if values[i] != -1:\n"
                "            right[node] = count\n"
                "            queue.append(count)\n"
                "            count += 1\n"
                "        i += 1\n\n"
                "def height(node):\n"
                "    if node == -1:\n"
                "        return 0\n"
                "    return 1 + max(height(left[node]), height(right[node]))\n\n"
                "print(height(0))\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    static int[] left, right;\n\n"
                "    static int height(int node) {\n"
                "        if (node == -1) return 0;\n"
                "        return 1 + Math.max(height(left[node]), height(right[node]));\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[] values = new int[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n"
                "        left = new int[n];\n"
                "        right = new int[n];\n"
                "        Arrays.fill(left, -1);\n"
                "        Arrays.fill(right, -1);\n"
                "        Deque<Integer> queue = new ArrayDeque<>();\n"
                "        queue.addLast(0);\n"
                "        int count = 1;\n"
                "        int i = 1;\n"
                "        while (!queue.isEmpty() && i < n) {\n"
                "            int node = queue.pollFirst();\n"
                "            if (i < n) {\n"
                "                if (values[i] != -1) { left[node] = count; queue.addLast(count); count++; }\n"
                "                i++;\n"
                "            }\n"
                "            if (i < n) {\n"
                "                if (values[i] != -1) { right[node] = count; queue.addLast(count); count++; }\n"
                "                i++;\n"
                "            }\n"
                "        }\n"
                "        System.out.println(height(0));\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n"
                "var left = Enumerable.Repeat(-1, n).ToArray();\n"
                "var right = Enumerable.Repeat(-1, n).ToArray();\n"
                "var queue = new Queue<int>();\n"
                "queue.Enqueue(0);\n"
                "int count = 1;\n"
                "int i = 1;\n"
                "while (queue.Count > 0 && i < n)\n"
                "{\n"
                "    int node = queue.Dequeue();\n"
                "    if (i < n)\n"
                "    {\n"
                "        if (values[i] != -1) { left[node] = count; queue.Enqueue(count); count++; }\n"
                "        i++;\n"
                "    }\n"
                "    if (i < n)\n"
                "    {\n"
                "        if (values[i] != -1) { right[node] = count; queue.Enqueue(count); count++; }\n"
                "        i++;\n"
                "    }\n"
                "}\n\n"
                "int Height(int node)\n"
                "{\n"
                "    if (node == -1) return 0;\n"
                "    return 1 + Math.Max(Height(left[node]), Height(right[node]));\n"
                "}\n\n"
                "Console.WriteLine(Height(0));\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <queue>\n"
                "#include <algorithm>\n\n"
                "std::vector<int> leftChild, rightChild;\n\n"
                "int height(int node) {\n"
                "    if (node == -1) return 0;\n"
                "    return 1 + std::max(height(leftChild[node]), height(rightChild[node]));\n"
                "}\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<int> values(n);\n"
                "    for (int i = 0; i < n; i++) std::cin >> values[i];\n"
                "    leftChild.assign(n, -1);\n"
                "    rightChild.assign(n, -1);\n"
                "    std::queue<int> q;\n"
                "    q.push(0);\n"
                "    int count = 1;\n"
                "    int i = 1;\n"
                "    while (!q.empty() && i < n) {\n"
                "        int node = q.front(); q.pop();\n"
                "        if (i < n) {\n"
                "            if (values[i] != -1) { leftChild[node] = count; q.push(count); count++; }\n"
                "            i++;\n"
                "        }\n"
                "        if (i < n) {\n"
                "            if (values[i] != -1) { rightChild[node] = count; q.push(count); count++; }\n"
                "            i++;\n"
                "        }\n"
                "    }\n"
                "    std::cout << height(0) << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::collections::VecDeque;\n"
                "use std::io::{self, Read};\n\n"
                "fn height(node: i64, left: &Vec<i64>, right: &Vec<i64>) -> i64 {\n"
                "    if node == -1 {\n"
                "        return 0;\n"
                "    }\n"
                "    let index = node as usize;\n"
                "    let l = height(left[index], left, right);\n"
                "    let r = height(right[index], left, right);\n"
                "    1 + l.max(r)\n"
                "}\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let n: usize = it.next().unwrap().parse().unwrap();\n"
                "    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n"
                "    let mut left = vec![-1i64; n];\n"
                "    let mut right = vec![-1i64; n];\n"
                "    let mut queue: VecDeque<i64> = VecDeque::new();\n"
                "    queue.push_back(0);\n"
                "    let mut count: i64 = 1;\n"
                "    let mut i = 1usize;\n"
                "    while let Some(node) = queue.pop_front() {\n"
                "        if i >= n { break; }\n"
                "        if values[i] != -1 {\n"
                "            left[node as usize] = count;\n"
                "            queue.push_back(count);\n"
                "            count += 1;\n"
                "        }\n"
                "        i += 1;\n"
                "        if i >= n { break; }\n"
                "        if values[i] != -1 {\n"
                "            right[node as usize] = count;\n"
                "            queue.push_back(count);\n"
                "            count += 1;\n"
                "        }\n"
                "        i += 1;\n"
                "    }\n"
                "    println!(\"{}\", height(0, &left, &right));\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Count Leaves",
        "description": (
            "Read the same level-order description of a binary tree, with -1 marking a missing child, "
            "and print how many leaves it has. A leaf is a node with no children at all, so both of its "
            "slots are missing."
        ),
        "hints": [
            "Build the tree exactly as in Tree Height: a queue hands out the next free child slot.",
            "A node counts as a leaf only when both child slots are empty.",
        ],
        "inputs": [
            "7\n1 2 3 4 5 -1 6\n",
            "1\n5\n",
            "3\n1 2 -1\n",
            "5\n10 5 15 3 7\n",
            "7\n4 2 6 1 3 5 7\n",
        ],
        "starter": {
            "python": "import sys\nfrom collections import deque\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nvalues = [int(x) for x in data[1:1 + n]]\n# TODO: build the tree, then count the leaves\nprint(0)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int[] values = new int[n];\n        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n        // TODO: build the tree, then count the leaves\n        System.out.println(0);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nvar values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n// TODO: build the tree, then count the leaves\nConsole.WriteLine(0);\n",
            "cpp": "#include <iostream>\n#include <vector>\n\nint main() {\n    int n;\n    std::cin >> n;\n    std::vector<int> values(n);\n    for (int i = 0; i < n; i++) std::cin >> values[i];\n    // TODO: build the tree, then count the leaves\n    std::cout << 0 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n    // TODO: build the tree, then count the leaves\n    println!(\"0\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n"
                "from collections import deque\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(x) for x in data[1:1 + n]]\n"
                "left = [-1] * n\n"
                "right = [-1] * n\n"
                "count = 1\n"
                "queue = deque([0])\n"
                "i = 1\n"
                "while queue and i < n:\n"
                "    node = queue.popleft()\n"
                "    if i < n:\n"
                "        if values[i] != -1:\n"
                "            left[node] = count\n"
                "            queue.append(count)\n"
                "            count += 1\n"
                "        i += 1\n"
                "    if i < n:\n"
                "        if values[i] != -1:\n"
                "            right[node] = count\n"
                "            queue.append(count)\n"
                "            count += 1\n"
                "        i += 1\n\n"
                "leaves = 0\n"
                "for node in range(count):\n"
                "    if left[node] == -1 and right[node] == -1:\n"
                "        leaves += 1\n"
                "print(leaves)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[] values = new int[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n"
                "        int[] left = new int[n];\n"
                "        int[] right = new int[n];\n"
                "        Arrays.fill(left, -1);\n"
                "        Arrays.fill(right, -1);\n"
                "        Deque<Integer> queue = new ArrayDeque<>();\n"
                "        queue.addLast(0);\n"
                "        int count = 1;\n"
                "        int i = 1;\n"
                "        while (!queue.isEmpty() && i < n) {\n"
                "            int node = queue.pollFirst();\n"
                "            if (i < n) {\n"
                "                if (values[i] != -1) { left[node] = count; queue.addLast(count); count++; }\n"
                "                i++;\n"
                "            }\n"
                "            if (i < n) {\n"
                "                if (values[i] != -1) { right[node] = count; queue.addLast(count); count++; }\n"
                "                i++;\n"
                "            }\n"
                "        }\n"
                "        int leaves = 0;\n"
                "        for (int node = 0; node < count; node++) {\n"
                "            if (left[node] == -1 && right[node] == -1) leaves++;\n"
                "        }\n"
                "        System.out.println(leaves);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n"
                "var left = Enumerable.Repeat(-1, n).ToArray();\n"
                "var right = Enumerable.Repeat(-1, n).ToArray();\n"
                "var queue = new Queue<int>();\n"
                "queue.Enqueue(0);\n"
                "int count = 1;\n"
                "int i = 1;\n"
                "while (queue.Count > 0 && i < n)\n"
                "{\n"
                "    int node = queue.Dequeue();\n"
                "    if (i < n)\n"
                "    {\n"
                "        if (values[i] != -1) { left[node] = count; queue.Enqueue(count); count++; }\n"
                "        i++;\n"
                "    }\n"
                "    if (i < n)\n"
                "    {\n"
                "        if (values[i] != -1) { right[node] = count; queue.Enqueue(count); count++; }\n"
                "        i++;\n"
                "    }\n"
                "}\n"
                "int leaves = 0;\n"
                "for (int node = 0; node < count; node++)\n"
                "{\n"
                "    if (left[node] == -1 && right[node] == -1) leaves++;\n"
                "}\n"
                "Console.WriteLine(leaves);\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <queue>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<int> values(n);\n"
                "    for (int i = 0; i < n; i++) std::cin >> values[i];\n"
                "    std::vector<int> leftChild(n, -1);\n"
                "    std::vector<int> rightChild(n, -1);\n"
                "    std::queue<int> q;\n"
                "    q.push(0);\n"
                "    int count = 1;\n"
                "    int i = 1;\n"
                "    while (!q.empty() && i < n) {\n"
                "        int node = q.front(); q.pop();\n"
                "        if (i < n) {\n"
                "            if (values[i] != -1) { leftChild[node] = count; q.push(count); count++; }\n"
                "            i++;\n"
                "        }\n"
                "        if (i < n) {\n"
                "            if (values[i] != -1) { rightChild[node] = count; q.push(count); count++; }\n"
                "            i++;\n"
                "        }\n"
                "    }\n"
                "    int leaves = 0;\n"
                "    for (int node = 0; node < count; node++) {\n"
                "        if (leftChild[node] == -1 && rightChild[node] == -1) leaves++;\n"
                "    }\n"
                "    std::cout << leaves << std::endl;\n"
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
                "    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n"
                "    let mut left = vec![-1i64; n];\n"
                "    let mut right = vec![-1i64; n];\n"
                "    let mut queue: VecDeque<i64> = VecDeque::new();\n"
                "    queue.push_back(0);\n"
                "    let mut count: i64 = 1;\n"
                "    let mut i = 1usize;\n"
                "    while let Some(node) = queue.pop_front() {\n"
                "        if i >= n { break; }\n"
                "        if values[i] != -1 {\n"
                "            left[node as usize] = count;\n"
                "            queue.push_back(count);\n"
                "            count += 1;\n"
                "        }\n"
                "        i += 1;\n"
                "        if i >= n { break; }\n"
                "        if values[i] != -1 {\n"
                "            right[node as usize] = count;\n"
                "            queue.push_back(count);\n"
                "            count += 1;\n"
                "        }\n"
                "        i += 1;\n"
                "    }\n"
                "    let mut leaves = 0;\n"
                "    for node in 0..count as usize {\n"
                "        if left[node] == -1 && right[node] == -1 {\n"
                "            leaves += 1;\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", leaves);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "In-order Traversal",
        "description": (
            "Read the level-order description of a binary tree and print its in-order traversal: left "
            "subtree, then the node, then the right subtree, separated by single spaces. An explicit "
            "stack walks the tree without recursion: go left as far as possible, visit, then turn right."
        ),
        "hints": [
            "Push every node while descending left; when there is nothing left, pop and print.",
            "After printing a node, continue from its right child.",
        ],
        "inputs": [
            "7\n1 2 3 4 5 -1 6\n",
            "1\n5\n",
            "3\n1 2 -1\n",
            "5\n10 5 15 3 7\n",
            "7\n4 2 6 1 3 5 7\n",
        ],
        "starter": {
            "python": "import sys\nfrom collections import deque\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nvalues = [int(x) for x in data[1:1 + n]]\n# TODO: build the tree, then print the in-order traversal\nprint(\"\")\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int[] values = new int[n];\n        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n        // TODO: build the tree, then print the in-order traversal\n        System.out.println();\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nvar values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n// TODO: build the tree, then print the in-order traversal\nConsole.WriteLine();\n",
            "cpp": "#include <iostream>\n#include <vector>\n\nint main() {\n    int n;\n    std::cin >> n;\n    std::vector<int> values(n);\n    for (int i = 0; i < n; i++) std::cin >> values[i];\n    // TODO: build the tree, then print the in-order traversal\n    std::cout << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n    // TODO: build the tree, then print the in-order traversal\n    println!();\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n"
                "from collections import deque\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "values = [int(x) for x in data[1:1 + n]]\n"
                "left = [-1] * n\n"
                "right = [-1] * n\n"
                "count = 1\n"
                "queue = deque([0])\n"
                "i = 1\n"
                "while queue and i < n:\n"
                "    node = queue.popleft()\n"
                "    if i < n:\n"
                "        if values[i] != -1:\n"
                "            left[node] = count\n"
                "            queue.append(count)\n"
                "            count += 1\n"
                "        i += 1\n"
                "    if i < n:\n"
                "        if values[i] != -1:\n"
                "            right[node] = count\n"
                "            queue.append(count)\n"
                "            count += 1\n"
                "        i += 1\n\n"
                "out = []\n"
                "stack = []\n"
                "current = 0\n"
                "while stack or current != -1:\n"
                "    while current != -1:\n"
                "        stack.append(current)\n"
                "        current = left[current]\n"
                "    current = stack.pop()\n"
                "    out.append(str(values[current]))\n"
                "    current = right[current]\n"
                "print(\" \".join(out))\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int[] values = new int[n];\n"
                "        for (int i = 0; i < n; i++) values[i] = sc.nextInt();\n"
                "        int[] left = new int[n];\n"
                "        int[] right = new int[n];\n"
                "        Arrays.fill(left, -1);\n"
                "        Arrays.fill(right, -1);\n"
                "        Deque<Integer> queue = new ArrayDeque<>();\n"
                "        queue.addLast(0);\n"
                "        int count = 1;\n"
                "        int i = 1;\n"
                "        while (!queue.isEmpty() && i < n) {\n"
                "            int node = queue.pollFirst();\n"
                "            if (i < n) {\n"
                "                if (values[i] != -1) { left[node] = count; queue.addLast(count); count++; }\n"
                "                i++;\n"
                "            }\n"
                "            if (i < n) {\n"
                "                if (values[i] != -1) { right[node] = count; queue.addLast(count); count++; }\n"
                "                i++;\n"
                "            }\n"
                "        }\n"
                "        StringBuilder out = new StringBuilder();\n"
                "        Deque<Integer> stack = new ArrayDeque<>();\n"
                "        int current = 0;\n"
                "        while (!stack.isEmpty() || current != -1) {\n"
                "            while (current != -1) {\n"
                "                stack.push(current);\n"
                "                current = left[current];\n"
                "            }\n"
                "            current = stack.pop();\n"
                "            if (out.length() > 0) out.append(' ');\n"
                "            out.append(values[current]);\n"
                "            current = right[current];\n"
                "        }\n"
                "        System.out.println(out);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "var values = tokens.Skip(1).Take(n).Select(int.Parse).ToArray();\n"
                "var left = Enumerable.Repeat(-1, n).ToArray();\n"
                "var right = Enumerable.Repeat(-1, n).ToArray();\n"
                "var queue = new Queue<int>();\n"
                "queue.Enqueue(0);\n"
                "int count = 1;\n"
                "int i = 1;\n"
                "while (queue.Count > 0 && i < n)\n"
                "{\n"
                "    int node = queue.Dequeue();\n"
                "    if (i < n)\n"
                "    {\n"
                "        if (values[i] != -1) { left[node] = count; queue.Enqueue(count); count++; }\n"
                "        i++;\n"
                "    }\n"
                "    if (i < n)\n"
                "    {\n"
                "        if (values[i] != -1) { right[node] = count; queue.Enqueue(count); count++; }\n"
                "        i++;\n"
                "    }\n"
                "}\n"
                "var output = new List<string>();\n"
                "var stack = new Stack<int>();\n"
                "int current = 0;\n"
                "while (stack.Count > 0 || current != -1)\n"
                "{\n"
                "    while (current != -1)\n"
                "    {\n"
                "        stack.Push(current);\n"
                "        current = left[current];\n"
                "    }\n"
                "    current = stack.Pop();\n"
                "    output.Add(values[current].ToString());\n"
                "    current = right[current];\n"
                "}\n"
                "Console.WriteLine(string.Join(\" \", output));\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <queue>\n"
                "#include <string>\n\n"
                "int main() {\n"
                "    int n;\n"
                "    std::cin >> n;\n"
                "    std::vector<int> values(n);\n"
                "    for (int i = 0; i < n; i++) std::cin >> values[i];\n"
                "    std::vector<int> leftChild(n, -1);\n"
                "    std::vector<int> rightChild(n, -1);\n"
                "    std::queue<int> q;\n"
                "    q.push(0);\n"
                "    int count = 1;\n"
                "    int i = 1;\n"
                "    while (!q.empty() && i < n) {\n"
                "        int node = q.front(); q.pop();\n"
                "        if (i < n) {\n"
                "            if (values[i] != -1) { leftChild[node] = count; q.push(count); count++; }\n"
                "            i++;\n"
                "        }\n"
                "        if (i < n) {\n"
                "            if (values[i] != -1) { rightChild[node] = count; q.push(count); count++; }\n"
                "            i++;\n"
                "        }\n"
                "    }\n"
                "    std::vector<int> stack;\n"
                "    std::vector<std::string> out;\n"
                "    int current = 0;\n"
                "    while (!stack.empty() || current != -1) {\n"
                "        while (current != -1) {\n"
                "            stack.push_back(current);\n"
                "            current = leftChild[current];\n"
                "        }\n"
                "        current = stack.back(); stack.pop_back();\n"
                "        out.push_back(std::to_string(values[current]));\n"
                "        current = rightChild[current];\n"
                "    }\n"
                "    for (size_t k = 0; k < out.size(); k++) {\n"
                "        if (k) std::cout << ' ';\n"
                "        std::cout << out[k];\n"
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
                "    let values: Vec<i64> = it.take(n).map(|v| v.parse().unwrap()).collect();\n"
                "    let mut left = vec![-1i64; n];\n"
                "    let mut right = vec![-1i64; n];\n"
                "    let mut queue: VecDeque<i64> = VecDeque::new();\n"
                "    queue.push_back(0);\n"
                "    let mut count: i64 = 1;\n"
                "    let mut i = 1usize;\n"
                "    while let Some(node) = queue.pop_front() {\n"
                "        if i >= n { break; }\n"
                "        if values[i] != -1 {\n"
                "            left[node as usize] = count;\n"
                "            queue.push_back(count);\n"
                "            count += 1;\n"
                "        }\n"
                "        i += 1;\n"
                "        if i >= n { break; }\n"
                "        if values[i] != -1 {\n"
                "            right[node as usize] = count;\n"
                "            queue.push_back(count);\n"
                "            count += 1;\n"
                "        }\n"
                "        i += 1;\n"
                "    }\n"
                "    let mut stack: Vec<i64> = Vec::new();\n"
                "    let mut out: Vec<String> = Vec::new();\n"
                "    let mut current: i64 = 0;\n"
                "    while !stack.is_empty() || current != -1 {\n"
                "        while current != -1 {\n"
                "            stack.push(current);\n"
                "            current = left[current as usize];\n"
                "        }\n"
                "        current = stack.pop().unwrap();\n"
                "        out.push(values[current as usize].to_string());\n"
                "        current = right[current as usize];\n"
                "    }\n"
                "    println!(\"{}\", out.join(\" \"));\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "trees",
    "title": "Trees",
    "description": (
        "One root, no cycles, and every node reached by a single path. Height, leaves and the "
        "in-order walk are the three questions that make the shape of a tree visible."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}
