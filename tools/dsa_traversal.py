"""Modulo 6/7 — BFS/DFS: 30 questoes de teoria e 3 problemas (5 linguagens)."""

THEORY = [
    ("Which data structure drives a breadth-first search?",
     "A queue",
     ["A stack", "A hash set", "A sorted array"],
     "BFS releases vertices in the order they were discovered, which is first-in, first-out."),

    ("Which data structure drives an iterative depth-first search?",
     "A stack",
     ["A queue", "A heap", "A hash map"],
     "DFS must resume from the most recently discovered vertex, which is the top of a stack."),

    ("What does BFS compute on an unweighted graph?",
     "The shortest path in number of edges from the start",
     ["The shortest path by weight", "The minimum spanning tree", "The number of cycles"],
     "Visiting by distance means the first arrival at a vertex uses the fewest edges."),

    ("Why must a traversal mark vertices as visited?",
     "Without it, cycles make the search loop forever",
     ["To sort the vertices", "To save memory", "To avoid using a queue"],
     "A cycle would return to an already discovered vertex and repeat the same work."),

    ("What is the cost of BFS on a graph with n vertices and m edges?",
     "O(n+m)",
     ["O(n^2) always", "O(log n)", "O(m log n)"],
     "Each vertex is queued once and each edge is examined a constant number of times."),

    ("What is the cost of DFS on a graph with n vertices and m edges?",
     "O(n+m)",
     ["O(n^2) always", "O(n)", "O(m log n)"],
     "The same argument as BFS holds: every vertex and every edge is touched a bounded number of times."),

    ("What is the main memory difference between BFS and DFS?",
     "BFS can hold a whole frontier, DFS holds a path",
     ["DFS needs more memory than BFS", "Both need O(n^2)", "Neither stores anything"],
     "The BFS queue grows with the width of the graph, while the DFS stack grows with its depth."),

    ("Which traversal finds the shortest path in a grid of equal-cost moves?",
     "Breadth-first search",
     ["Depth-first search", "Binary search", "Heap sort"],
     "Every move costs the same, so expanding by layers finds the shortest route first."),

    ("What is flood fill?",
     "A traversal that spreads through connected cells of the same kind",
     ["A sort of the grid", "A search for the largest value", "A way to draw rectangles"],
     "It is a BFS or DFS over a grid, marking cells as it reaches them."),

    ("How many connected components does a grid of ones and zeroes have if you count four-neighbour adjacency?",
     "As many as the separate groups of adjacent ones",
     ["One per one in the grid", "Always one", "Always zero"],
     "Diagonal ones are not connected under four-neighbour adjacency, so each group counts once."),

    ("Why does DFS suit cycle detection in a directed graph?",
     "A back edge to a vertex still on the recursion path closes a cycle",
     ["It sorts the edges", "It finds shortest paths", "It never revisits a vertex"],
     "Only an edge pointing at an ancestor in the current path proves a cycle."),

    ("What is a topological sort produced by DFS?",
     "The reverse of the order in which vertices finish",
     ["The order in which vertices are discovered", "The order of increasing degree", "The order of the queue"],
     "A vertex finishes only after everything reachable from it, so reversing the finish order respects the edges."),

    ("What does multi-source BFS compute?",
     "The distance to the nearest source for every vertex",
     ["The distance to a single source", "The number of sources", "The longest path"],
     "Seeding the queue with every source at once makes the search expand from all of them together."),

    ("What happens to a recursive DFS on a very deep graph?",
     "It can exhaust the call stack",
     ["It silently skips vertices", "It becomes breadth-first", "It uses less memory"],
     "Each level keeps a frame, so depth is limited by the stack size rather than by memory in general."),

    ("What is the difference between a visited set and a queue in BFS?",
     "The set remembers everything seen, the queue holds what is still pending",
     ["They store the same thing", "The set holds edges only", "The queue stores distances"],
     "A vertex enters the queue once and stays in the set forever, which is what prevents repeats."),

    ("Which traversal would you use to list all files under a directory?",
     "Depth-first search",
     ["Breadth-first search", "Binary search", "Heap sort"],
     "Entering a directory fully before moving to its sibling is a depth-first walk."),

    ("What does it mean that BFS explores in layers?",
     "All vertices at distance d are visited before any at distance d+1",
     ["It sorts the vertices by value", "It visits random vertices", "It revisits the start"],
     "The queue keeps the current layer ahead of the next one, which is why distances come out ordered."),

    ("What is a frontier in a traversal?",
     "The set of discovered vertices whose neighbours are not all processed",
     ["The start vertex only", "The visited set", "The number of edges"],
     "The frontier is what the queue or stack is currently holding."),

    ("When is BFS a poor choice?",
     "When the graph is very wide and memory is limited",
     ["When edges have equal cost", "When the shortest path matters", "When the graph is a tree"],
     "A wide frontier can hold a large fraction of the graph at once."),

    ("What does a DFS preorder record?",
     "Each vertex at the moment it is first visited",
     ["Each vertex when it finishes", "Only the leaves", "Only the start"],
     "Preorder is the discovery order, which is why it is used to serialise and rebuild structures."),

    ("How does DFS detect a cycle in an undirected graph?",
     "It finds an already visited neighbour that is not the parent",
     ["It counts the edges", "It sorts the adjacency lists", "It uses a queue"],
     "In an undirected graph every edge returns to its parent, so any other visited neighbour closes a cycle."),

    ("What does BFS return when the target is unreachable?",
     "No path, usually reported as -1 or infinity",
     ["Zero", "The number of vertices", "The start again"],
     "The search exhausts the reachable component and never touches the target."),

    ("Why does a grid traversal need bounds checks?",
     "Neighbours outside the grid do not exist",
     ["Grids are always square", "Cells are stored unordered", "It avoids using a queue"],
     "Without the check the search would read cells that were never allocated."),

    ("What is the space cost of the visited set in a graph with n vertices?",
     "O(n)",
     ["O(1)", "O(m)", "O(n^2)"],
     "One flag per vertex is enough to remember whether it was reached."),

    ("Which traversal is better for finding the nearest exit in a maze?",
     "Breadth-first search",
     ["Depth-first search", "Topological sort", "Union-find"],
     "The nearest exit is a shortest-path question, which is what BFS answers."),

    ("What happens if you use a stack instead of a queue in BFS code?",
     "The traversal becomes depth-first",
     ["It becomes faster", "It stops working", "It sorts the vertices"],
     "The container decides the order of expansion, so swapping it changes the algorithm."),

    ("What does a DFS postorder record?",
     "Each vertex once its whole neighbourhood is finished",
     ["Each vertex when first seen", "Only the start", "Only the frontier"],
     "Postorder is what makes topological sorting and dependency resolution work."),

    ("Why is BFS used to test whether a graph is bipartite?",
     "It colours each layer alternately and checks for conflicts",
     ["It sorts the vertices", "It counts the edges", "It finds the longest path"],
     "Neighbours must get the opposite colour, and a clash means an odd cycle."),

    ("What is the difference between a tree traversal and a graph traversal?",
     "A graph needs a visited set, a tree does not",
     ["A tree needs a queue", "A graph has no root", "A tree cannot be traversed iteratively"],
     "Trees have no cycles and a unique path, so returning to a node is impossible."),

    ("What is the cost of a traversal that visits every cell of an r by c grid?",
     "O(r*c)",
     ["O(r+c)", "O(1)", "O((r*c)^2)"],
     "Each cell is entered once and has a constant number of neighbours."),
]

