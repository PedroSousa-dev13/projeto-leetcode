"""Modulo 4/7 — Graphs: 30 questoes de teoria e 3 problemas (5 linguagens).

Os tres problemas leem a mesma entrada: n, m e depois m pares de vertices
(1-based). Assim o que muda e a pergunta, nao o formato.
"""

THEORY = [
    ("What is a vertex in a graph?",
     "One of the objects the graph is about",
     ["A connection between two objects", "The weight of a connection", "The number of edges"],
     "Vertices are the entities; edges are the relationships between them."),

    ("What is an edge in a graph?",
     "A connection between two vertices",
     ["A vertex with no neighbours", "The size of the graph", "A cycle of length one"],
     "An edge records that two vertices are related, and it may carry a weight."),

    ("What is the degree of a vertex in an undirected graph?",
     "How many edges touch it",
     ["How many vertices the graph has", "Its distance from vertex one", "How many cycles it belongs to"],
     "Every incident edge adds one to the degree, and a self-loop adds two."),

    ("What is a path in a graph?",
     "A sequence of vertices where each consecutive pair is joined by an edge",
     ["Any set of vertices", "A cycle with a repeated vertex", "A single edge"],
     "A path walks from one vertex to another without jumping between unconnected vertices."),

    ("When is a graph connected?",
     "When every vertex can be reached from every other vertex",
     ["When every vertex has the same degree", "When it has no cycles", "When it has more edges than vertices"],
     "Connectivity is about reachability, not about how many edges exist."),

    ("What is a cycle?",
     "A path that starts and ends at the same vertex without repeating edges",
     ["Any closed shape drawn on screen", "Two edges with the same weight", "A vertex with degree two"],
     "Returning to the start closes the walk, which is what makes it a cycle."),

    ("Which representation answers whether two vertices are adjacent in O(1)?",
     "An adjacency matrix",
     ["An adjacency list", "An edge list", "A union-find structure"],
     "The matrix stores a cell per pair, so the answer is a single lookup at the cost of O(n^2) space."),

    ("When is an adjacency list a better choice than a matrix?",
     "When the graph is sparse",
     ["When the graph is complete", "When every vertex has degree n-1", "When lookups must be O(1)"],
     "A list stores only the edges that exist, so a sparse graph costs O(n+m) instead of O(n^2)."),

    ("What does a directed graph add over an undirected one?",
     "Edges have a direction, so adjacency is not symmetric",
     ["Edges carry weights", "Vertices carry labels", "Cycles become impossible"],
     "Going from a to b does not imply going from b to a, which is why in-degree and out-degree differ."),

    ("What is the in-degree of a vertex in a directed graph?",
     "The number of edges arriving at it",
     ["The number of edges leaving it", "Its total degree divided by two", "The number of vertices it can reach"],
     "In-degree counts arrivals; out-degree counts departures."),

    ("What is a topological order?",
     "A linear order where every edge points forward",
     ["The order vertices were inserted", "The order of increasing degree", "Any order of the vertices"],
     "It exists only for directed acyclic graphs, and it is what build systems rely on."),

    ("Which structure detects a cycle in an undirected graph while adding edges?",
     "Union-find",
     ["A stack", "A hash set of vertices", "A sorted list of edges"],
     "An edge whose two endpoints already share a set closes a cycle."),

    ("What does union-find support efficiently?",
     "Merging sets and asking which set an element belongs to",
     ["Sorting vertices by degree", "Finding the shortest path", "Storing edge weights"],
     "Path compression and union by rank keep both operations almost constant."),

    ("How many edges does a connected undirected graph need at minimum to have no cycle?",
     "n-1",
     ["n", "n+1", "2n"],
     "Fewer than n-1 leaves it disconnected, and n-1 with no cycle is exactly a tree."),

    ("What is a spanning tree?",
     "A subset of edges that connects every vertex without cycles",
     ["A tree that contains every possible edge", "The shortest path between two vertices", "A cycle that visits every vertex"],
     "It keeps the graph connected using the smallest possible set of edges."),

    ("Which algorithm finds shortest paths from one source in a graph without weights?",
     "Breadth-first search",
     ["Depth-first search", "Binary search", "Union-find"],
     "Visiting in order of distance makes the first arrival the shortest one."),

    ("Why does Dijkstra need non-negative weights?",
     "A negative edge could make a longer path cheaper after it was already settled",
     ["It cannot store negative numbers", "It sorts edges by weight", "It uses a stack"],
     "The algorithm finalises a vertex when it is popped, which is only safe if no later detour can undercut it."),

    ("What does a self-loop contribute to the degree of its vertex?",
     "Two, because it counts as both ends",
     ["One", "Zero", "It is not allowed"],
     "The edge leaves and arrives at the same vertex, so both ends touch it."),

    ("What is a bipartite graph?",
     "One whose vertices split into two groups with edges only between groups",
     ["One with exactly two cycles", "One with two connected components", "One where every vertex has degree two"],
     "Two-colouring succeeds exactly when no odd cycle exists."),

    ("What is the space cost of an adjacency list for a graph with n vertices and m edges?",
     "O(n+m)",
     ["O(n^2) always", "O(m^2)", "O(1)"],
     "One entry per vertex plus two entries per undirected edge, so it follows the size of the data."),

    ("What is the space cost of an adjacency matrix?",
     "O(n^2)",
     ["O(n+m)", "O(m)", "O(n)"],
     "Every pair of vertices gets a cell whether or not an edge exists."),

    ("What is the cost of breadth-first search on a graph with n vertices and m edges?",
     "O(n+m)",
     ["O(n^2) always", "O(log n)", "O(m log n)"],
     "Each vertex is queued once and each edge is examined at most twice."),

    ("What is a strongly connected component?",
     "A maximal set of vertices where each can reach every other",
     ["A component with no edges", "A component with a single vertex", "A set of vertices with the same degree"],
     "Reachability has to work in both directions, not just from one starting point."),

    ("What is a DAG?",
     "A directed graph with no cycles",
     ["A graph where every vertex has degree two", "An undirected graph that is connected", "A graph with exactly one cycle"],
     "The absence of cycles is what allows a topological order to exist."),

    ("Why is a graph with n vertices and more than n-1 edges guaranteed to have a cycle?",
     "A cycle-free connected graph can only afford n-1 edges",
     ["Extra edges must be parallel", "Vertices run out of labels", "The degree sum would be too small"],
     "Starting from a spanning tree, any further edge must connect two vertices already joined."),

    ("What does it mean for a graph to be dense?",
     "It has close to the maximum possible number of edges",
     ["It has no isolated vertices", "Every vertex has the same degree", "It contains many cycles"],
     "Density compares the edge count with the n(n-1)/2 an undirected graph could hold."),

    ("How can a vertex with no edges be described?",
     "It is isolated and forms its own component",
     ["It is a cycle of length zero", "It has degree one", "It cannot exist in a graph"],
     "Nothing connects it, so it is reachable from nothing else."),

    ("What does a weighted edge represent?",
     "A cost, distance or capacity attached to the connection",
     ["A second connection between the same vertices", "The number of times the edge is used", "The degree of the vertex"],
     "The weight turns a structural question into an optimisation question."),

    ("Which traversal naturally detects whether a graph is bipartite?",
     "Breadth-first search that colours each level alternately",
     ["Depth-first search without colours", "Union-find", "Topological sort"],
     "Neighbours must receive the opposite colour, and a conflict means an odd cycle exists."),

    ("What does it mean that two vertices are in different connected components?",
     "No path joins them",
     ["They have different degrees", "They are both isolated", "They belong to different graphs"],
     "Components are the groups that can reach each other, so different components cannot."),
]

