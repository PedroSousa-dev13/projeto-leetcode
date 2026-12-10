"""Traducoes do nivel 16 (arvores) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 16: meta ----
    "Trees": "Árvores",
    "One root, no cycles, and every node reached by a single path. Height, leaves and the in-order walk are the three questions that make the shape of a tree visible.":
        "Uma raiz, sem ciclos, e cada nó alcançado por um único caminho. Altura, folhas e o percurso em ordem são as três perguntas que tornam visível a forma de uma árvore.",
    "Tree Height": "Altura da Árvore",
    "Read n followed by n values describing a binary tree in level order, where -1 marks a missing child. Print the height: the number of nodes on the longest path from the root down to a leaf. A single node has height 1. Build the tree once, then recurse into both children.":
        "Lê n e depois n valores que descrevem uma árvore binária por níveis, em que -1 marca um filho em falta. Imprime a altura: o número de nós no caminho mais longo da raiz até uma folha. Um só nó tem altura 1. Constrói a árvore uma vez e depois recorre nos dois filhos.",
    "Attach children in pairs as you walk the level-order values with a queue.":
        "Liga os filhos aos pares enquanto percorres os valores por níveis com uma fila.",
    "The height of a missing child is 0, so a leaf is 1 plus two zeros.":
        "A altura de um filho em falta é 0, por isso uma folha é 1 mais dois zeros.",
    "Count Leaves": "Contar Folhas",
    "Read the same level-order description of a binary tree, with -1 marking a missing child, and print how many leaves it has. A leaf is a node with no children at all, so both of its slots are missing.":
        "Lê a mesma descrição por níveis de uma árvore binária, com -1 a marcar um filho em falta, e imprime quantas folhas tem. Uma folha é um nó sem filhos, por isso os dois lugares estão em falta.",
    "Build the tree exactly as in Tree Height: a queue hands out the next free child slot.":
        "Constrói a árvore tal como em Altura da Árvore: uma fila entrega o próximo lugar livre de filho.",
    "A node counts as a leaf only when both child slots are empty.":
        "Um nó só conta como folha quando os dois lugares de filho estão vazios.",
    "In-order Traversal": "Percurso em Ordem",
    "Read the level-order description of a binary tree and print its in-order traversal: left subtree, then the node, then the right subtree, separated by single spaces. An explicit stack walks the tree without recursion: go left as far as possible, visit, then turn right.":
        "Lê a descrição por níveis de uma árvore binária e imprime o percurso em ordem: subárvore esquerda, depois o nó, depois a direita, separados por um só espaço. Uma pilha explícita percorre a árvore sem recursão: vai à esquerda o mais possível, visita e depois vira à direita.",
    "Push every node while descending left; when there is nothing left, pop and print.":
        "Empilha cada nó ao descer à esquerda; quando não houver mais, retira e imprime.",
    "After printing a node, continue from its right child.":
        "Depois de imprimir um nó, continua a partir do seu filho direito.",

    # ---- conceitos ----
    "What is the root of a tree?": "O que é a raiz de uma árvore?",
    "The single node that has no parent": "O único nó que não tem pai",
    "The node with the largest value": "O nó com o maior valor",
    "Any node with two children": "Qualquer nó com dois filhos",
    "The leftmost leaf": "A folha mais à esquerda",
    "Every other node descends from the root, which is why it is the entry point of the structure.":
        "Todos os outros nós descendem da raiz, e é por isso que ela é o ponto de entrada da estrutura.",
    "What is a leaf?": "O que é uma folha?",
    "A node with one child": "Um nó com um filho",
    "A node with no children": "Um nó sem filhos",
    "The root of the tree": "A raiz da árvore",
    "Any node at the last level": "Qualquer nó do último nível",
    "Leaves terminate the branches: nothing hangs below them.":
        "As folhas terminam os ramos: nada pende abaixo delas.",
    "What does the height of a tree measure?":
        "O que mede a altura de uma árvore?",
    "How many nodes the tree has": "Quantos nós a árvore tem",
    "How many leaves it has": "Quantas folhas tem",
    "The number of nodes on the longest path from root to leaf":
        "O número de nós no caminho mais longo da raiz até uma folha",
    "The widest level": "O nível mais largo",
    "Height follows one path down, so it counts levels rather than the whole population.":
        "A altura segue um caminho para baixo, por isso conta níveis e não a população toda.",
    "What does the depth of a node measure?":
        "O que mede a profundidade de um nó?",
    "The number of children it has": "O número de filhos que tem",
    "The number of nodes below it": "O número de nós abaixo dele",
    "Its value": "O seu valor",
    "The number of edges from the root to that node":
        "O número de arestas da raiz até esse nó",
    "Depth is measured upwards towards the root, and the root itself has depth zero.":
        "A profundidade mede-se para cima, até à raiz, e a própria raiz tem profundidade zero.",
    "In a binary tree, how many children can a node have?":
        "Numa árvore binária, quantos filhos pode ter um nó?",
    "At most two": "No máximo dois",
    "At most three": "No máximo três",
    "Any number": "Qualquer número",
    "Binary only limits the children to a left and a right slot; fewer is allowed.":
        "Binária só limita os filhos a um lugar à esquerda e outro à direita; menos é permitido.",
    "Which traversal visits left subtree, then node, then right subtree?":
        "Que percurso visita a subárvore esquerda, depois o nó e depois a direita?",
    "Pre-order": "Pré-ordem",
    "In-order": "Em ordem",
    "Post-order": "Pós-ordem",
    "Level-order": "Por níveis",
    "In-order puts the node between its subtrees, which is what makes it useful on search trees.":
        "O em ordem põe o nó entre as suas subárvores, e é isso que o torna útil em árvores de pesquisa.",
    "What does an in-order traversal of a binary search tree produce?":
        "O que produz um percurso em ordem de uma árvore binária de pesquisa?",
    "The values in insertion order": "Os valores pela ordem de inserção",
    "The values by level": "Os valores por nível",
    "The values in ascending order": "Os valores por ordem crescente",
    "The values in descending order": "Os valores por ordem decrescente",
    "The search-tree property puts smaller values left and larger right, so in-order reads them sorted.":
        "A propriedade da árvore de pesquisa põe os valores menores à esquerda e os maiores à direita, por isso o em ordem lê-os ordenados.",
    "Which traversal visits a node before its children?":
        "Que percurso visita um nó antes dos filhos?",
    "Pre-order is the natural order for copying a tree, because a parent is created before its children.":
        "O pré-ordem é a ordem natural para copiar uma árvore, porque o pai é criado antes dos filhos.",
    "Which traversal visits both subtrees before the node?":
        "Que percurso visita as duas subárvores antes do nó?",
    "Post-order is used to free or evaluate children before touching the parent.":
        "O pós-ordem usa-se para libertar ou avaliar os filhos antes de tocar no pai.",
    "How is a level-order traversal implemented?":
        "Como se implementa um percurso por níveis?",
    "With a stack": "Com uma pilha",
    "With a queue": "Com uma fila",
    "With a hash set": "Com um conjunto de hash",
    "With recursion only": "Só com recursão",
    "A queue releases nodes in the order they were discovered, which is exactly level by level.":
        "Uma fila liberta os nós pela ordem em que foram descobertos, que é exatamente nível a nível.",
    "What is the cost of visiting every node of a tree with n nodes?":
        "Qual é o custo de visitar todos os nós de uma árvore com n nós?",
    "Each node is entered once, so the work is proportional to the number of nodes.":
        "Cada nó é visitado uma vez, por isso o trabalho é proporcional ao número de nós.",
    "What is the cost of a lookup in a balanced binary search tree?":
        "Qual é o custo de uma procura numa árvore binária de pesquisa equilibrada?",
    "Each comparison discards roughly half of the remaining nodes, so the depth is logarithmic.":
        "Cada comparação descarta cerca de metade dos nós restantes, por isso a profundidade é logarítmica.",
    "What is the worst case for a lookup in an unbalanced binary search tree?":
        "Qual é o pior caso de uma procura numa árvore binária de pesquisa desequilibrada?",
    "O(n), when the tree degenerates into a chain":
        "O(n), quando a árvore degenera numa cadeia",
    "O(1), because it is a tree": "O(1), porque é uma árvore",
    "O(log n), always": "O(log n), sempre",
    "If every node has a single child, the structure behaves like a linked list.":
        "Se cada nó tiver um só filho, a estrutura comporta-se como uma lista ligada.",
    "What property defines a binary search tree?":
        "Que propriedade define uma árvore binária de pesquisa?",
    "Every node has two children": "Todos os nós têm dois filhos",
    "Left descendants are smaller and right descendants are larger than the node":
        "Os descendentes à esquerda são menores e os da direita maiores do que o nó",
    "All leaves are at the same level": "Todas as folhas estão no mesmo nível",
    "The root holds the smallest value": "A raiz guarda o menor valor",
    "That ordering is the invariant every search, insert and delete relies on.":
        "Essa ordem é o invariante em que todas as procuras, inserções e remoções se apoiam.",
    "What is a complete binary tree?": "O que é uma árvore binária completa?",
    "All leaves have the same depth": "Todas as folhas têm a mesma profundidade",
    "Every level is full except possibly the last, which fills from the left":
        "Todos os níveis estão cheios, exceto talvez o último, que enche da esquerda",
    "Every level is full": "Todos os níveis estão cheios",
    "Completeness is what allows an array to store the tree without gaps.":
        "É a completude que permite guardar a árvore num array sem falhas.",
    "How is a complete binary tree stored in an array?":
        "Como se guarda uma árvore binária completa num array?",
    "Children of index i sit at i+1 and i+2": "Os filhos do índice i ficam em i+1 e i+2",
    "Nodes are stored in sorted order": "Os nós são guardados por ordem",
    "It cannot be stored in an array": "Não pode ser guardada num array",
    "Children of index i sit at 2i+1 and 2i+2": "Os filhos do índice i ficam em 2i+1 e 2i+2",
    "That arithmetic is why heaps can live in a plain array with no pointers.":
        "É essa aritmética que deixa os heaps viver num array simples, sem ponteiros.",
    "What is a balanced tree?": "O que é uma árvore equilibrada?",
    "One whose left and right subtrees stay within a bounded height difference":
        "Uma em que as subárvores esquerda e direita mantêm uma diferença de altura limitada",
    "One with an equal number of nodes on each side":
        "Uma com o mesmo número de nós de cada lado",
    "One where every node has two children": "Uma em que todos os nós têm dois filhos",
    "One with an even number of nodes": "Uma com um número par de nós",
    "Balance keeps the height logarithmic, which is what preserves fast lookups.":
        "O equilíbrio mantém a altura logarítmica, e é isso que preserva as procuras rápidas.",
    "What is the parent of the node at index i in an array-backed heap?":
        "Qual é o pai do nó no índice i num heap guardado num array?",
    "Index i-1": "O índice i-1",
    "Index (i-1)/2": "O índice (i-1)/2",
    "Index 2i": "O índice 2i",
    "Index i/2+1": "O índice i/2+1",
    "The inverse of the children formula walks back up the tree.":
        "O inverso da fórmula dos filhos sobe de volta na árvore.",
    "What does a tree have that a graph may not?":
        "O que tem uma árvore que um grafo pode não ter?",
    "More than one edge": "Mais do que uma aresta",
    "Any number of nodes": "Qualquer número de nós",
    "A single root and no cycles": "Uma só raiz e nenhum ciclo",
    "Weighted edges": "Arestas com peso",
    "A tree is a connected acyclic graph with one distinguished entry point.":
        "Uma árvore é um grafo ligado e acíclico com um ponto de entrada distinto.",
    "How many edges does a tree with n nodes have?":
        "Quantas arestas tem uma árvore com n nós?",
    "Every node except the root is attached by exactly one edge.":
        "Todos os nós exceto a raiz estão ligados por exatamente uma aresta.",
    "Why does a recursive traversal use stack space?":
        "Porque é que um percurso recursivo usa espaço de pilha?",
    "Each pending subtree keeps a frame until it is finished":
        "Cada subárvore pendente mantém um frame até terminar",
    "It copies the tree first": "Copia a árvore primeiro",
    "Recursion always uses a queue": "A recursão usa sempre uma fila",
    "The compiler stores it on disk": "O compilador guarda-a no disco",
    "The call stack holds the way back, so its depth follows the height of the tree.":
        "A pilha de chamadas guarda o caminho de volta, por isso a sua profundidade segue a altura da árvore.",
    "What happens when you insert into a binary search tree?":
        "O que acontece quando inseres numa árvore binária de pesquisa?",
    "It always becomes the new root": "Passa sempre a ser a nova raiz",
    "The new value descends left or right until an empty slot is found":
        "O novo valor desce à esquerda ou à direita até encontrar um lugar vazio",
    "It is appended to the last level": "É acrescentado ao último nível",
    "The tree is rebuilt": "A árvore é reconstruída",
    "Insertion follows the same comparisons as search and stops at the first empty child.":
        "A inserção segue as mesmas comparações da procura e pára no primeiro filho vazio.",
    "What are the three cases when deleting a node with two children?":
        "Quais são os três casos ao apagar um nó com dois filhos?",
    "Delete both children as well": "Apagar também os dois filhos",
    "Move the whole subtree up one level": "Subir a subárvore toda um nível",
    "Replace its value with the successor or predecessor, then delete that node":
        "Substituir o valor pelo sucessor ou antecessor e depois apagar esse nó",
    "Deleting is impossible": "Apagar é impossível",
    "Copying the in-order successor keeps the ordering intact and reduces the problem to an easier case.":
        "Copiar o sucessor em ordem mantém a ordem intacta e reduz o problema a um caso mais fácil.",
    "Which node comes next in-order after a node with a right subtree?":
        "Que nó vem a seguir em ordem depois de um nó com subárvore direita?",
    "Its parent": "O seu pai",
    "Its left child": "O seu filho esquerdo",
    "The leftmost node of that right subtree": "O nó mais à esquerda dessa subárvore direita",
    "In-order visits the right subtree before returning upwards, and the leftmost node there is the smallest larger value.":
        "O em ordem visita a subárvore direita antes de subir, e o nó mais à esquerda é o menor valor maior.",
    "What is a full binary tree?": "O que é uma árvore binária cheia?",
    "Every node has either zero or two children": "Cada nó tem zero ou dois filhos",
    "All leaves are at the same depth": "Todas as folhas estão à mesma profundidade",
    "Full describes the children count, not the shape of the levels.":
        "Cheia descreve a contagem de filhos, não a forma dos níveis.",
    "Why is a tree a good structure for a file system?":
        "Porque é que a árvore é uma boa estrutura para um sistema de ficheiros?",
    "Files are always sorted": "Os ficheiros estão sempre ordenados",
    "Directories nest, and each item has exactly one parent":
        "As pastas aninham-se e cada item tem exatamente um pai",
    "It avoids all recursion": "Evita toda a recursão",
    "It stores files in memory": "Guarda os ficheiros na memória",
    "Nesting with a single parent is precisely the tree shape.":
        "Aninhamento com um só pai é precisamente a forma de árvore.",
    "What does the lowest common ancestor of two nodes mean?":
        "O que significa o antecessor comum mais baixo de dois nós?",
    "The node with the smallest value": "O nó com o menor valor",
    "The deepest node that has both as descendants":
        "O nó mais profundo que tem ambos como descendentes",
    "The first node found by level order": "O primeiro nó encontrado por níveis",
    "It is the meeting point of the two paths back to the root.":
        "É o ponto de encontro dos dois caminhos de volta à raiz.",
    "Which traversal would you use to serialise a tree so it can be rebuilt?":
        "Que percurso usarias para serializar uma árvore de modo a poder reconstruí-la?",
    "In-order alone": "Só o em ordem",
    "Level-order without markers": "Por níveis sem marcadores",
    "Any traversal without markers": "Qualquer percurso sem marcadores",
    "Pre-order with explicit markers for missing children":
        "Pré-ordem com marcadores explícitos para os filhos em falta",
    "Recording the parent before its children, plus the gaps, is enough to reconstruct the exact shape.":
        "Registar o pai antes dos filhos, mais as falhas, basta para reconstruir a forma exata.",
    "What is the difference between a tree and a linked list?":
        "Qual é a diferença entre uma árvore e uma lista ligada?",
    "A tree node may have several children, a list node has one successor":
        "Um nó de árvore pode ter vários filhos; um nó de lista tem um sucessor",
    "A tree stores more data": "Uma árvore guarda mais dados",
    "A list cannot be recursive": "Uma lista não pode ser recursiva",
    "A tree has no root": "Uma árvore não tem raiz",
    "A list is the degenerate case of a tree where every node has a single child.":
        "Uma lista é o caso degenerado de uma árvore em que cada nó tem um só filho.",
    "Why does an in-order traversal of a tree with duplicate keys need a tie rule?":
        "Porque é que um percurso em ordem de uma árvore com chaves repetidas precisa de uma regra de desempate?",
    "Duplicates are forbidden in trees": "Os repetidos são proibidos nas árvores",
    "Without a rule, equal keys may sit on either side and order is no longer guaranteed":
        "Sem uma regra, as chaves iguais podem ficar de qualquer lado e a ordem deixa de ser garantida",
    "It changes the height": "Muda a altura",
    "It removes the duplicates": "Remove os repetidos",
    "The search-tree property needs a consistent decision for equal values, usually left or right only.":
        "A propriedade da árvore de pesquisa precisa de uma decisão coerente para valores iguais, normalmente só à esquerda ou só à direita.",
}