PROBLEMS = [
    {
        "title": "Grid Distance",
        "description": (
            "Read rows, columns, then the grid as rows*columns numbers where 0 is walkable and 1 is a wall, "
            "then two cell coordinates: the start and the target, both zero-based. Print the number of "
            "moves needed to go from start to target, moving up, down, left or right, or -1 when no path "
            "exists. Every move costs the same, so breadth-first search gives the shortest distance."
        ),
        "hints": [
            "Seed the queue with the start and store the distance of each cell as you discover it.",
            "A cell is discovered once; revisiting it can never improve the distance.",
        ],
        "inputs": [
            "3 3\n0 0 0\n0 1 0\n0 0 0\n0 0 2 2\n",
            "2 2\n0 0\n0 0\n0 0 1 1\n",
            "2 2\n0 1\n1 0\n0 0 1 1\n",
            "1 1\n0\n0 0 0 0\n",
            "3 4\n0 0 1 0\n1 0 1 0\n0 0 0 0\n0 0 2 3\n",
        ],
        "starter": {
            "python": "import sys\nfrom collections import deque\n\ndata = sys.stdin.read().split()\nrows = int(data[0])\ncols = int(data[1])\ngrid = [int(x) for x in data[2:2 + rows * cols]]\nstart = 2 + rows * cols\n# TODO: breadth-first search from the start cell to the target\nprint(-1)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int rows = sc.nextInt();\n        int cols = sc.nextInt();\n        int[][] grid = new int[rows][cols];\n        for (int r = 0; r < rows; r++)\n            for (int c = 0; c < cols; c++)\n                grid[r][c] = sc.nextInt();\n        int sr = sc.nextInt(), sc0 = sc.nextInt(), tr = sc.nextInt(), tc = sc.nextInt();\n        // TODO: breadth-first search from the start cell to the target\n        System.out.println(-1);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint rows = int.Parse(tokens[0]);\nint cols = int.Parse(tokens[1]);\nvar grid = tokens.Skip(2).Take(rows * cols).Select(int.Parse).ToArray();\nint at = 2 + rows * cols;\n// TODO: breadth-first search from the start cell to the target\nConsole.WriteLine(-1);\n",
            "cpp": "#include <iostream>\n#include <vector>\n#include <queue>\n\nint main() {\n    int rows, cols;\n    std::cin >> rows >> cols;\n    std::vector<int> grid(rows * cols);\n    for (int i = 0; i < rows * cols; i++) std::cin >> grid[i];\n    int sr, sc0, tr, tc;\n    std::cin >> sr >> sc0 >> tr >> tc;\n    // TODO: breadth-first search from the start cell to the target\n    std::cout << -1 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::collections::VecDeque;\nuse std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let rows: usize = it.next().unwrap().parse().unwrap();\n    let cols: usize = it.next().unwrap().parse().unwrap();\n    let grid: Vec<i64> = (0..rows * cols).map(|_| it.next().unwrap().parse().unwrap()).collect();\n    let sr: usize = it.next().unwrap().parse().unwrap();\n    let sc0: usize = it.next().unwrap().parse().unwrap();\n    let tr: usize = it.next().unwrap().parse().unwrap();\n    let tc: usize = it.next().unwrap().parse().unwrap();\n    // TODO: breadth-first search from the start cell to the target\n    println!(\"-1\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n"
                "from collections import deque\n\n"
                "data = sys.stdin.read().split()\n"
                "rows = int(data[0])\n"
                "cols = int(data[1])\n"
                "grid = [int(x) for x in data[2:2 + rows * cols]]\n"
                "at = 2 + rows * cols\n"
                "sr, sc = int(data[at]), int(data[at + 1])\n"
                "tr, tc = int(data[at + 2]), int(data[at + 3])\n\n"
                "distance = [[-1] * cols for _ in range(rows)]\n"
                "if grid[sr * cols + sc] == 0:\n"
                "    distance[sr][sc] = 0\n"
                "    queue = deque([(sr, sc)])\n"
                "    while queue:\n"
                "        r, c = queue.popleft()\n"
                "        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n"
                "            nr, nc = r + dr, c + dc\n"
                "            if 0 <= nr < rows and 0 <= nc < cols and grid[nr * cols + nc] == 0 and distance[nr][nc] == -1:\n"
                "                distance[nr][nc] = distance[r][c] + 1\n"
                "                queue.append((nr, nc))\n"
                "print(distance[tr][tc])\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int rows = sc.nextInt();\n"
                "        int cols = sc.nextInt();\n"
                "        int[][] grid = new int[rows][cols];\n"
                "        for (int r = 0; r < rows; r++)\n"
                "            for (int c = 0; c < cols; c++)\n"
                "                grid[r][c] = sc.nextInt();\n"
                "        int sr = sc.nextInt(), sc0 = sc.nextInt(), tr = sc.nextInt(), tc = sc.nextInt();\n"
                "        int[][] distance = new int[rows][cols];\n"
                "        for (int[] row : distance) Arrays.fill(row, -1);\n"
                "        int[] dr = {1, -1, 0, 0};\n"
                "        int[] dc = {0, 0, 1, -1};\n"
                "        if (grid[sr][sc0] == 0) {\n"
                "            distance[sr][sc0] = 0;\n"
                "            Deque<int[]> queue = new ArrayDeque<>();\n"
                "            queue.addLast(new int[]{sr, sc0});\n"
                "            while (!queue.isEmpty()) {\n"
                "                int[] cell = queue.pollFirst();\n"
                "                for (int d = 0; d < 4; d++) {\n"
                "                    int nr = cell[0] + dr[d];\n"
                "                    int nc = cell[1] + dc[d];\n"
                "                    if (nr >= 0 && nr < rows && nc >= 0 && nc < cols\n"
                "                        && grid[nr][nc] == 0 && distance[nr][nc] == -1) {\n"
                "                        distance[nr][nc] = distance[cell[0]][cell[1]] + 1;\n"
                "                        queue.addLast(new int[]{nr, nc});\n"
                "                    }\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "        System.out.println(distance[tr][tc]);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int rows = int.Parse(tokens[0]);\n"
                "int cols = int.Parse(tokens[1]);\n"
                "var grid = tokens.Skip(2).Take(rows * cols).Select(int.Parse).ToArray();\n"
                "int at = 2 + rows * cols;\n"
                "int sr = int.Parse(tokens[at]), sc0 = int.Parse(tokens[at + 1]);\n"
                "int tr = int.Parse(tokens[at + 2]), tc = int.Parse(tokens[at + 3]);\n"
                "var distance = new int[rows, cols];\n"
                "for (int r = 0; r < rows; r++)\n"
                "    for (int c = 0; c < cols; c++)\n"
                "        distance[r, c] = -1;\n"
                "int[] dr = { 1, -1, 0, 0 };\n"
                "int[] dc = { 0, 0, 1, -1 };\n"
                "if (grid[sr * cols + sc0] == 0)\n"
                "{\n"
                "    distance[sr, sc0] = 0;\n"
                "    var queue = new Queue<(int R, int C)>();\n"
                "    queue.Enqueue((sr, sc0));\n"
                "    while (queue.Count > 0)\n"
                "    {\n"
                "        var (r, c) = queue.Dequeue();\n"
                "        for (int d = 0; d < 4; d++)\n"
                "        {\n"
                "            int nr = r + dr[d], nc = c + dc[d];\n"
                "            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols\n"
                "                && grid[nr * cols + nc] == 0 && distance[nr, nc] == -1)\n"
                "            {\n"
                "                distance[nr, nc] = distance[r, c] + 1;\n"
                "                queue.Enqueue((nr, nc));\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "}\n"
                "Console.WriteLine(distance[tr, tc]);\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <queue>\n\n"
                "int main() {\n"
                "    int rows, cols;\n"
                "    std::cin >> rows >> cols;\n"
                "    std::vector<int> grid(rows * cols);\n"
                "    for (int i = 0; i < rows * cols; i++) std::cin >> grid[i];\n"
                "    int sr, sc0, tr, tc;\n"
                "    std::cin >> sr >> sc0 >> tr >> tc;\n"
                "    std::vector<std::vector<int>> distance(rows, std::vector<int>(cols, -1));\n"
                "    int dr[4] = {1, -1, 0, 0};\n"
                "    int dc[4] = {0, 0, 1, -1};\n"
                "    if (grid[sr * cols + sc0] == 0) {\n"
                "        distance[sr][sc0] = 0;\n"
                "        std::queue<std::pair<int, int>> q;\n"
                "        q.push({sr, sc0});\n"
                "        while (!q.empty()) {\n"
                "            auto cell = q.front(); q.pop();\n"
                "            for (int d = 0; d < 4; d++) {\n"
                "                int nr = cell.first + dr[d];\n"
                "                int nc = cell.second + dc[d];\n"
                "                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols\n"
                "                    && grid[nr * cols + nc] == 0 && distance[nr][nc] == -1) {\n"
                "                    distance[nr][nc] = distance[cell.first][cell.second] + 1;\n"
                "                    q.push({nr, nc});\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    std::cout << distance[tr][tc] << std::endl;\n"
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
                "    let rows: usize = it.next().unwrap().parse().unwrap();\n"
                "    let cols: usize = it.next().unwrap().parse().unwrap();\n"
                "    let grid: Vec<i64> = (0..rows * cols).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    let sr: usize = it.next().unwrap().parse().unwrap();\n"
                "    let sc0: usize = it.next().unwrap().parse().unwrap();\n"
                "    let tr: usize = it.next().unwrap().parse().unwrap();\n"
                "    let tc: usize = it.next().unwrap().parse().unwrap();\n"
                "    let mut distance = vec![vec![-1i64; cols]; rows];\n"
                "    let dr: [i64; 4] = [1, -1, 0, 0];\n"
                "    let dc: [i64; 4] = [0, 0, 1, -1];\n"
                "    if grid[sr * cols + sc0] == 0 {\n"
                "        distance[sr][sc0] = 0;\n"
                "        let mut queue: VecDeque<(usize, usize)> = VecDeque::new();\n"
                "        queue.push_back((sr, sc0));\n"
                "        while let Some((r, c)) = queue.pop_front() {\n"
                "            for d in 0..4 {\n"
                "                let nr = r as i64 + dr[d];\n"
                "                let nc = c as i64 + dc[d];\n"
                "                if nr >= 0 && nc >= 0 && (nr as usize) < rows && (nc as usize) < cols {\n"
                "                    let (nr, nc) = (nr as usize, nc as usize);\n"
                "                    if grid[nr * cols + nc] == 0 && distance[nr][nc] == -1 {\n"
                "                        distance[nr][nc] = distance[r][c] + 1;\n"
                "                        queue.push_back((nr, nc));\n"
                "                    }\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", distance[tr][tc]);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Islands",
        "description": (
            "Read rows, columns and a grid of 0 and 1, then print how many islands of 1 it contains. Two "
            "cells belong to the same island when they are adjacent horizontally or vertically, never "
            "diagonally. Every time an unvisited 1 is found, flood fill it and count one island."
        ),
        "hints": [
            "A flood fill is a traversal that only moves into cells holding a 1.",
            "Mark cells as soon as they are queued so they are not counted twice.",
        ],
        "inputs": [
            "3 3\n1 1 0\n1 0 0\n0 0 1\n",
            "1 1\n1\n",
            "2 2\n0 0\n0 0\n",
            "3 3\n1 1 1\n1 1 1\n1 1 1\n",
            "3 4\n1 0 1 0\n0 1 0 1\n1 0 1 0\n",
        ],
        "starter": {
            "python": "import sys\nfrom collections import deque\n\ndata = sys.stdin.read().split()\nrows = int(data[0])\ncols = int(data[1])\ngrid = [int(x) for x in data[2:2 + rows * cols]]\n# TODO: count the four-connected groups of ones\nprint(0)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int rows = sc.nextInt();\n        int cols = sc.nextInt();\n        int[][] grid = new int[rows][cols];\n        for (int r = 0; r < rows; r++)\n            for (int c = 0; c < cols; c++)\n                grid[r][c] = sc.nextInt();\n        // TODO: count the four-connected groups of ones\n        System.out.println(0);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint rows = int.Parse(tokens[0]);\nint cols = int.Parse(tokens[1]);\nvar grid = tokens.Skip(2).Take(rows * cols).Select(int.Parse).ToArray();\n// TODO: count the four-connected groups of ones\nConsole.WriteLine(0);\n",
            "cpp": "#include <iostream>\n#include <vector>\n#include <queue>\n\nint main() {\n    int rows, cols;\n    std::cin >> rows >> cols;\n    std::vector<int> grid(rows * cols);\n    for (int i = 0; i < rows * cols; i++) std::cin >> grid[i];\n    // TODO: count the four-connected groups of ones\n    std::cout << 0 << std::endl;\n    return 0;\n}\n",
            "rust": "use std::collections::VecDeque;\nuse std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let rows: usize = it.next().unwrap().parse().unwrap();\n    let cols: usize = it.next().unwrap().parse().unwrap();\n    let grid: Vec<i64> = (0..rows * cols).map(|_| it.next().unwrap().parse().unwrap()).collect();\n    // TODO: count the four-connected groups of ones\n    println!(\"0\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n"
                "from collections import deque\n\n"
                "data = sys.stdin.read().split()\n"
                "rows = int(data[0])\n"
                "cols = int(data[1])\n"
                "grid = [int(x) for x in data[2:2 + rows * cols]]\n"
                "seen = [False] * (rows * cols)\n"
                "islands = 0\n"
                "for start in range(rows * cols):\n"
                "    if grid[start] != 1 or seen[start]:\n"
                "        continue\n"
                "    islands += 1\n"
                "    seen[start] = True\n"
                "    queue = deque([start])\n"
                "    while queue:\n"
                "        cell = queue.popleft()\n"
                "        r, c = divmod(cell, cols)\n"
                "        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n"
                "            nr, nc = r + dr, c + dc\n"
                "            if 0 <= nr < rows and 0 <= nc < cols:\n"
                "                nxt = nr * cols + nc\n"
                "                if grid[nxt] == 1 and not seen[nxt]:\n"
                "                    seen[nxt] = True\n"
                "                    queue.append(nxt)\n"
                "print(islands)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int rows = sc.nextInt();\n"
                "        int cols = sc.nextInt();\n"
                "        int[][] grid = new int[rows][cols];\n"
                "        for (int r = 0; r < rows; r++)\n"
                "            for (int c = 0; c < cols; c++)\n"
                "                grid[r][c] = sc.nextInt();\n"
                "        boolean[][] seen = new boolean[rows][cols];\n"
                "        int[] dr = {1, -1, 0, 0};\n"
                "        int[] dc = {0, 0, 1, -1};\n"
                "        int islands = 0;\n"
                "        for (int r = 0; r < rows; r++) {\n"
                "            for (int c = 0; c < cols; c++) {\n"
                "                if (grid[r][c] != 1 || seen[r][c]) continue;\n"
                "                islands++;\n"
                "                seen[r][c] = true;\n"
                "                Deque<int[]> queue = new ArrayDeque<>();\n"
                "                queue.addLast(new int[]{r, c});\n"
                "                while (!queue.isEmpty()) {\n"
                "                    int[] cell = queue.pollFirst();\n"
                "                    for (int d = 0; d < 4; d++) {\n"
                "                        int nr = cell[0] + dr[d];\n"
                "                        int nc = cell[1] + dc[d];\n"
                "                        if (nr >= 0 && nr < rows && nc >= 0 && nc < cols\n"
                "                            && grid[nr][nc] == 1 && !seen[nr][nc]) {\n"
                "                            seen[nr][nc] = true;\n"
                "                            queue.addLast(new int[]{nr, nc});\n"
                "                        }\n"
                "                    }\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "        System.out.println(islands);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int rows = int.Parse(tokens[0]);\n"
                "int cols = int.Parse(tokens[1]);\n"
                "var grid = tokens.Skip(2).Take(rows * cols).Select(int.Parse).ToArray();\n"
                "var seen = new bool[rows * cols];\n"
                "int[] dr = { 1, -1, 0, 0 };\n"
                "int[] dc = { 0, 0, 1, -1 };\n"
                "int islands = 0;\n"
                "for (int start = 0; start < rows * cols; start++)\n"
                "{\n"
                "    if (grid[start] != 1 || seen[start]) continue;\n"
                "    islands++;\n"
                "    seen[start] = true;\n"
                "    var queue = new Queue<int>();\n"
                "    queue.Enqueue(start);\n"
                "    while (queue.Count > 0)\n"
                "    {\n"
                "        int cell = queue.Dequeue();\n"
                "        int r = cell / cols, c = cell % cols;\n"
                "        for (int d = 0; d < 4; d++)\n"
                "        {\n"
                "            int nr = r + dr[d], nc = c + dc[d];\n"
                "            if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;\n"
                "            int next = nr * cols + nc;\n"
                "            if (grid[next] == 1 && !seen[next])\n"
                "            {\n"
                "                seen[next] = true;\n"
                "                queue.Enqueue(next);\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "}\n"
                "Console.WriteLine(islands);\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <queue>\n\n"
                "int main() {\n"
                "    int rows, cols;\n"
                "    std::cin >> rows >> cols;\n"
                "    std::vector<int> grid(rows * cols);\n"
                "    for (int i = 0; i < rows * cols; i++) std::cin >> grid[i];\n"
                "    std::vector<bool> seen(rows * cols, false);\n"
                "    int dr[4] = {1, -1, 0, 0};\n"
                "    int dc[4] = {0, 0, 1, -1};\n"
                "    int islands = 0;\n"
                "    for (int start = 0; start < rows * cols; start++) {\n"
                "        if (grid[start] != 1 || seen[start]) continue;\n"
                "        islands++;\n"
                "        seen[start] = true;\n"
                "        std::queue<int> q;\n"
                "        q.push(start);\n"
                "        while (!q.empty()) {\n"
                "            int cell = q.front(); q.pop();\n"
                "            int r = cell / cols, c = cell % cols;\n"
                "            for (int d = 0; d < 4; d++) {\n"
                "                int nr = r + dr[d], nc = c + dc[d];\n"
                "                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;\n"
                "                int next = nr * cols + nc;\n"
                "                if (grid[next] == 1 && !seen[next]) {\n"
                "                    seen[next] = true;\n"
                "                    q.push(next);\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    std::cout << islands << std::endl;\n"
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
                "    let rows: usize = it.next().unwrap().parse().unwrap();\n"
                "    let cols: usize = it.next().unwrap().parse().unwrap();\n"
                "    let grid: Vec<i64> = (0..rows * cols).map(|_| it.next().unwrap().parse().unwrap()).collect();\n"
                "    let mut seen = vec![false; rows * cols];\n"
                "    let dr: [i64; 4] = [1, -1, 0, 0];\n"
                "    let dc: [i64; 4] = [0, 0, 1, -1];\n"
                "    let mut islands = 0;\n"
                "    for start in 0..rows * cols {\n"
                "        if grid[start] != 1 || seen[start] { continue; }\n"
                "        islands += 1;\n"
                "        seen[start] = true;\n"
                "        let mut queue: VecDeque<usize> = VecDeque::new();\n"
                "        queue.push_back(start);\n"
                "        while let Some(cell) = queue.pop_front() {\n"
                "            let r = (cell / cols) as i64;\n"
                "            let c = (cell % cols) as i64;\n"
                "            for d in 0..4 {\n"
                "                let nr = r + dr[d];\n"
                "                let nc = c + dc[d];\n"
                "                if nr < 0 || nc < 0 || nr as usize >= rows || nc as usize >= cols { continue; }\n"
                "                let next = nr as usize * cols + nc as usize;\n"
                "                if grid[next] == 1 && !seen[next] {\n"
                "                    seen[next] = true;\n"
                "                    queue.push_back(next);\n"
                "                }\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", islands);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "DFS Order",
        "description": (
            "Read n, m, then m directed edges of a graph with vertices numbered from 1 to n, and finally a "
            "starting vertex. Print the depth-first preorder from that vertex, visiting neighbours in "
            "ascending order, separated by single spaces. Push neighbours in reverse order onto a stack so "
            "the smallest one is explored first."
        ),
        "hints": [
            "Sort each adjacency list before pushing, then push in reverse so the smallest pops first.",
            "Mark a vertex as visited when it is popped, and skip it if it was already visited.",
        ],
        "inputs": [
            "4 4\n1 2\n1 3\n2 4\n3 4\n1\n",
            "1 0\n1\n",
            "3 2\n1 2\n2 3\n1\n",
            "4 3\n1 2\n1 3\n1 4\n1\n",
            "5 4\n2 3\n2 4\n3 5\n1 2\n1\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nm = int(data[1])\nadj = [[] for _ in range(n + 1)]\n# TODO: read the edges, sort the neighbours and walk depth-first from the start\nprint(\"\")\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int m = sc.nextInt();\n        List<List<Integer>> adj = new ArrayList<>();\n        for (int i = 0; i <= n; i++) adj.add(new ArrayList<>());\n        // TODO: read the edges, sort the neighbours and walk depth-first from the start\n        System.out.println();\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nint m = int.Parse(tokens[1]);\nvar adj = Enumerable.Range(0, n + 1).Select(_ => new List<int>()).ToArray();\n// TODO: read the edges, sort the neighbours and walk depth-first from the start\nConsole.WriteLine();\n",
            "cpp": "#include <iostream>\n#include <vector>\n#include <algorithm>\n\nint main() {\n    int n, m;\n    std::cin >> n >> m;\n    std::vector<std::vector<int>> adj(n + 1);\n    // TODO: read the edges, sort the neighbours and walk depth-first from the start\n    std::cout << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let m: usize = it.next().unwrap().parse().unwrap();\n    let mut adj: Vec<Vec<usize>> = vec![Vec::new(); n + 1];\n    // TODO: read the edges, sort the neighbours and walk depth-first from the start\n    println!();\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "m = int(data[1])\n"
                "adj = [[] for _ in range(n + 1)]\n"
                "i = 2\n"
                "for _ in range(m):\n"
                "    a = int(data[i]); b = int(data[i + 1]); i += 2\n"
                "    adj[a].append(b)\n"
                "start = int(data[i])\n"
                "for neighbours in adj:\n"
                "    neighbours.sort()\n"
                "seen = [False] * (n + 1)\n"
                "order = []\n"
                "stack = [start]\n"
                "while stack:\n"
                "    node = stack.pop()\n"
                "    if seen[node]:\n"
                "        continue\n"
                "    seen[node] = True\n"
                "    order.append(str(node))\n"
                "    for neighbour in reversed(adj[node]):\n"
                "        if not seen[neighbour]:\n"
                "            stack.append(neighbour)\n"
                "print(\" \".join(order))\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int m = sc.nextInt();\n"
                "        List<List<Integer>> adj = new ArrayList<>();\n"
                "        for (int i = 0; i <= n; i++) adj.add(new ArrayList<>());\n"
                "        for (int e = 0; e < m; e++) {\n"
                "            int a = sc.nextInt();\n"
                "            int b = sc.nextInt();\n"
                "            adj.get(a).add(b);\n"
                "        }\n"
                "        int start = sc.nextInt();\n"
                "        for (List<Integer> neighbours : adj) Collections.sort(neighbours);\n"
                "        boolean[] seen = new boolean[n + 1];\n"
                "        Deque<Integer> stack = new ArrayDeque<>();\n"
                "        stack.push(start);\n"
                "        StringBuilder out = new StringBuilder();\n"
                "        while (!stack.isEmpty()) {\n"
                "            int node = stack.pop();\n"
                "            if (seen[node]) continue;\n"
                "            seen[node] = true;\n"
                "            if (out.length() > 0) out.append(' ');\n"
                "            out.append(node);\n"
                "            List<Integer> neighbours = adj.get(node);\n"
                "            for (int k = neighbours.size() - 1; k >= 0; k--) {\n"
                "                int next = neighbours.get(k);\n"
                "                if (!seen[next]) stack.push(next);\n"
                "            }\n"
                "        }\n"
                "        System.out.println(out);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "int m = int.Parse(tokens[1]);\n"
                "var adj = Enumerable.Range(0, n + 1).Select(_ => new List<int>()).ToArray();\n"
                "int i = 2;\n"
                "for (int e = 0; e < m; e++)\n"
                "{\n"
                "    int a = int.Parse(tokens[i++]);\n"
                "    int b = int.Parse(tokens[i++]);\n"
                "    adj[a].Add(b);\n"
                "}\n"
                "int start = int.Parse(tokens[i]);\n"
                "foreach (var neighbours in adj) neighbours.Sort();\n"
                "var seen = new bool[n + 1];\n"
                "var stack = new Stack<int>();\n"
                "stack.Push(start);\n"
                "var order = new List<string>();\n"
                "while (stack.Count > 0)\n"
                "{\n"
                "    int node = stack.Pop();\n"
                "    if (seen[node]) continue;\n"
                "    seen[node] = true;\n"
                "    order.Add(node.ToString());\n"
                "    for (int k = adj[node].Count - 1; k >= 0; k--)\n"
                "    {\n"
                "        int next = adj[node][k];\n"
                "        if (!seen[next]) stack.Push(next);\n"
                "    }\n"
                "}\n"
                "Console.WriteLine(string.Join(\" \", order));\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <algorithm>\n"
                "#include <string>\n\n"
                "int main() {\n"
                "    int n, m;\n"
                "    std::cin >> n >> m;\n"
                "    std::vector<std::vector<int>> adj(n + 1);\n"
                "    for (int e = 0; e < m; e++) {\n"
                "        int a, b;\n"
                "        std::cin >> a >> b;\n"
                "        adj[a].push_back(b);\n"
                "    }\n"
                "    int start;\n"
                "    std::cin >> start;\n"
                "    for (auto& neighbours : adj) std::sort(neighbours.begin(), neighbours.end());\n"
                "    std::vector<bool> seen(n + 1, false);\n"
                "    std::vector<int> stack;\n"
                "    stack.push_back(start);\n"
                "    std::vector<std::string> order;\n"
                "    while (!stack.empty()) {\n"
                "        int node = stack.back(); stack.pop_back();\n"
                "        if (seen[node]) continue;\n"
                "        seen[node] = true;\n"
                "        order.push_back(std::to_string(node));\n"
                "        for (int k = (int)adj[node].size() - 1; k >= 0; k--) {\n"
                "            int next = adj[node][k];\n"
                "            if (!seen[next]) stack.push_back(next);\n"
                "        }\n"
                "    }\n"
                "    for (size_t k = 0; k < order.size(); k++) {\n"
                "        if (k) std::cout << ' ';\n"
                "        std::cout << order[k];\n"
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
                "    let m: usize = it.next().unwrap().parse().unwrap();\n"
                "    let mut adj: Vec<Vec<usize>> = vec![Vec::new(); n + 1];\n"
                "    for _ in 0..m {\n"
                "        let a: usize = it.next().unwrap().parse().unwrap();\n"
                "        let b: usize = it.next().unwrap().parse().unwrap();\n"
                "        adj[a].push(b);\n"
                "    }\n"
                "    let start: usize = it.next().unwrap().parse().unwrap();\n"
                "    for neighbours in adj.iter_mut() {\n"
                "        neighbours.sort();\n"
                "    }\n"
                "    let mut seen = vec![false; n + 1];\n"
                "    let mut stack: Vec<usize> = vec![start];\n"
                "    let mut order: Vec<String> = Vec::new();\n"
                "    while let Some(node) = stack.pop() {\n"
                "        if seen[node] { continue; }\n"
                "        seen[node] = true;\n"
                "        order.push(node.to_string());\n"
                "        for &next in adj[node].iter().rev() {\n"
                "            if !seen[next] {\n"
                "                stack.push(next);\n"
                "            }\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", order.join(\" \"));\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "traversal",
    "title": "BFS and DFS",
    "description": (
        "Two orders of exploration decide everything else: breadth-first grows in layers and "
        "finds shortest paths, depth-first dives and remembers the way back."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}