PROBLEMS = [
    {
        "title": "Vertex Degrees",
        "description": (
            "Read n, then m, then m pairs of vertices describing an undirected graph with vertices numbered "
            "from 1 to n. Print the degree of every vertex, in order from 1 to n, separated by single "
            "spaces. Each edge adds one to both of its endpoints."
        ),
        "hints": [
            "An undirected edge touches two vertices, so increment both counters.",
            "A graph with no edges still has n vertices, all with degree zero.",
        ],
        "inputs": [
            "3 2\n1 2\n2 3\n",
            "4 3\n1 2\n3 4\n2 3\n",
            "4 4\n1 2\n2 3\n3 4\n4 1\n",
            "5 0\n",
            "6 5\n1 2\n2 3\n3 1\n4 5\n5 6\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nm = int(data[1])\ndegrees = [0] * (n + 1)\n# TODO: read the m edges and count the degree of each vertex\nprint(\" \".join(str(d) for d in degrees[1:]))\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int m = sc.nextInt();\n        int[] degrees = new int[n + 1];\n        // TODO: read the m edges and count the degree of each vertex\n        StringBuilder sb = new StringBuilder();\n        for (int i = 1; i <= n; i++) { if (i > 1) sb.append(' '); sb.append(degrees[i]); }\n        System.out.println(sb);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nint m = int.Parse(tokens[1]);\nvar degrees = new int[n + 1];\n// TODO: read the m edges and count the degree of each vertex\nConsole.WriteLine(string.Join(\" \", degrees.Skip(1)));\n",
            "cpp": "#include <iostream>\n#include <vector>\n\nint main() {\n    int n, m;\n    std::cin >> n >> m;\n    std::vector<int> degrees(n + 1, 0);\n    // TODO: read the m edges and count the degree of each vertex\n    for (int i = 1; i <= n; i++) {\n        if (i > 1) std::cout << ' ';\n        std::cout << degrees[i];\n    }\n    std::cout << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let m: usize = it.next().unwrap().parse().unwrap();\n    let mut degrees = vec![0i64; n + 1];\n    // TODO: read the m edges and count the degree of each vertex\n    let parts: Vec<String> = (1..=n).map(|i| degrees[i].to_string()).collect();\n    println!(\"{}\", parts.join(\" \"));\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "m = int(data[1])\n"
                "degrees = [0] * (n + 1)\n"
                "i = 2\n"
                "for _ in range(m):\n"
                "    a = int(data[i]); b = int(data[i + 1]); i += 2\n"
                "    degrees[a] += 1\n"
                "    degrees[b] += 1\n"
                "print(\" \".join(str(d) for d in degrees[1:]))\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int m = sc.nextInt();\n"
                "        int[] degrees = new int[n + 1];\n"
                "        for (int i = 0; i < m; i++) {\n"
                "            int a = sc.nextInt();\n"
                "            int b = sc.nextInt();\n"
                "            degrees[a]++;\n"
                "            degrees[b]++;\n"
                "        }\n"
                "        StringBuilder sb = new StringBuilder();\n"
                "        for (int i = 1; i <= n; i++) {\n"
                "            if (i > 1) sb.append(' ');\n"
                "            sb.append(degrees[i]);\n"
                "        }\n"
                "        System.out.println(sb);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "int m = int.Parse(tokens[1]);\n"
                "var degrees = new int[n + 1];\n"
                "int i = 2;\n"
                "for (int edge = 0; edge < m; edge++)\n"
                "{\n"
                "    int a = int.Parse(tokens[i++]);\n"
                "    int b = int.Parse(tokens[i++]);\n"
                "    degrees[a]++;\n"
                "    degrees[b]++;\n"
                "}\n"
                "Console.WriteLine(string.Join(\" \", degrees.Skip(1)));\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n\n"
                "int main() {\n"
                "    int n, m;\n"
                "    std::cin >> n >> m;\n"
                "    std::vector<int> degrees(n + 1, 0);\n"
                "    for (int e = 0; e < m; e++) {\n"
                "        int a, b;\n"
                "        std::cin >> a >> b;\n"
                "        degrees[a]++;\n"
                "        degrees[b]++;\n"
                "    }\n"
                "    for (int i = 1; i <= n; i++) {\n"
                "        if (i > 1) std::cout << ' ';\n"
                "        std::cout << degrees[i];\n"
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
                "    let mut degrees = vec![0i64; n + 1];\n"
                "    for _ in 0..m {\n"
                "        let a: usize = it.next().unwrap().parse().unwrap();\n"
                "        let b: usize = it.next().unwrap().parse().unwrap();\n"
                "        degrees[a] += 1;\n"
                "        degrees[b] += 1;\n"
                "    }\n"
                "    let parts: Vec<String> = (1..=n).map(|i| degrees[i].to_string()).collect();\n"
                "    println!(\"{}\", parts.join(\" \"));\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Connected Components",
        "description": (
            "Read n, m and the m edges of an undirected graph, then print how many connected components "
            "it has. Union-find is the shortest route: start with n separate sets and merge the endpoints "
            "of every edge, decreasing the count each time two different sets join."
        ),
        "hints": [
            "Begin with the answer equal to n, one component per vertex.",
            "An edge only reduces the count when its endpoints were in different sets.",
        ],
        "inputs": [
            "3 2\n1 2\n2 3\n",
            "4 3\n1 2\n3 4\n2 3\n",
            "4 4\n1 2\n2 3\n3 4\n4 1\n",
            "5 0\n",
            "6 5\n1 2\n2 3\n3 1\n4 5\n5 6\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nm = int(data[1])\nparent = list(range(n + 1))\n# TODO: union the endpoints of every edge and count the remaining components\nprint(n)\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int m = sc.nextInt();\n        int[] parent = new int[n + 1];\n        for (int i = 0; i <= n; i++) parent[i] = i;\n        // TODO: union the endpoints of every edge and count the remaining components\n        System.out.println(n);\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nint m = int.Parse(tokens[1]);\nvar parent = Enumerable.Range(0, n + 1).ToArray();\n// TODO: union the endpoints of every edge and count the remaining components\nConsole.WriteLine(n);\n",
            "cpp": "#include <iostream>\n#include <vector>\n#include <numeric>\n\nint main() {\n    int n, m;\n    std::cin >> n >> m;\n    std::vector<int> parent(n + 1);\n    std::iota(parent.begin(), parent.end(), 0);\n    // TODO: union the endpoints of every edge and count the remaining components\n    std::cout << n << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let m: usize = it.next().unwrap().parse().unwrap();\n    let mut parent: Vec<usize> = (0..=n).collect();\n    // TODO: union the endpoints of every edge and count the remaining components\n    println!(\"{}\", n);\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "m = int(data[1])\n"
                "parent = list(range(n + 1))\n\n"
                "def find(x):\n"
                "    while parent[x] != x:\n"
                "        parent[x] = parent[parent[x]]\n"
                "        x = parent[x]\n"
                "    return x\n\n"
                "components = n\n"
                "i = 2\n"
                "for _ in range(m):\n"
                "    a = find(int(data[i]))\n"
                "    b = find(int(data[i + 1]))\n"
                "    i += 2\n"
                "    if a != b:\n"
                "        parent[a] = b\n"
                "        components -= 1\n"
                "print(components)\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    static int[] parent;\n\n"
                "    static int find(int x) {\n"
                "        while (parent[x] != x) {\n"
                "            parent[x] = parent[parent[x]];\n"
                "            x = parent[x];\n"
                "        }\n"
                "        return x;\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int m = sc.nextInt();\n"
                "        parent = new int[n + 1];\n"
                "        for (int i = 0; i <= n; i++) parent[i] = i;\n"
                "        int components = n;\n"
                "        for (int e = 0; e < m; e++) {\n"
                "            int a = find(sc.nextInt());\n"
                "            int b = find(sc.nextInt());\n"
                "            if (a != b) { parent[a] = b; components--; }\n"
                "        }\n"
                "        System.out.println(components);\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "int m = int.Parse(tokens[1]);\n"
                "var parent = Enumerable.Range(0, n + 1).ToArray();\n\n"
                "int Find(int x)\n"
                "{\n"
                "    while (parent[x] != x)\n"
                "    {\n"
                "        parent[x] = parent[parent[x]];\n"
                "        x = parent[x];\n"
                "    }\n"
                "    return x;\n"
                "}\n\n"
                "int components = n;\n"
                "int i = 2;\n"
                "for (int edge = 0; edge < m; edge++)\n"
                "{\n"
                "    int a = Find(int.Parse(tokens[i++]));\n"
                "    int b = Find(int.Parse(tokens[i++]));\n"
                "    if (a != b)\n"
                "    {\n"
                "        parent[a] = b;\n"
                "        components--;\n"
                "    }\n"
                "}\n"
                "Console.WriteLine(components);\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <numeric>\n\n"
                "std::vector<int> parent;\n\n"
                "int find(int x) {\n"
                "    while (parent[x] != x) {\n"
                "        parent[x] = parent[parent[x]];\n"
                "        x = parent[x];\n"
                "    }\n"
                "    return x;\n"
                "}\n\n"
                "int main() {\n"
                "    int n, m;\n"
                "    std::cin >> n >> m;\n"
                "    parent.resize(n + 1);\n"
                "    std::iota(parent.begin(), parent.end(), 0);\n"
                "    int components = n;\n"
                "    for (int e = 0; e < m; e++) {\n"
                "        int a, b;\n"
                "        std::cin >> a >> b;\n"
                "        int ra = find(a), rb = find(b);\n"
                "        if (ra != rb) {\n"
                "            parent[ra] = rb;\n"
                "            components--;\n"
                "        }\n"
                "    }\n"
                "    std::cout << components << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn find(parent: &mut Vec<usize>, mut x: usize) -> usize {\n"
                "    while parent[x] != x {\n"
                "        parent[x] = parent[parent[x]];\n"
                "        x = parent[x];\n"
                "    }\n"
                "    x\n"
                "}\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let n: usize = it.next().unwrap().parse().unwrap();\n"
                "    let m: usize = it.next().unwrap().parse().unwrap();\n"
                "    let mut parent: Vec<usize> = (0..=n).collect();\n"
                "    let mut components = n as i64;\n"
                "    for _ in 0..m {\n"
                "        let a: usize = it.next().unwrap().parse().unwrap();\n"
                "        let b: usize = it.next().unwrap().parse().unwrap();\n"
                "        let ra = find(&mut parent, a);\n"
                "        let rb = find(&mut parent, b);\n"
                "        if ra != rb {\n"
                "            parent[ra] = rb;\n"
                "            components -= 1;\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", components);\n"
                "}\n"
            ),
        },
    },
    {
        "title": "Cycle Detection",
        "description": (
            "Read n, m and the m edges of an undirected graph and print yes when the graph contains a "
            "cycle, or no when it is a forest. While adding edges with union-find, an edge whose two "
            "endpoints already share a set is exactly the edge that closes a cycle."
        ),
        "hints": [
            "Only edges that join two different sets keep the graph acyclic.",
            "A graph with no edges is a forest, so the answer is no.",
        ],
        "inputs": [
            "3 2\n1 2\n2 3\n",
            "4 3\n1 2\n3 4\n2 3\n",
            "4 4\n1 2\n2 3\n3 4\n4 1\n",
            "5 0\n",
            "6 5\n1 2\n2 3\n3 1\n4 5\n5 6\n",
        ],
        "starter": {
            "python": "import sys\n\ndata = sys.stdin.read().split()\nn = int(data[0])\nm = int(data[1])\nparent = list(range(n + 1))\n# TODO: detect whether any edge closes a cycle\nprint(\"no\")\n",
            "java": "import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner sc = new Scanner(System.in);\n        int n = sc.nextInt();\n        int m = sc.nextInt();\n        int[] parent = new int[n + 1];\n        for (int i = 0; i <= n; i++) parent[i] = i;\n        // TODO: detect whether any edge closes a cycle\n        System.out.println(\"no\");\n    }\n}\n",
            "csharp": "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\nint n = int.Parse(tokens[0]);\nint m = int.Parse(tokens[1]);\nvar parent = Enumerable.Range(0, n + 1).ToArray();\n// TODO: detect whether any edge closes a cycle\nConsole.WriteLine(\"no\");\n",
            "cpp": "#include <iostream>\n#include <vector>\n#include <numeric>\n\nint main() {\n    int n, m;\n    std::cin >> n >> m;\n    std::vector<int> parent(n + 1);\n    std::iota(parent.begin(), parent.end(), 0);\n    // TODO: detect whether any edge closes a cycle\n    std::cout << \"no\" << std::endl;\n    return 0;\n}\n",
            "rust": "use std::io::{self, Read};\n\nfn main() {\n    let mut input = String::new();\n    io::stdin().read_to_string(&mut input).unwrap();\n    let mut it = input.split_whitespace();\n    let n: usize = it.next().unwrap().parse().unwrap();\n    let m: usize = it.next().unwrap().parse().unwrap();\n    let mut parent: Vec<usize> = (0..=n).collect();\n    // TODO: detect whether any edge closes a cycle\n    println!(\"no\");\n}\n",
        },
        "reference": {
            "python": (
                "import sys\n\n"
                "data = sys.stdin.read().split()\n"
                "n = int(data[0])\n"
                "m = int(data[1])\n"
                "parent = list(range(n + 1))\n\n"
                "def find(x):\n"
                "    while parent[x] != x:\n"
                "        parent[x] = parent[parent[x]]\n"
                "        x = parent[x]\n"
                "    return x\n\n"
                "cycle = False\n"
                "i = 2\n"
                "for _ in range(m):\n"
                "    a = find(int(data[i]))\n"
                "    b = find(int(data[i + 1]))\n"
                "    i += 2\n"
                "    if a == b:\n"
                "        cycle = True\n"
                "    else:\n"
                "        parent[a] = b\n"
                "print(\"yes\" if cycle else \"no\")\n"
            ),
            "java": (
                "import java.util.*;\n\n"
                "public class Main {\n"
                "    static int[] parent;\n\n"
                "    static int find(int x) {\n"
                "        while (parent[x] != x) {\n"
                "            parent[x] = parent[parent[x]];\n"
                "            x = parent[x];\n"
                "        }\n"
                "        return x;\n"
                "    }\n\n"
                "    public static void main(String[] args) {\n"
                "        Scanner sc = new Scanner(System.in);\n"
                "        int n = sc.nextInt();\n"
                "        int m = sc.nextInt();\n"
                "        parent = new int[n + 1];\n"
                "        for (int i = 0; i <= n; i++) parent[i] = i;\n"
                "        boolean cycle = false;\n"
                "        for (int e = 0; e < m; e++) {\n"
                "            int a = find(sc.nextInt());\n"
                "            int b = find(sc.nextInt());\n"
                "            if (a == b) cycle = true;\n"
                "            else parent[a] = b;\n"
                "        }\n"
                "        System.out.println(cycle ? \"yes\" : \"no\");\n"
                "    }\n"
                "}\n"
            ),
            "csharp": (
                "var tokens = Console.In.ReadToEnd().Split((char[])null!, StringSplitOptions.RemoveEmptyEntries);\n"
                "int n = int.Parse(tokens[0]);\n"
                "int m = int.Parse(tokens[1]);\n"
                "var parent = Enumerable.Range(0, n + 1).ToArray();\n\n"
                "int Find(int x)\n"
                "{\n"
                "    while (parent[x] != x)\n"
                "    {\n"
                "        parent[x] = parent[parent[x]];\n"
                "        x = parent[x];\n"
                "    }\n"
                "    return x;\n"
                "}\n\n"
                "bool cycle = false;\n"
                "int i = 2;\n"
                "for (int edge = 0; edge < m; edge++)\n"
                "{\n"
                "    int a = Find(int.Parse(tokens[i++]));\n"
                "    int b = Find(int.Parse(tokens[i++]));\n"
                "    if (a == b) cycle = true;\n"
                "    else parent[a] = b;\n"
                "}\n"
                "Console.WriteLine(cycle ? \"yes\" : \"no\");\n"
            ),
            "cpp": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <numeric>\n\n"
                "std::vector<int> parent;\n\n"
                "int find(int x) {\n"
                "    while (parent[x] != x) {\n"
                "        parent[x] = parent[parent[x]];\n"
                "        x = parent[x];\n"
                "    }\n"
                "    return x;\n"
                "}\n\n"
                "int main() {\n"
                "    int n, m;\n"
                "    std::cin >> n >> m;\n"
                "    parent.resize(n + 1);\n"
                "    std::iota(parent.begin(), parent.end(), 0);\n"
                "    bool cycle = false;\n"
                "    for (int e = 0; e < m; e++) {\n"
                "        int a, b;\n"
                "        std::cin >> a >> b;\n"
                "        int ra = find(a), rb = find(b);\n"
                "        if (ra == rb) cycle = true;\n"
                "        else parent[ra] = rb;\n"
                "    }\n"
                "    std::cout << (cycle ? \"yes\" : \"no\") << std::endl;\n"
                "    return 0;\n"
                "}\n"
            ),
            "rust": (
                "use std::io::{self, Read};\n\n"
                "fn find(parent: &mut Vec<usize>, mut x: usize) -> usize {\n"
                "    while parent[x] != x {\n"
                "        parent[x] = parent[parent[x]];\n"
                "        x = parent[x];\n"
                "    }\n"
                "    x\n"
                "}\n\n"
                "fn main() {\n"
                "    let mut input = String::new();\n"
                "    io::stdin().read_to_string(&mut input).unwrap();\n"
                "    let mut it = input.split_whitespace();\n"
                "    let n: usize = it.next().unwrap().parse().unwrap();\n"
                "    let m: usize = it.next().unwrap().parse().unwrap();\n"
                "    let mut parent: Vec<usize> = (0..=n).collect();\n"
                "    let mut cycle = false;\n"
                "    for _ in 0..m {\n"
                "        let a: usize = it.next().unwrap().parse().unwrap();\n"
                "        let b: usize = it.next().unwrap().parse().unwrap();\n"
                "        let ra = find(&mut parent, a);\n"
                "        let rb = find(&mut parent, b);\n"
                "        if ra == rb {\n"
                "            cycle = true;\n"
                "        } else {\n"
                "            parent[ra] = rb;\n"
                "        }\n"
                "    }\n"
                "    println!(\"{}\", if cycle { \"yes\" } else { \"no\" });\n"
                "}\n"
            ),
        },
    },
]

MODULE = {
    "key": "graphs",
    "title": "Graphs",
    "description": (
        "Vertices joined by edges, with or without direction. Degree counting, connected "
        "components and cycle detection are the three questions every graph tool starts from."
    ),
    "theory": THEORY,
    "problems": PROBLEMS,
}
