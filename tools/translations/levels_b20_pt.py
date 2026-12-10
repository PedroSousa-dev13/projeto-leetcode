"""Traducoes do nivel 20 (programacao dinamica) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 20: meta ----
    "Dynamic Programming": "Programação Dinâmica",
    "Solve each subproblem once and remember the answer. Stairs, coin change and the longest increasing subsequence are the same idea wearing three different coats.":
        "Resolve cada subproblema uma vez e guarda a resposta. Escadas, troco de moedas e a maior subsequência crescente são a mesma ideia com três fatos diferentes.",
    "Climbing Stairs": "Subir Escadas",
    "Read n, the number of steps, and print how many different ways there are to reach the top when each move climbs one or two steps. The number of ways to reach step i is the sum of the ways to reach steps i-1 and i-2, so two running values are enough.":
        "Lê n, o número de degraus, e imprime de quantas formas diferentes podes chegar ao topo quando cada movimento sobe um ou dois degraus. O número de formas de chegar ao degrau i é a soma das formas de chegar aos degraus i-1 e i-2, por isso bastam dois valores.",
    "One step has one way and two steps have two ways; those are the base cases.":
        "Um degrau tem uma forma e dois degraus têm duas; esses são os casos base.",
    "You only need the last two values, not the whole table.":
        "Só precisas dos dois últimos valores, não da tabela toda.",
    "Coin Change": "Troco de Moedas",
    "Read an amount, then k, then k coin values. Print the fewest coins whose values add up to the amount exactly, or -1 when no combination reaches it. Build a table where each cell is the best answer for that amount, extending it with every coin.":
        "Lê um montante, depois k e depois k valores de moedas. Imprime o menor número de moedas cujos valores somem exatamente o montante, ou -1 quando nenhuma combinação o alcança. Constrói uma tabela em que cada célula é a melhor resposta para esse montante, estendendo-a com cada moeda.",
    "The answer for amount zero is zero coins; every other amount starts unreachable.":
        "A resposta para o montante zero é zero moedas; todos os outros montantes começam inalcançáveis.",
    "For each amount, try every coin that fits and keep the smallest count plus one.":
        "Para cada montante, tenta todas as moedas que caibam e guarda a menor contagem mais um.",
    "Longest Increasing Subsequence": "Maior Subsequência Crescente",
    "Read n followed by n integers and print the length of the longest strictly increasing subsequence, counting elements in their original order but not necessarily next to each other. The state is the length of the best subsequence ending at each position.":
        "Lê n e depois n inteiros e imprime o comprimento da maior subsequência estritamente crescente, contando os elementos pela ordem original mas não necessariamente seguidos. O estado é o comprimento da melhor subsequência que termina em cada posição.",
    "For each position, look back at every earlier position holding a smaller value.":
        "Para cada posição, olha para trás em todas as posições anteriores com um valor menor.",
    "The answer is the largest value in the table, not the value in the last cell.":
        "A resposta é o maior valor da tabela, não o valor da última célula.",

    # ---- conceitos ----
    "What two properties make a problem suitable for dynamic programming?":
        "Que duas propriedades tornam um problema adequado à programação dinâmica?",
    "Overlapping subproblems and optimal substructure":
        "Subproblemas sobrepostos e subestrutura ótima",
    "A single answer and no recursion": "Uma só resposta e sem recursão",
    "Sorted input and no duplicates": "Entrada ordenada e sem repetidos",
    "A graph and a queue": "Um grafo e uma fila",
    "Solving each subproblem once only pays off when subproblems repeat, and the optimum must be built from optima.":
        "Resolver cada subproblema uma vez só compensa quando os subproblemas se repetem, e o ótimo tem de ser construído a partir de ótimos.",
    "What does overlapping subproblems mean?":
        "O que significa subproblemas sobrepostos?",
    "The input has repeated values": "A entrada tem valores repetidos",
    "The same smaller problem is needed more than once":
        "O mesmo problema menor é preciso mais do que uma vez",
    "Two answers are equally good": "Duas respostas são igualmente boas",
    "The problem has no base case": "O problema não tem caso base",
    "Caching the answer turns repeated work into a lookup.":
        "Guardar a resposta transforma trabalho repetido numa consulta.",
    "What does optimal substructure mean?":
        "O que significa subestrutura ótima?",
    "The input must be sorted": "A entrada tem de estar ordenada",
    "Every subproblem has the same size": "Todos os subproblemas têm o mesmo tamanho",
    "An optimal solution is built from optimal solutions of its subproblems":
        "Uma solução ótima é construída a partir de soluções ótimas dos seus subproblemas",
    "Only one solution exists": "Só existe uma solução",
    "It is what justifies reusing a subproblem's best answer inside the larger one.":
        "É o que justifica reutilizar a melhor resposta de um subproblema dentro do maior.",
    "What is memoisation?": "O que é memoização?",
    "Rewriting recursion as a loop": "Reescrever a recursão como um ciclo",
    "Storing every possible input": "Guardar todas as entradas possíveis",
    "Caching results of a recursive function as they are computed":
        "Guardar os resultados de uma função recursiva à medida que são calculados",
    "Top-down dynamic programming keeps the recursion and adds a cache keyed by the subproblem.":
        "A programação dinâmica de cima para baixo mantém a recursão e acrescenta uma cache indexada pelo subproblema.",
    "What is tabulation?": "O que é tabulação?",
    "Filling a table bottom-up, starting from the base cases":
        "Preencher uma tabela de baixo para cima, a partir dos casos base",
    "Caching a recursive function": "Guardar em cache uma função recursiva",
    "Sorting the states": "Ordenar os estados",
    "Trying every permutation": "Tentar todas as permutações",
    "Bottom-up dynamic programming computes each state once in an order where its dependencies already exist.":
        "A programação dinâmica de baixo para cima calcula cada estado uma vez, numa ordem em que as dependências já existem.",
    "What is the difference between memoisation and tabulation in memory use?":
        "Qual é a diferença entre memoização e tabulação no uso de memória?",
    "Tabulation always uses less memory": "A tabulação usa sempre menos memória",
    "Memoisation may store only the states actually reached":
        "A memoização pode guardar só os estados realmente alcançados",
    "They use exactly the same memory": "Usam exatamente a mesma memória",
    "Memoisation stores nothing": "A memoização não guarda nada",
    "A table allocates every state, while a cache allocates only the ones the recursion visits.":
        "Uma tabela aloca todos os estados; uma cache aloca só os que a recursão visita.",
    "What is the base case of the climbing-stairs recurrence?":
        "Qual é o caso base da recorrência das escadas?",
    "Zero ways for one step": "Zero formas para um degrau",
    "One way for every step": "Uma forma para cada degrau",
    "One way for one step and two ways for two steps":
        "Uma forma para um degrau e duas para dois degraus",
    "Two ways for every step": "Duas formas para cada degrau",
    "Those are the smallest inputs, and the recurrence builds everything above them.":
        "Essas são as menores entradas, e a recorrência constrói tudo acima delas.",
    "How many ways are there to climb three steps taking one or two at a time?":
        "De quantas formas podes subir três degraus, um ou dois de cada vez?",
    "Two": "Duas",
    "Four": "Quatro",
    "Five": "Cinco",
    "Three": "Três",
    "The paths are 1+1+1, 1+2 and 2+1, which is why the count follows the Fibonacci pattern.":
        "Os caminhos são 1+1+1, 1+2 e 2+1, e é por isso que a contagem segue o padrão de Fibonacci.",
    "What does the coin-change problem ask for when it minimises the number of coins?":
        "O que pede o problema do troco quando minimiza o número de moedas?",
    "The fewest coins whose values add up to the amount":
        "O menor número de moedas cujos valores somem o montante",
    "The largest coin that fits": "A maior moeda que cabe",
    "The number of distinct coins": "O número de moedas distintas",
    "The coins in sorted order": "As moedas por ordem",
    "Each state is an amount, and the answer for an amount is one more than the best answer for amount minus a coin.":
        "Cada estado é um montante, e a resposta para um montante é um mais a melhor resposta para o montante menos uma moeda.",
    "Why does a greedy choice fail for arbitrary coin systems?":
        "Porque é que a escolha gulosa falha em sistemas de moedas arbitrários?",
    "Greedy is always correct": "A gulosa é sempre correta",
    "Taking the largest coin first can leave an amount that needs many small coins":
        "Tomar primeiro a maior moeda pode deixar um montante que precisa de muitas moedas pequenas",
    "Greedy uses too much memory": "A gulosa usa memória a mais",
    "Coins must be sorted": "As moedas têm de estar ordenadas",
    "With coins 1, 3 and 4, making 6 greedily gives 4+1+1 while 3+3 uses two coins.":
        "Com moedas 1, 3 e 4, fazer 6 de forma gulosa dá 4+1+1, enquanto 3+3 usa duas moedas.",
    "What is the state in the longest increasing subsequence problem?":
        "Qual é o estado no problema da maior subsequência crescente?",
    "The largest value seen so far": "O maior valor visto até agora",
    "The length of the longest increasing subsequence ending at each position":
        "O comprimento da maior subsequência crescente que termina em cada posição",
    "The position of the maximum": "A posição do máximo",
    "Ending at a position makes the recurrence local: extend any shorter subsequence with a smaller last value.":
        "Terminar numa posição torna a recorrência local: estende qualquer subsequência mais curta com um último valor menor.",
    "What is the cost of the simple quadratic solution for the longest increasing subsequence?":
        "Qual é o custo da solução quadrática simples da maior subsequência crescente?",
    "Each position is compared with every earlier position, which is the double loop.":
        "Cada posição é comparada com todas as anteriores, o que é o ciclo duplo.",
    "Which structure improves the longest increasing subsequence to O(n log n)?":
        "Que estrutura melhora a maior subsequência crescente para O(n log n)?",
    "A sorted array of the smallest possible tail values, searched with binary search":
        "Um array ordenado dos menores valores finais possíveis, pesquisado com pesquisa binária",
    "A queue of values": "Uma fila de valores",
    "A hash set of values": "Um conjunto de hash de valores",
    "A stack of indices": "Uma pilha de índices",
    "Keeping the smallest tail for each length lets each new value be placed with a binary search.":
        "Guardar o menor fim para cada comprimento deixa cada novo valor ser colocado com uma pesquisa binária.",
    "What does the knapsack problem choose between?":
        "Entre o que escolhe o problema da mochila?",
    "Sorting items by weight": "Ordenar os itens por peso",
    "Taking an item for its value or leaving it behind for its weight":
        "Levar um item pelo seu valor ou deixá-lo pelo seu peso",
    "Splitting items into halves": "Dividir os itens a meio",
    "Removing the heaviest item": "Remover o item mais pesado",
    "Each item is a decision, and the state is the remaining capacity.":
        "Cada item é uma decisão, e o estado é a capacidade restante.",
    "What is the difference between the 0/1 knapsack and the fractional one?":
        "Qual é a diferença entre a mochila 0/1 e a fracionária?",
    "They are the same problem": "São o mesmo problema",
    "The 0/1 version allows duplicates": "A versão 0/1 permite repetidos",
    "The fractional version may take part of an item, so a greedy choice is optimal there":
        "A versão fracionária pode levar parte de um item, por isso a escolha gulosa é ótima aí",
    "The fractional version forbids weights": "A versão fracionária proíbe pesos",
    "Taking fractions removes the conflict that makes the 0/1 version need dynamic programming.":
        "Levar frações remove o conflito que obriga a versão 0/1 a usar programação dinâmica.",
    "What does the edit-distance table measure?":
        "O que mede a tabela de distância de edição?",
    "The number of common letters": "O número de letras comuns",
    "The length difference": "A diferença de comprimentos",
    "The alphabet size": "O tamanho do alfabeto",
    "The fewest insertions, deletions and substitutions turning one string into another":
        "O menor número de inserções, remoções e substituições que transformam uma string noutra",
    "Each cell is the best of three neighbouring operations plus the cost of the current pair.":
        "Cada célula é o melhor de três operações vizinhas mais o custo do par atual.",
    "What does the first row of an edit-distance table represent?":
        "O que representa a primeira linha de uma tabela de distância de edição?",
    "Turning an empty prefix into prefixes of the target, which costs one insertion each":
        "Transformar um prefixo vazio em prefixos do alvo, o que custa uma inserção cada",
    "Turning the whole string into nothing": "Transformar a string toda em nada",
    "The common prefix length": "O comprimento do prefixo comum",
    "The alphabet order": "A ordem do alfabeto",
    "The base cases encode how many operations are needed to build a prefix from nothing.":
        "Os casos base codificam quantas operações são precisas para construir um prefixo a partir de nada.",
    "Why is the order of evaluation important in tabulation?":
        "Porque é que a ordem de avaliação importa na tabulação?",
    "It makes the code shorter": "Torna o código mais curto",
    "A state can only be computed after the states it depends on":
        "Um estado só pode ser calculado depois dos estados de que depende",
    "It avoids all memory use": "Evita todo o uso de memória",
    "It allows parallel threads": "Permite threads paralelas",
    "Reading an unfilled cell would silently use a placeholder instead of the real answer.":
        "Ler uma célula por preencher usaria em silêncio um marcador em vez da resposta real.",
    "What does space optimisation do in a dynamic programming table?":
        "O que faz a otimização de espaço numa tabela de programação dinâmica?",
    "Stores every state twice": "Guarda cada estado duas vezes",
    "Removes the base cases": "Remove os casos base",
    "Keeps only the rows or columns the next step needs":
        "Guarda só as linhas ou colunas que o passo seguinte precisa",
    "Sorts the table": "Ordena a tabela",
    "When a row only depends on the previous one, older rows can be discarded.":
        "Quando uma linha só depende da anterior, as linhas mais antigas podem ser descartadas.",
    "What is the cost of computing Fibonacci numbers with memoisation?":
        "Qual é o custo de calcular números de Fibonacci com memoização?",
    "Each value is computed once and reused, which removes the exponential branching of naive recursion.":
        "Cada valor é calculado uma vez e reutilizado, o que remove a ramificação exponencial da recursão ingénua.",
    "What is the cost of naive recursive Fibonacci without memoisation?":
        "Qual é o custo do Fibonacci recursivo ingénuo sem memoização?",
    "Each call branches into two more, so the same values are recomputed over and over.":
        "Cada chamada abre em duas, por isso os mesmos valores são recalculados vezes sem conta.",
    "What is the difference between dynamic programming and divide and conquer?":
        "Qual é a diferença entre programação dinâmica e dividir para conquistar?",
    "Divide and conquer never recurses": "Dividir para conquistar nunca recorre",
    "Dynamic programming reuses overlapping subproblems, divide and conquer does not":
        "A programação dinâmica reutiliza subproblemas sobrepostos; dividir para conquistar não",
    "Dynamic programming cannot be recursive": "A programação dinâmica não pode ser recursiva",
    "They are the same technique": "São a mesma técnica",
    "Mergesort's halves are independent; a DP state is shared between branches.":
        "As metades do mergesort são independentes; um estado de PD é partilhado entre ramos.",
    "What is the state in the climbing-stairs problem?":
        "Qual é o estado no problema de subir escadas?",
    "The number of steps taken": "O número de degraus subidos",
    "The largest jump": "O maior salto",
    "The number of ways to reach each step": "O número de formas de chegar a cada degrau",
    "The parity of the step": "A paridade do degrau",
    "Ways to reach step i is the sum of the ways to reach the two steps below it.":
        "As formas de chegar ao degrau i são a soma das formas de chegar aos dois degraus abaixo.",
    "Why does a DP table for coin change start with zero coins for amount zero?":
        "Porque é que a tabela de PD do troco começa com zero moedas para o montante zero?",
    "Zero is the largest value": "Zero é o maior valor",
    "The table must start at one": "A tabela tem de começar em um",
    "Coins cannot make zero": "As moedas não fazem zero",
    "An amount of zero needs no coins, which anchors every later value":
        "Um montante zero não precisa de moedas, o que ancora todos os valores seguintes",
    "Without that base case every later cell would inherit a meaningless value.":
        "Sem esse caso base todas as células seguintes herdariam um valor sem sentido.",
    "What does it mean when a DP state is unreachable?":
        "O que significa um estado de PD ser inalcançável?",
    "Its value stays at the initial sentinel, such as infinity":
        "O seu valor fica no marcador inicial, como o infinito",
    "It is computed as zero": "É calculado como zero",
    "It is removed from the table": "É removido da tabela",
    "It becomes the answer": "Passa a ser a resposta",
    "The sentinel signals that no combination of choices reaches that state.":
        "O marcador indica que nenhuma combinação de escolhas alcança esse estado.",
    "How many states does the 0/1 knapsack table have?":
        "Quantos estados tem a tabela da mochila 0/1?",
    "One per item": "Um por item",
    "One per item and capacity pair": "Um por par de item e capacidade",
    "One per capacity": "Um por capacidade",
    "One per pair of items": "Um por par de itens",
    "Each item adds a row and each capacity a column, so the table is items times capacity.":
        "Cada item acrescenta uma linha e cada capacidade uma coluna, por isso a tabela é itens vezes capacidade.",
    "What is the cost of the knapsack table?":
        "Qual é o custo da tabela da mochila?",
    "O(items + capacity)": "O(itens + capacidade)",
    "O(items^2)": "O(itens^2)",
    "O(items * capacity)": "O(itens * capacidade)",
    "O(capacity)": "O(capacidade)",
    "Every cell is filled once with constant work, and there is one cell per item and capacity pair.":
        "Cada célula é preenchida uma vez com trabalho constante, e há uma célula por par de item e capacidade.",
    "Why does a recurrence need a well-defined order of states?":
        "Porque é que uma recorrência precisa de uma ordem de estados bem definida?",
    "States must be sorted by value": "Os estados têm de ser ordenados por valor",
    "It avoids using memory": "Evita usar memória",
    "It removes the base case": "Remove o caso base",
    "Otherwise it is unclear whether a value is final or still a placeholder":
        "Caso contrário não se sabe se um valor é final ou ainda um marcador",
    "A defined order is what turns a mathematical recurrence into a correct algorithm.":
        "Uma ordem definida é o que transforma uma recorrência matemática num algoritmo correto.",
    "What does it mean to reconstruct the solution from a DP table?":
        "O que significa reconstruir a solução a partir de uma tabela de PD?",
    "Walk back through the decisions that produced the final value":
        "Percorrer para trás as decisões que produziram o valor final",
    "Sort the table": "Ordenar a tabela",
    "Copy the last row": "Copiar a última linha",
    "Delete the table": "Apagar a tabela",
    "The stored values say how good each state is; the choices say how it was reached.":
        "Os valores guardados dizem quão bom é cada estado; as escolhas dizem como se chegou lá.",
    "Why must the capacity loop run downwards when the 0/1 knapsack is compressed to one row?":
        "Porque é que o ciclo da capacidade tem de correr de cima para baixo quando a mochila 0/1 é comprimida numa linha?",
    "So the row stays sorted": "Para a linha ficar ordenada",
    "So the same item is never taken twice in one pass":
        "Para o mesmo item nunca ser levado duas vezes na mesma passagem",
    "So the base case is reached first": "Para o caso base ser alcançado primeiro",
    "So memory grows with capacity": "Para a memória crescer com a capacidade",
    "Running upwards would read a cell already rewritten in this pass, which quietly turns the problem into the fractional one.":
        "Correr de baixo para cima leria uma célula já reescrita nesta passagem, o que transforma o problema no fracionário sem aviso.",
}
