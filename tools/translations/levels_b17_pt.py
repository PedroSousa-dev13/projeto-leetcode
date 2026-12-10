"""Traducoes do nivel 17 (grafos) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 17: meta ----
    "Graphs": "Grafos",
    "Vertices joined by edges, with or without direction. Degree counting, connected components and cycle detection are the three questions every graph tool starts from.":
        "Vértices ligados por arestas, com ou sem direção. Contar graus, componentes ligadas e detetar ciclos são as três perguntas de onde parte toda a ferramenta de grafos.",
    "Vertex Degrees": "Graus dos Vértices",
    "Read n, then m, then m pairs of vertices describing an undirected graph with vertices numbered from 1 to n. Print the degree of every vertex, in order from 1 to n, separated by single spaces. Each edge adds one to both of its endpoints.":
        "Lê n, depois m e depois m pares de vértices que descrevem um grafo não dirigido com vértices numerados de 1 a n. Imprime o grau de cada vértice, pela ordem de 1 a n, separados por um só espaço. Cada aresta soma um aos dois extremos.",
    "An undirected edge touches two vertices, so increment both counters.":
        "Uma aresta não dirigida toca em dois vértices, por isso incrementa os dois contadores.",
    "A graph with no edges still has n vertices, all with degree zero.":
        "Um grafo sem arestas tem na mesma n vértices, todos com grau zero.",
    "Connected Components": "Componentes Ligadas",
    "Read n, m and the m edges of an undirected graph, then print how many connected components it has. Union-find is the shortest route: start with n separate sets and merge the endpoints of every edge, decreasing the count each time two different sets join.":
        "Lê n, m e as m arestas de um grafo não dirigido e imprime quantas componentes ligadas tem. O union-find é o caminho mais curto: começa com n conjuntos separados e junta os extremos de cada aresta, diminuindo a contagem sempre que dois conjuntos diferentes se juntam.",
    "Begin with the answer equal to n, one component per vertex.":
        "Começa com a resposta igual a n, uma componente por vértice.",
    "An edge only reduces the count when its endpoints were in different sets.":
        "Uma aresta só reduz a contagem quando os seus extremos estavam em conjuntos diferentes.",
    "Cycle Detection": "Deteção de Ciclos",
    "Read n, m and the m edges of an undirected graph and print yes when the graph contains a cycle, or no when it is a forest. While adding edges with union-find, an edge whose two endpoints already share a set is exactly the edge that closes a cycle.":
        "Lê n, m e as m arestas de um grafo não dirigido e imprime yes quando o grafo tem um ciclo, ou no quando é uma floresta. Ao acrescentar arestas com union-find, uma aresta cujos extremos já partilham um conjunto é exatamente a que fecha um ciclo.",
    "Only edges that join two different sets keep the graph acyclic.":
        "Só as arestas que juntam dois conjuntos diferentes mantêm o grafo acíclico.",
    "A graph with no edges is a forest, so the answer is no.":
        "Um grafo sem arestas é uma floresta, por isso a resposta é no.",

    # ---- conceitos ----
    "What is a vertex in a graph?": "O que é um vértice num grafo?",
    "One of the objects the graph is about": "Um dos objetos de que o grafo trata",
    "A connection between two objects": "Uma ligação entre dois objetos",
    "The weight of a connection": "O peso de uma ligação",
    "The number of edges": "O número de arestas",
    "Vertices are the entities; edges are the relationships between them.":
        "Os vértices são as entidades; as arestas são as relações entre elas.",
    "What is an edge in a graph?": "O que é uma aresta num grafo?",
    "A vertex with no neighbours": "Um vértice sem vizinhos",
    "A connection between two vertices": "Uma ligação entre dois vértices",
    "The size of the graph": "O tamanho do grafo",
    "A cycle of length one": "Um ciclo de comprimento um",
    "An edge records that two vertices are related, and it may carry a weight.":
        "Uma aresta regista que dois vértices estão relacionados, e pode ter um peso.",
    "What is the degree of a vertex in an undirected graph?":
        "O que é o grau de um vértice num grafo não dirigido?",
    "How many vertices the graph has": "Quantos vértices o grafo tem",
    "Its distance from vertex one": "A sua distância ao vértice um",
    "How many edges touch it": "Quantas arestas lhe tocam",
    "How many cycles it belongs to": "A quantos ciclos pertence",
    "Every incident edge adds one to the degree, and a self-loop adds two.":
        "Cada aresta incidente soma um ao grau, e um laço soma dois.",
    "What is a path in a graph?": "O que é um caminho num grafo?",
    "Any set of vertices": "Qualquer conjunto de vértices",
    "A cycle with a repeated vertex": "Um ciclo com um vértice repetido",
    "A single edge": "Uma só aresta",
    "A sequence of vertices where each consecutive pair is joined by an edge":
        "Uma sequência de vértices em que cada par consecutivo está ligado por uma aresta",
    "A path walks from one vertex to another without jumping between unconnected vertices.":
        "Um caminho vai de um vértice a outro sem saltar entre vértices não ligados.",
    "When is a graph connected?": "Quando é um grafo ligado?",
    "When every vertex can be reached from every other vertex":
        "Quando se pode chegar de qualquer vértice a qualquer outro",
    "When every vertex has the same degree": "Quando todos os vértices têm o mesmo grau",
    "When it has no cycles": "Quando não tem ciclos",
    "When it has more edges than vertices": "Quando tem mais arestas do que vértices",
    "Connectivity is about reachability, not about how many edges exist.":
        "A ligação é sobre alcançabilidade, não sobre quantas arestas existem.",
    "What is a cycle?": "O que é um ciclo?",
    "Any closed shape drawn on screen": "Qualquer forma fechada desenhada no ecrã",
    "A path that starts and ends at the same vertex without repeating edges":
        "Um caminho que começa e acaba no mesmo vértice sem repetir arestas",
    "Two edges with the same weight": "Duas arestas com o mesmo peso",
    "A vertex with degree two": "Um vértice com grau dois",
    "Returning to the start closes the walk, which is what makes it a cycle.":
        "Voltar ao início fecha o percurso, e é isso que o torna um ciclo.",
    "Which representation answers whether two vertices are adjacent in O(1)?":
        "Que representação responde se dois vértices são adjacentes em O(1)?",
    "An adjacency list": "Uma lista de adjacência",
    "An edge list": "Uma lista de arestas",
    "An adjacency matrix": "Uma matriz de adjacência",
    "A union-find structure": "Uma estrutura union-find",
    "The matrix stores a cell per pair, so the answer is a single lookup at the cost of O(n^2) space.":
        "A matriz guarda uma célula por par, por isso a resposta é uma só consulta ao custo de O(n^2) de espaço.",
    "When is an adjacency list a better choice than a matrix?":
        "Quando é uma lista de adjacência melhor do que uma matriz?",
    "When the graph is complete": "Quando o grafo é completo",
    "When every vertex has degree n-1": "Quando todos os vértices têm grau n-1",
    "When lookups must be O(1)": "Quando as consultas têm de ser O(1)",
    "When the graph is sparse": "Quando o grafo é esparso",
    "A list stores only the edges that exist, so a sparse graph costs O(n+m) instead of O(n^2).":
        "Uma lista guarda só as arestas que existem, por isso um grafo esparso custa O(n+m) em vez de O(n^2).",
    "What does a directed graph add over an undirected one?":
        "O que acrescenta um grafo dirigido a um não dirigido?",
    "Edges have a direction, so adjacency is not symmetric":
        "As arestas têm direção, por isso a adjacência não é simétrica",
    "Edges carry weights": "As arestas têm pesos",
    "Vertices carry labels": "Os vértices têm rótulos",
    "Cycles become impossible": "Os ciclos tornam-se impossíveis",
    "Going from a to b does not imply going from b to a, which is why in-degree and out-degree differ.":
        "Ir de a para b não implica ir de b para a, e é por isso que o grau de entrada e o de saída diferem.",
    "What is the in-degree of a vertex in a directed graph?":
        "O que é o grau de entrada de um vértice num grafo dirigido?",
    "The number of edges leaving it": "O número de arestas que saem dele",
    "The number of edges arriving at it": "O número de arestas que chegam a ele",
    "Its total degree divided by two": "O seu grau total dividido por dois",
    "The number of vertices it can reach": "O número de vértices que consegue alcançar",
    "In-degree counts arrivals; out-degree counts departures.":
        "O grau de entrada conta chegadas; o de saída conta partidas.",
    "What is a topological order?": "O que é uma ordem topológica?",
    "The order vertices were inserted": "A ordem em que os vértices foram inseridos",
    "The order of increasing degree": "A ordem de grau crescente",
    "A linear order where every edge points forward": "Uma ordem linear em que cada aresta aponta para a frente",
    "Any order of the vertices": "Qualquer ordem dos vértices",
    "It exists only for directed acyclic graphs, and it is what build systems rely on.":
        "Só existe para grafos dirigidos acíclicos, e é nela que os sistemas de build se apoiam.",
    "Which structure detects a cycle in an undirected graph while adding edges?":
        "Que estrutura deteta um ciclo num grafo não dirigido ao acrescentar arestas?",
    "A hash set of vertices": "Um conjunto de hash de vértices",
    "A sorted list of edges": "Uma lista ordenada de arestas",
    "Union-find": "Union-find",
    "An edge whose two endpoints already share a set closes a cycle.":
        "Uma aresta cujos dois extremos já partilham um conjunto fecha um ciclo.",
    "What does union-find support efficiently?":
        "O que suporta o union-find com eficiência?",
    "Merging sets and asking which set an element belongs to":
        "Juntar conjuntos e perguntar a que conjunto pertence um elemento",
    "Sorting vertices by degree": "Ordenar vértices por grau",
    "Finding the shortest path": "Encontrar o caminho mais curto",
    "Storing edge weights": "Guardar pesos de arestas",
    "Path compression and union by rank keep both operations almost constant.":
        "A compressão de caminho e a união por rank mantêm as duas operações quase constantes.",
    "How many edges does a connected undirected graph need at minimum to have no cycle?":
        "Quantas arestas precisa no mínimo um grafo não dirigido ligado para não ter ciclo?",
    "Fewer than n-1 leaves it disconnected, and n-1 with no cycle is exactly a tree.":
        "Menos de n-1 deixa-o desligado, e n-1 sem ciclo é exatamente uma árvore.",
    "What is a spanning tree?": "O que é uma árvore de expansão?",
    "A tree that contains every possible edge": "Uma árvore que contém todas as arestas possíveis",
    "The shortest path between two vertices": "O caminho mais curto entre dois vértices",
    "A subset of edges that connects every vertex without cycles":
        "Um subconjunto de arestas que liga todos os vértices sem ciclos",
    "A cycle that visits every vertex": "Um ciclo que visita todos os vértices",
    "It keeps the graph connected using the smallest possible set of edges.":
        "Mantém o grafo ligado com o menor conjunto de arestas possível.",
    "Which algorithm finds shortest paths from one source in a graph without weights?":
        "Que algoritmo encontra os caminhos mais curtos a partir de uma origem num grafo sem pesos?",
    "Visiting in order of distance makes the first arrival the shortest one.":
        "Visitar por ordem de distância faz da primeira chegada a mais curta.",
    "Why does Dijkstra need non-negative weights?":
        "Porque é que o Dijkstra precisa de pesos não negativos?",
    "A negative edge could make a longer path cheaper after it was already settled":
        "Uma aresta negativa podia tornar um caminho mais longo mais barato depois de já estar decidido",
    "It cannot store negative numbers": "Não consegue guardar números negativos",
    "It sorts edges by weight": "Ordena as arestas por peso",
    "It uses a stack": "Usa uma pilha",
    "The algorithm finalises a vertex when it is popped, which is only safe if no later detour can undercut it.":
        "O algoritmo fixa um vértice quando o retira, o que só é seguro se nenhum desvio posterior o puder baixar.",
    "What does a self-loop contribute to the degree of its vertex?":
        "O que contribui um laço para o grau do seu vértice?",
    "Two, because it counts as both ends": "Dois, porque conta como os dois extremos",
    "The edge leaves and arrives at the same vertex, so both ends touch it.":
        "A aresta sai e chega ao mesmo vértice, por isso os dois extremos lhe tocam.",
    "What is a bipartite graph?": "O que é um grafo bipartido?",
    "One with exactly two cycles": "Um com exatamente dois ciclos",
    "One with two connected components": "Um com duas componentes ligadas",
    "One whose vertices split into two groups with edges only between groups":
        "Um cujos vértices se dividem em dois grupos com arestas só entre grupos",
    "One where every vertex has degree two": "Um em que todos os vértices têm grau dois",
    "Two-colouring succeeds exactly when no odd cycle exists.":
        "A coloração com duas cores resulta exatamente quando não existe ciclo ímpar.",
    "What is the space cost of an adjacency list for a graph with n vertices and m edges?":
        "Qual é o custo de espaço de uma lista de adjacência para um grafo com n vértices e m arestas?",
    "O(m^2)": "O(m^2)",
    "O(n+m)": "O(n+m)",
    "One entry per vertex plus two entries per undirected edge, so it follows the size of the data.":
        "Uma entrada por vértice mais duas por aresta não dirigida, por isso segue o tamanho dos dados.",
    "What is the space cost of an adjacency matrix?":
        "Qual é o custo de espaço de uma matriz de adjacência?",
    "O(m)": "O(m)",
    "Every pair of vertices gets a cell whether or not an edge exists.":
        "Cada par de vértices tem uma célula, exista ou não aresta.",
    "What is the cost of breadth-first search on a graph with n vertices and m edges?":
        "Qual é o custo da pesquisa em largura num grafo com n vértices e m arestas?",
    "O(m log n)": "O(m log n)",
    "Each vertex is queued once and each edge is examined at most twice.":
        "Cada vértice entra na fila uma vez e cada aresta é examinada no máximo duas vezes.",
    "What is a strongly connected component?":
        "O que é uma componente fortemente ligada?",
    "A component with no edges": "Uma componente sem arestas",
    "A component with a single vertex": "Uma componente com um só vértice",
    "A maximal set of vertices where each can reach every other":
        "Um conjunto máximo de vértices em que cada um alcança todos os outros",
    "A set of vertices with the same degree": "Um conjunto de vértices com o mesmo grau",
    "Reachability has to work in both directions, not just from one starting point.":
        "A alcançabilidade tem de funcionar nos dois sentidos, não só a partir de um ponto.",
    "What is a DAG?": "O que é um DAG?",
    "A graph where every vertex has degree two": "Um grafo em que todos os vértices têm grau dois",
    "An undirected graph that is connected": "Um grafo não dirigido que é ligado",
    "A graph with exactly one cycle": "Um grafo com exatamente um ciclo",
    "A directed graph with no cycles": "Um grafo dirigido sem ciclos",
    "The absence of cycles is what allows a topological order to exist.":
        "A ausência de ciclos é o que permite existir uma ordem topológica.",
    "Why is a graph with n vertices and more than n-1 edges guaranteed to have a cycle?":
        "Porque é que um grafo com n vértices e mais de n-1 arestas tem garantidamente um ciclo?",
    "A cycle-free connected graph can only afford n-1 edges":
        "Um grafo ligado sem ciclos só pode ter n-1 arestas",
    "Extra edges must be parallel": "As arestas a mais têm de ser paralelas",
    "Vertices run out of labels": "Os vértices ficam sem rótulos",
    "The degree sum would be too small": "A soma dos graus seria demasiado pequena",
    "Starting from a spanning tree, any further edge must connect two vertices already joined.":
        "Partindo de uma árvore de expansão, qualquer aresta a mais tem de ligar dois vértices já ligados.",
    "What does it mean for a graph to be dense?":
        "O que significa um grafo ser denso?",
    "It has no isolated vertices": "Não tem vértices isolados",
    "It has close to the maximum possible number of edges":
        "Tem perto do número máximo possível de arestas",
    "Every vertex has the same degree": "Todos os vértices têm o mesmo grau",
    "It contains many cycles": "Contém muitos ciclos",
    "Density compares the edge count with the n(n-1)/2 an undirected graph could hold.":
        "A densidade compara o número de arestas com as n(n-1)/2 que um grafo não dirigido podia ter.",
    "How can a vertex with no edges be described?":
        "Como se descreve um vértice sem arestas?",
    "It is a cycle of length zero": "É um ciclo de comprimento zero",
    "It has degree one": "Tem grau um",
    "It is isolated and forms its own component": "Está isolado e forma a sua própria componente",
    "It cannot exist in a graph": "Não pode existir num grafo",
    "Nothing connects it, so it is reachable from nothing else.":
        "Nada o liga, por isso não é alcançável a partir de mais nada.",
    "What does a weighted edge represent?":
        "O que representa uma aresta com peso?",
    "A second connection between the same vertices": "Uma segunda ligação entre os mesmos vértices",
    "The number of times the edge is used": "O número de vezes que a aresta é usada",
    "The degree of the vertex": "O grau do vértice",
    "A cost, distance or capacity attached to the connection":
        "Um custo, distância ou capacidade associado à ligação",
    "The weight turns a structural question into an optimisation question.":
        "O peso transforma uma pergunta estrutural numa pergunta de otimização.",
    "Which traversal naturally detects whether a graph is bipartite?":
        "Que travessia deteta naturalmente se um grafo é bipartido?",
    "Breadth-first search that colours each level alternately":
        "Pesquisa em largura que colore cada nível alternadamente",
    "Depth-first search without colours": "Pesquisa em profundidade sem cores",
    "Topological sort": "Ordenação topológica",
    "Neighbours must receive the opposite colour, and a conflict means an odd cycle exists.":
        "Os vizinhos têm de receber a cor oposta, e um conflito significa que existe um ciclo ímpar.",
    "What does it mean that two vertices are in different connected components?":
        "O que significa que dois vértices estão em componentes ligadas diferentes?",
    "They have different degrees": "Têm graus diferentes",
    "No path joins them": "Nenhum caminho os liga",
    "They are both isolated": "Ambos estão isolados",
    "They belong to different graphs": "Pertencem a grafos diferentes",
    "Components are the groups that can reach each other, so different components cannot.":
        "As componentes são os grupos que se alcançam entre si, por isso componentes diferentes não se alcançam.",
}
