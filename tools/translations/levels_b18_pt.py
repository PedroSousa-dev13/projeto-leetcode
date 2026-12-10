"""Traducoes do nivel 18 (heaps) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 18: meta ----
    "Heaps": "Heaps",
    "A complete tree with one rule: no parent is larger than its children. That is enough for priority queues, the k largest values and an in-place sort.":
        "Uma árvore completa com uma regra: nenhum pai é maior do que os filhos. Basta para filas de prioridade, os k maiores valores e uma ordenação no local.",
    "K-th Largest": "K-ésimo Maior",
    "Read n and k, then n integers. Print the k-th largest value, counting duplicates as separate positions. A min-heap of size k does it in one pass: push each value, and whenever the heap grows past k, drop its smallest element.":
        "Lê n e k e depois n inteiros. Imprime o k-ésimo maior valor, contando os repetidos como posições separadas. Um min-heap de tamanho k faz isto numa só passagem: empilha cada valor e, sempre que o heap passar de k, retira o menor.",
    "After the scan the heap holds the k largest values, and its root is the smallest of them.":
        "No fim da passagem o heap tem os k maiores valores, e a raiz é o menor deles.",
    "A min-heap is the right choice here even though the question asks for the largest.":
        "Um min-heap é a escolha certa aqui, mesmo que a pergunta peça o maior.",
    "Is It a Min-Heap?": "É um Min-Heap?",
    "Read n followed by n integers stored in array order. Print yes when the array satisfies the min-heap property, meaning every parent is smaller than or equal to both of its children, and no otherwise. Only indices with children need checking.":
        "Lê n e depois n inteiros guardados na ordem do array. Imprime yes quando o array satisfaz a propriedade de min-heap, ou seja, cada pai é menor ou igual do que os dois filhos, e no caso contrário. Só os índices com filhos precisam de verificação.",
    "For each index i, the children are 2i+1 and 2i+2, and they only exist while below n.":
        "Para cada índice i, os filhos são 2i+1 e 2i+2, e só existem enquanto estiverem abaixo de n.",
    "One violation is enough to answer no.": "Uma violação basta para responder no.",
    "Heap Sort": "Heap Sort",
    "Read n followed by n integers and print them in ascending order separated by single spaces, using heapsort. First turn the array into a max-heap by sifting down from the last parent, then repeatedly swap the root to the end and shrink the heap by one.":
        "Lê n e depois n inteiros e imprime-os por ordem crescente, separados por um só espaço, com heapsort. Primeiro transforma o array num max-heap, descendo a partir do último pai; depois troca a raiz com o fim e encolhe o heap em um, repetidamente.",
    "Sift down starting at index (n-2)/2 and walking back to zero.":
        "Desce a partir do índice (n-2)/2 e recua até zero.",
    "After each swap the sorted part grows at the end, and the heap part shrinks.":
        "Depois de cada troca a parte ordenada cresce no fim e a parte do heap encolhe.",

    # ---- conceitos ----
    "What property must every node satisfy in a min-heap?":
        "Que propriedade tem de cumprir cada nó num min-heap?",
    "It is smaller than or equal to both of its children":
        "É menor ou igual do que os dois filhos",
    "It is smaller than its parent only": "É menor do que o pai apenas",
    "It is larger than both of its children": "É maior do que os dois filhos",
    "It is equal to its sibling": "É igual ao seu irmão",
    "The parent is never larger than a child, which puts the smallest value at the root.":
        "O pai nunca é maior do que um filho, o que põe o menor valor na raiz.",
    "Where does the smallest value live in a min-heap?":
        "Onde está o menor valor num min-heap?",
    "In the last leaf": "Na última folha",
    "At the root": "Na raiz",
    "In the leftmost leaf": "Na folha mais à esquerda",
    "Anywhere on the last level": "Em qualquer ponto do último nível",
    "Every path from the root only grows, so the root holds the minimum.":
        "Todos os caminhos a partir da raiz só crescem, por isso a raiz guarda o mínimo.",
    "What shape must a heap have?": "Que forma tem de ter um heap?",
    "A full binary tree": "Uma árvore binária cheia",
    "A balanced search tree": "Uma árvore de pesquisa equilibrada",
    "A complete binary tree": "Uma árvore binária completa",
    "Any binary tree": "Qualquer árvore binária",
    "Completeness is what allows the heap to live in a plain array with no gaps.":
        "É a completude que permite ao heap viver num array simples, sem falhas.",
    "How do you find the left child of index i in an array-backed heap?":
        "Como encontras o filho esquerdo do índice i num heap guardado num array?",
    "Index i+1": "O índice i+1",
    "Index i/2": "O índice i/2",
    "Index 2i+1": "O índice 2i+1",
    "The array layout of a complete tree gives the children at 2i+1 and 2i+2.":
        "A disposição em array de uma árvore completa dá os filhos em 2i+1 e 2i+2.",
    "How do you find the parent of index i in an array-backed heap?":
        "Como encontras o pai do índice i num heap guardado num array?",
    "That is the inverse of the children formula, so it walks back towards the root.":
        "É o inverso da fórmula dos filhos, por isso caminha de volta até à raiz.",
    "What is the cost of inserting into a heap of n elements?":
        "Qual é o custo de inserir num heap com n elementos?",
    "The new element bubbles up one level per step, and the height is logarithmic.":
        "O novo elemento sobe um nível por passo, e a altura é logarítmica.",
    "What is the cost of removing the root of a heap?":
        "Qual é o custo de remover a raiz de um heap?",
    "The last element moves to the root and sifts down, again one level per step.":
        "O último elemento passa para a raiz e desce, outra vez um nível por passo.",
    "What is the cost of building a heap from n unsorted values?":
        "Qual é o custo de construir um heap com n valores desordenados?",
    "Sifting down from the middle towards the root does less work at the bottom, and the total is linear.":
        "Descer do meio até à raiz faz menos trabalho em baixo, e o total é linear.",
    "Which of these does a heap not guarantee?":
        "Qual destas coisas um heap não garante?",
    "A fully sorted array": "Um array totalmente ordenado",
    "The minimum at the root": "O mínimo na raiz",
    "A complete tree shape": "A forma de árvore completa",
    "Logarithmic insertion": "Inserção logarítmica",
    "Only the parent-child relation holds; siblings and cousins may be in any order.":
        "Só a relação pai-filho se mantém; irmãos e primos podem estar em qualquer ordem.",
    "What is a heap used for in a priority queue?":
        "Para que serve um heap numa fila de prioridade?",
    "Returning the highest-priority element without scanning everything":
        "Devolver o elemento de maior prioridade sem percorrer tudo",
    "Keeping insertion order": "Manter a ordem de inserção",
    "Avoiding comparisons": "Evitar comparações",
    "The root always holds the best candidate, so each extraction is logarithmic instead of linear.":
        "A raiz tem sempre o melhor candidato, por isso cada extração é logarítmica em vez de linear.",
    "What is the difference between a min-heap and a max-heap?":
        "Qual é a diferença entre um min-heap e um max-heap?",
    "The tree shape": "A forma da árvore",
    "The array layout": "A disposição no array",
    "The comparison direction between parent and children":
        "O sentido da comparação entre pai e filhos",
    "The number of children": "O número de filhos",
    "One keeps the smallest at the root, the other the largest; everything else is identical.":
        "Um mantém o menor na raiz, o outro o maior; tudo o resto é igual.",
    "What is sift-up used for?": "Para que serve o sift-up?",
    "Removing the root": "Remover a raiz",
    "Sorting the whole array": "Ordenar o array todo",
    "Restoring the heap property after inserting at the end":
        "Restaurar a propriedade do heap depois de inserir no fim",
    "The new element is at the bottom and climbs until its parent is no larger.":
        "O novo elemento está em baixo e sobe até o pai não ser maior.",
    "What is sift-down used for?": "Para que serve o sift-down?",
    "Restoring the heap property after the root is replaced":
        "Restaurar a propriedade do heap depois de a raiz ser substituída",
    "Inserting a new element": "Inserir um novo elemento",
    "Building the array": "Construir o array",
    "Counting the elements": "Contar os elementos",
    "The element at the root swaps with its smaller child until both children are larger.":
        "O elemento da raiz troca com o filho menor até os dois filhos serem maiores.",
    "What is the first step of heapsort?":
        "Qual é o primeiro passo do heapsort?",
    "Sorting the array": "Ordenar o array",
    "Rearranging the array into a heap": "Reorganizar o array num heap",
    "Reversing the array": "Inverter o array",
    "Splitting the array in half": "Dividir o array a meio",
    "Once the array is a heap, repeatedly moving the root to the end produces sorted output.":
        "Depois de o array ser um heap, mover a raiz para o fim repetidamente produz a saída ordenada.",
    "What is the cost of heapsort in the worst case?":
        "Qual é o custo do heapsort no pior caso?",
    "Building is linear and each of the n removals costs a logarithmic sift-down.":
        "Construir é linear e cada uma das n remoções custa um sift-down logarítmico.",
    "Is heapsort stable?": "O heapsort é estável?",
    "Only when the input is sorted": "Só quando a entrada está ordenada",
    "No, equal elements may change relative order":
        "Não, os elementos iguais podem mudar de ordem relativa",
    "Long-distance swaps move equal elements past each other, which breaks stability.":
        "As trocas de longa distância passam elementos iguais uns pelos outros, o que quebra a estabilidade.",
    "Why is a heap a good structure for finding the k largest elements?":
        "Porque é que o heap é uma boa estrutura para encontrar os k maiores elementos?",
    "A heap of size k keeps only the best candidates":
        "Um heap de tamanho k guarda só os melhores candidatos",
    "It sorts the entire input first": "Ordena primeiro a entrada toda",
    "It stores every element twice": "Guarda cada elemento duas vezes",
    "Each new value is compared with the smallest kept, so the memory stays at k.":
        "Cada valor novo é comparado com o menor guardado, por isso a memória fica em k.",
    "What kind of heap finds the k largest elements in one pass?":
        "Que tipo de heap encontra os k maiores elementos numa só passagem?",
    "A max-heap of size k": "Um max-heap de tamanho k",
    "A min-heap of size k": "Um min-heap de tamanho k",
    "A sorted array of size n": "Um array ordenado de tamanho n",
    "A stack of size k": "Uma pilha de tamanho k",
    "The root is the weakest of the current best k, which is exactly the one to replace.":
        "A raiz é o mais fraco dos melhores k atuais, que é exatamente o que se substitui.",
    "What does the root of a min-heap of size k hold when scanning for the k largest?":
        "O que guarda a raiz de um min-heap de tamanho k ao procurar os k maiores?",
    "The largest of the k best values": "O maior dos k melhores valores",
    "The most recent value": "O valor mais recente",
    "The smallest of the k best values seen so far": "O menor dos k melhores valores vistos até agora",
    "The first value": "O primeiro valor",
    "That weakest value is the only one worth evicting when a larger value arrives.":
        "Esse valor mais fraco é o único que vale a pena expulsar quando chega um maior.",
    "In an array-backed heap, where are the leaves?":
        "Num heap guardado num array, onde estão as folhas?",
    "In the first half of the array": "Na primeira metade do array",
    "Only at index n-1": "Só no índice n-1",
    "Scattered across the array": "Espalhadas pelo array",
    "In the second half of the array, from index n/2 onwards":
        "Na segunda metade do array, do índice n/2 em diante",
    "Nodes past the midpoint have no children, which is why building starts there.":
        "Os nós depois do meio não têm filhos, e é por isso que a construção começa aí.",
    "What happens if you remove an element from the middle of a heap?":
        "O que acontece se removeres um elemento do meio de um heap?",
    "The structure has to be repaired from that position":
        "A estrutura tem de ser reparada a partir dessa posição",
    "Nothing, heaps allow it": "Nada, os heaps permitem",
    "The heap becomes sorted": "O heap fica ordenado",
    "The heap is destroyed permanently": "O heap é destruído para sempre",
    "Both the path up and the path down may need fixing, so it is rarely worth it.":
        "Pode ser preciso corrigir o caminho para cima e o caminho para baixo, por isso raramente vale a pena.",
    "What is the difference between a heap and a binary search tree?":
        "Qual é a diferença entre um heap e uma árvore binária de pesquisa?",
    "A heap cannot store integers": "Um heap não guarda inteiros",
    "A heap orders parents against children, a search tree orders whole subtrees":
        "Um heap ordena pais contra filhos; uma árvore de pesquisa ordena subárvores inteiras",
    "A search tree is always complete": "Uma árvore de pesquisa é sempre completa",
    "A heap has three children per node": "Um heap tem três filhos por nó",
    "The heap's weaker invariant is enough for a priority queue and cheaper to maintain.":
        "O invariante mais fraco do heap basta para uma fila de prioridade e é mais barato de manter.",
    "Which real system relies on a heap?":
        "Que sistema real se apoia num heap?",
    "A first-in, first-out print queue": "Uma fila de impressão primeiro a entrar, primeiro a sair",
    "A stack of browser history": "Uma pilha de histórico do navegador",
    "A task scheduler that always runs the highest-priority job":
        "Um escalonador que corre sempre a tarefa de maior prioridade",
    "A hash table of users": "Uma tabela de hash de utilizadores",
    "Picking the best element repeatedly is exactly what a heap is built for.":
        "Escolher repetidamente o melhor elemento é exatamente para o que o heap foi feito.",
    "What does the array representation of a heap avoid?":
        "O que evita a representação de um heap em array?",
    "Storing the values": "Guardar os valores",
    "Comparing values": "Comparar valores",
    "Any arithmetic on indices": "Qualquer aritmética nos índices",
    "Storing pointers between nodes": "Guardar ponteiros entre nós",
    "The index arithmetic encodes the parent and child links, so no extra memory is needed.":
        "A aritmética dos índices codifica as ligações de pai e filho, por isso não é precisa memória extra.",
    "What is the cost of peeking at the minimum of a min-heap?":
        "Qual é o custo de espreitar o mínimo de um min-heap?",
    "The minimum sits at index zero, so reading it needs no work at all.":
        "O mínimo está no índice zero, por isso lê-lo não dá trabalho nenhum.",
    "Why does building a heap start from the last parent rather than the root?":
        "Porque é que a construção de um heap começa no último pai e não na raiz?",
    "The root is empty at that point": "A raiz está vazia nesse momento",
    "Leaves are already valid heaps and the sift-downs at the bottom are cheap":
        "As folhas já são heaps válidos e os sift-downs em baixo são baratos",
    "It sorts the array on the way": "Ordena o array pelo caminho",
    "It avoids using recursion": "Evita usar recursão",
    "Working backwards guarantees that both subtrees are already heaps when a node is fixed.":
        "Trabalhar de trás para a frente garante que as duas subárvores já são heaps quando um nó é corrigido.",
    "What happens when two values in a heap are equal?":
        "O que acontece quando dois valores num heap são iguais?",
    "The heap is invalid": "O heap fica inválido",
    "They must be swapped": "Têm de ser trocados",
    "The heap property still holds, so no swap is required":
        "A propriedade do heap mantém-se, por isso não é preciso trocar",
    "One of them is removed": "Um deles é removido",
    "The property uses less-than-or-equal, so equality never violates it.":
        "A propriedade usa menor ou igual, por isso a igualdade nunca a viola.",
    "What does a heap guarantee about the second smallest value in a min-heap?":
        "O que garante um heap sobre o segundo menor valor num min-heap?",
    "It is at index two": "Está no índice dois",
    "It is the last element": "É o último elemento",
    "It is the leftmost leaf": "É a folha mais à esquerda",
    "It is one of the root's children": "É um dos filhos da raiz",
    "Only the two children are directly comparable to the root, so the runner-up must be one of them.":
        "Só os dois filhos são diretamente comparáveis com a raiz, por isso o segundo tem de ser um deles.",
    "What is the space cost of a heap holding n elements?":
        "Qual é o custo de espaço de um heap com n elementos?",
    "One slot per element, with no pointers or auxiliary structures.":
        "Um lugar por elemento, sem ponteiros nem estruturas auxiliares.",
    "Why does heapsort use a max-heap to sort ascending?":
        "Porque é que o heapsort usa um max-heap para ordenar por ordem crescente?",
    "It keeps the array stable": "Mantém o array estável",
    "It moves the largest value to the end of the array each round":
        "Move o maior valor para o fim do array em cada ronda",
    "It avoids sift-down": "Evita o sift-down",
    "It needs a sorted input": "Precisa de uma entrada ordenada",
    "Placing the maximum at the shrinking end builds the sorted array from the back.":
        "Pôr o máximo no fim que encolhe constrói o array ordenado de trás para a frente.",
}
