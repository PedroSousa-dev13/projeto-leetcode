"""Traducoes do nivel 19 (BFS e DFS) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 19: meta ----
    "BFS and DFS": "BFS e DFS",
    "Two orders of exploration decide everything else: breadth-first grows in layers and finds shortest paths, depth-first dives and remembers the way back.":
        "Duas ordens de exploração decidem tudo o resto: a pesquisa em largura cresce em camadas e encontra caminhos curtos; a profundidade mergulha e lembra o caminho de volta.",
    "Grid Distance": "Distância na Grelha",
    "Read rows, columns, then the grid as rows*columns numbers where 0 is walkable and 1 is a wall, then two cell coordinates: the start and the target, both zero-based. Print the number of moves needed to go from start to target, moving up, down, left or right, or -1 when no path exists. Every move costs the same, so breadth-first search gives the shortest distance.":
        "Lê linhas, colunas, depois a grelha como linhas*colunas números em que 0 é caminho e 1 é parede, e depois duas coordenadas de célula: o início e o alvo, ambas a começar em 0. Imprime o número de movimentos do início ao alvo, a subir, descer, à esquerda ou à direita, ou -1 quando não há caminho. Cada movimento custa o mesmo, por isso a pesquisa em largura dá a distância mais curta.",
    "Seed the queue with the start and store the distance of each cell as you discover it.":
        "Põe o início na fila e guarda a distância de cada célula à medida que a descobres.",
    "A cell is discovered once; revisiting it can never improve the distance.":
        "Uma célula é descoberta uma vez; revisitá-la nunca melhora a distância.",
    "Islands": "Ilhas",
    "Read rows, columns and a grid of 0 and 1, then print how many islands of 1 it contains. Two cells belong to the same island when they are adjacent horizontally or vertically, never diagonally. Every time an unvisited 1 is found, flood fill it and count one island.":
        "Lê linhas, colunas e uma grelha de 0 e 1 e imprime quantas ilhas de 1 contém. Duas células pertencem à mesma ilha quando são adjacentes na horizontal ou na vertical, nunca na diagonal. Sempre que encontras um 1 não visitado, preenche-o e conta uma ilha.",
    "A flood fill is a traversal that only moves into cells holding a 1.":
        "Um preenchimento é uma travessia que só avança para células com 1.",
    "Mark cells as soon as they are queued so they are not counted twice.":
        "Marca as células logo que entram na fila para não serem contadas duas vezes.",
    "DFS Order": "Ordem da DFS",
    "Read n, m, then m directed edges of a graph with vertices numbered from 1 to n, and finally a starting vertex. Print the depth-first preorder from that vertex, visiting neighbours in ascending order, separated by single spaces. Push neighbours in reverse order onto a stack so the smallest one is explored first.":
        "Lê n, m, depois m arestas dirigidas de um grafo com vértices numerados de 1 a n e por fim um vértice de partida. Imprime a pré-ordem em profundidade a partir desse vértice, visitando os vizinhos por ordem crescente, separados por um só espaço. Empilha os vizinhos pela ordem inversa para o menor ser explorado primeiro.",
    "Sort each adjacency list before pushing, then push in reverse so the smallest pops first.":
        "Ordena cada lista de adjacência antes de empilhar e empilha pela ordem inversa para o menor sair primeiro.",
    "Mark a vertex as visited when it is popped, and skip it if it was already visited.":
        "Marca um vértice como visitado quando sai da pilha e salta-o se já foi visitado.",

    # ---- conceitos ----
    "Which data structure drives a breadth-first search?":
        "Que estrutura de dados move uma pesquisa em largura?",
    "BFS releases vertices in the order they were discovered, which is first-in, first-out.":
        "A BFS liberta os vértices pela ordem em que foram descobertos, que é primeiro a entrar, primeiro a sair.",
    "Which data structure drives an iterative depth-first search?":
        "Que estrutura de dados move uma pesquisa em profundidade iterativa?",
    "DFS must resume from the most recently discovered vertex, which is the top of a stack.":
        "A DFS tem de retomar no vértice descoberto mais recentemente, que é o topo de uma pilha.",
    "What does BFS compute on an unweighted graph?":
        "O que calcula a BFS num grafo sem pesos?",
    "The shortest path by weight": "O caminho mais curto por peso",
    "The minimum spanning tree": "A árvore de expansão mínima",
    "The shortest path in number of edges from the start":
        "O caminho mais curto em número de arestas desde o início",
    "The number of cycles": "O número de ciclos",
    "Visiting by distance means the first arrival at a vertex uses the fewest edges.":
        "Visitar por distância faz com que a primeira chegada a um vértice use o menor número de arestas.",
    "Why must a traversal mark vertices as visited?":
        "Porque é que uma travessia tem de marcar os vértices como visitados?",
    "To sort the vertices": "Para ordenar os vértices",
    "To save memory": "Para poupar memória",
    "To avoid using a queue": "Para evitar usar uma fila",
    "Without it, cycles make the search loop forever":
        "Sem isso, os ciclos fazem a pesquisa repetir para sempre",
    "A cycle would return to an already discovered vertex and repeat the same work.":
        "Um ciclo voltaria a um vértice já descoberto e repetiria o mesmo trabalho.",
    "What is the cost of BFS on a graph with n vertices and m edges?":
        "Qual é o custo da BFS num grafo com n vértices e m arestas?",
    "Each vertex is queued once and each edge is examined a constant number of times.":
        "Cada vértice entra na fila uma vez e cada aresta é examinada um número constante de vezes.",
    "What is the cost of DFS on a graph with n vertices and m edges?":
        "Qual é o custo da DFS num grafo com n vértices e m arestas?",
    "The same argument as BFS holds: every vertex and every edge is touched a bounded number of times.":
        "Vale o mesmo argumento da BFS: cada vértice e cada aresta são tocados um número limitado de vezes.",
    "What is the main memory difference between BFS and DFS?":
        "Qual é a principal diferença de memória entre BFS e DFS?",
    "DFS needs more memory than BFS": "A DFS precisa de mais memória do que a BFS",
    "Both need O(n^2)": "Ambas precisam de O(n^2)",
    "BFS can hold a whole frontier, DFS holds a path":
        "A BFS pode guardar uma fronteira inteira; a DFS guarda um caminho",
    "Neither stores anything": "Nenhuma guarda nada",
    "The BFS queue grows with the width of the graph, while the DFS stack grows with its depth.":
        "A fila da BFS cresce com a largura do grafo; a pilha da DFS cresce com a profundidade.",
    "Which traversal finds the shortest path in a grid of equal-cost moves?":
        "Que travessia encontra o caminho mais curto numa grelha de movimentos de igual custo?",
    "Every move costs the same, so expanding by layers finds the shortest route first.":
        "Cada movimento custa o mesmo, por isso expandir por camadas encontra primeiro a rota mais curta.",
    "What is flood fill?": "O que é um preenchimento (flood fill)?",
    "A traversal that spreads through connected cells of the same kind":
        "Uma travessia que se espalha por células ligadas do mesmo tipo",
    "A sort of the grid": "Uma ordenação da grelha",
    "A search for the largest value": "Uma procura do maior valor",
    "A way to draw rectangles": "Uma forma de desenhar retângulos",
    "It is a BFS or DFS over a grid, marking cells as it reaches them.":
        "É uma BFS ou DFS sobre uma grelha, que marca as células à medida que chega a elas.",
    "How many connected components does a grid of ones and zeroes have if you count four-neighbour adjacency?":
        "Quantas componentes ligadas tem uma grelha de uns e zeros se contares a adjacência de quatro vizinhos?",
    "One per one in the grid": "Uma por cada um da grelha",
    "As many as the separate groups of adjacent ones":
        "Tantas quantos os grupos separados de uns adjacentes",
    "Always one": "Sempre uma",
    "Always zero": "Sempre zero",
    "Diagonal ones are not connected under four-neighbour adjacency, so each group counts once.":
        "Os uns na diagonal não estão ligados na adjacência de quatro vizinhos, por isso cada grupo conta uma vez.",
    "Why does DFS suit cycle detection in a directed graph?":
        "Porque é que a DFS serve para detetar ciclos num grafo dirigido?",
    "It sorts the edges": "Ordena as arestas",
    "It finds shortest paths": "Encontra caminhos curtos",
    "A back edge to a vertex still on the recursion path closes a cycle":
        "Uma aresta de retorno a um vértice ainda no caminho da recursão fecha um ciclo",
    "It never revisits a vertex": "Nunca revisita um vértice",
    "Only an edge pointing at an ancestor in the current path proves a cycle.":
        "Só uma aresta que aponta para um antecessor no caminho atual prova um ciclo.",
    "What is a topological sort produced by DFS?":
        "O que é uma ordenação topológica produzida pela DFS?",
    "The order in which vertices are discovered": "A ordem em que os vértices são descobertos",
    "The order of the queue": "A ordem da fila",
    "The reverse of the order in which vertices finish":
        "O inverso da ordem em que os vértices terminam",
    "A vertex finishes only after everything reachable from it, so reversing the finish order respects the edges.":
        "Um vértice só termina depois de tudo o que é alcançável a partir dele, por isso inverter a ordem de fim respeita as arestas.",
    "What does multi-source BFS compute?":
        "O que calcula a BFS com várias origens?",
    "The distance to the nearest source for every vertex":
        "A distância à origem mais próxima para cada vértice",
    "The distance to a single source": "A distância a uma só origem",
    "The number of sources": "O número de origens",
    "The longest path": "O caminho mais longo",
    "Seeding the queue with every source at once makes the search expand from all of them together.":
        "Pôr todas as origens na fila ao mesmo tempo faz a pesquisa expandir de todas juntas.",
    "What happens to a recursive DFS on a very deep graph?":
        "O que acontece a uma DFS recursiva num grafo muito profundo?",
    "It silently skips vertices": "Salta vértices em silêncio",
    "It can exhaust the call stack": "Pode esgotar a pilha de chamadas",
    "It becomes breadth-first": "Passa a ser em largura",
    "It uses less memory": "Usa menos memória",
    "Each level keeps a frame, so depth is limited by the stack size rather than by memory in general.":
        "Cada nível guarda um frame, por isso a profundidade é limitada pelo tamanho da pilha e não pela memória em geral.",
    "What is the difference between a visited set and a queue in BFS?":
        "Qual é a diferença entre o conjunto de visitados e a fila na BFS?",
    "They store the same thing": "Guardam a mesma coisa",
    "The set holds edges only": "O conjunto só guarda arestas",
    "The set remembers everything seen, the queue holds what is still pending":
        "O conjunto lembra tudo o que foi visto; a fila guarda o que ainda está pendente",
    "The queue stores distances": "A fila guarda distâncias",
    "A vertex enters the queue once and stays in the set forever, which is what prevents repeats.":
        "Um vértice entra na fila uma vez e fica no conjunto para sempre, e é isso que evita repetições.",
    "Which traversal would you use to list all files under a directory?":
        "Que travessia usarias para listar todos os ficheiros de uma pasta?",
    "Entering a directory fully before moving to its sibling is a depth-first walk.":
        "Entrar numa pasta toda antes de passar à irmã é um percurso em profundidade.",
    "What does it mean that BFS explores in layers?":
        "O que significa que a BFS explora em camadas?",
    "All vertices at distance d are visited before any at distance d+1":
        "Todos os vértices à distância d são visitados antes de qualquer um à distância d+1",
    "It sorts the vertices by value": "Ordena os vértices por valor",
    "It visits random vertices": "Visita vértices ao acaso",
    "It revisits the start": "Revisita o início",
    "The queue keeps the current layer ahead of the next one, which is why distances come out ordered.":
        "A fila mantém a camada atual à frente da seguinte, e é por isso que as distâncias saem ordenadas.",
    "What is a frontier in a traversal?":
        "O que é uma fronteira numa travessia?",
    "The start vertex only": "Só o vértice de partida",
    "The set of discovered vertices whose neighbours are not all processed":
        "O conjunto de vértices descobertos cujos vizinhos ainda não foram todos processados",
    "The visited set": "O conjunto de visitados",
    "The frontier is what the queue or stack is currently holding.":
        "A fronteira é o que a fila ou a pilha tem neste momento.",
    "When is BFS a poor choice?": "Quando é a BFS uma má escolha?",
    "When edges have equal cost": "Quando as arestas têm igual custo",
    "When the shortest path matters": "Quando o caminho mais curto importa",
    "When the graph is very wide and memory is limited":
        "Quando o grafo é muito largo e a memória é limitada",
    "When the graph is a tree": "Quando o grafo é uma árvore",
    "A wide frontier can hold a large fraction of the graph at once.":
        "Uma fronteira larga pode guardar uma grande parte do grafo de uma vez.",
    "What does a DFS preorder record?":
        "O que regista uma pré-ordem da DFS?",
    "Each vertex when it finishes": "Cada vértice quando termina",
    "Only the leaves": "Só as folhas",
    "Only the start": "Só o início",
    "Each vertex at the moment it is first visited": "Cada vértice no momento em que é visitado pela primeira vez",
    "Preorder is the discovery order, which is why it is used to serialise and rebuild structures.":
        "A pré-ordem é a ordem de descoberta, e é por isso que serve para serializar e reconstruir estruturas.",
    "How does DFS detect a cycle in an undirected graph?":
        "Como deteta a DFS um ciclo num grafo não dirigido?",
    "It finds an already visited neighbour that is not the parent":
        "Encontra um vizinho já visitado que não é o pai",
    "It counts the edges": "Conta as arestas",
    "It sorts the adjacency lists": "Ordena as listas de adjacência",
    "It uses a queue": "Usa uma fila",
    "In an undirected graph every edge returns to its parent, so any other visited neighbour closes a cycle.":
        "Num grafo não dirigido cada aresta volta ao pai, por isso qualquer outro vizinho visitado fecha um ciclo.",
    "What does BFS return when the target is unreachable?":
        "O que devolve a BFS quando o alvo é inalcançável?",
    "Zero": "Zero",
    "No path, usually reported as -1 or infinity": "Nenhum caminho, normalmente indicado como -1 ou infinito",
    "The number of vertices": "O número de vértices",
    "The start again": "O início outra vez",
    "The search exhausts the reachable component and never touches the target.":
        "A pesquisa esgota a componente alcançável e nunca toca no alvo.",
    "Why does a grid traversal need bounds checks?":
        "Porque é que uma travessia de grelha precisa de verificar os limites?",
    "Grids are always square": "As grelhas são sempre quadradas",
    "Cells are stored unordered": "As células são guardadas sem ordem",
    "Neighbours outside the grid do not exist": "Os vizinhos fora da grelha não existem",
    "It avoids using a queue": "Evita usar uma fila",
    "Without the check the search would read cells that were never allocated.":
        "Sem a verificação a pesquisa leria células que nunca foram alocadas.",
    "What is the space cost of the visited set in a graph with n vertices?":
        "Qual é o custo de espaço do conjunto de visitados num grafo com n vértices?",
    "One flag per vertex is enough to remember whether it was reached.":
        "Um indicador por vértice basta para lembrar se foi alcançado.",
    "Which traversal is better for finding the nearest exit in a maze?":
        "Que travessia é melhor para encontrar a saída mais próxima num labirinto?",
    "The nearest exit is a shortest-path question, which is what BFS answers.":
        "A saída mais próxima é uma pergunta de caminho mais curto, que é o que a BFS responde.",
    "What happens if you use a stack instead of a queue in BFS code?":
        "O que acontece se usares uma pilha em vez de uma fila no código da BFS?",
    "It becomes faster": "Fica mais rápido",
    "The traversal becomes depth-first": "A travessia passa a ser em profundidade",
    "It stops working": "Deixa de funcionar",
    "It sorts the vertices": "Ordena os vértices",
    "The container decides the order of expansion, so swapping it changes the algorithm.":
        "O contentor decide a ordem de expansão, por isso trocá-lo muda o algoritmo.",
    "What does a DFS postorder record?":
        "O que regista uma pós-ordem da DFS?",
    "Each vertex when first seen": "Cada vértice quando é visto pela primeira vez",
    "Each vertex once its whole neighbourhood is finished":
        "Cada vértice quando toda a sua vizinhança termina",
    "Only the frontier": "Só a fronteira",
    "Postorder is what makes topological sorting and dependency resolution work.":
        "É a pós-ordem que faz funcionar a ordenação topológica e a resolução de dependências.",
    "Why is BFS used to test whether a graph is bipartite?":
        "Porque é que a BFS serve para testar se um grafo é bipartido?",
    "It finds the longest path": "Encontra o caminho mais longo",
    "It colours each layer alternately and checks for conflicts":
        "Colore cada camada alternadamente e verifica conflitos",
    "Neighbours must get the opposite colour, and a clash means an odd cycle.":
        "Os vizinhos têm de receber a cor oposta, e um choque significa um ciclo ímpar.",
    "What is the difference between a tree traversal and a graph traversal?":
        "Qual é a diferença entre uma travessia de árvore e uma de grafo?",
    "A graph needs a visited set, a tree does not": "Um grafo precisa de um conjunto de visitados; uma árvore não",
    "A tree needs a queue": "Uma árvore precisa de uma fila",
    "A graph has no root": "Um grafo não tem raiz",
    "A tree cannot be traversed iteratively": "Uma árvore não pode ser percorrida iterativamente",
    "Trees have no cycles and a unique path, so returning to a node is impossible.":
        "As árvores não têm ciclos e têm um caminho único, por isso voltar a um nó é impossível.",
    "What is the cost of a traversal that visits every cell of an r by c grid?":
        "Qual é o custo de uma travessia que visita todas as células de uma grelha r por c?",
    "O(r+c)": "O(r+c)",
    "O(r*c)": "O(r*c)",
    "O((r*c)^2)": "O((r*c)^2)",
    "Each cell is entered once and has a constant number of neighbours.":
        "Cada célula é visitada uma vez e tem um número constante de vizinhos.",
}
