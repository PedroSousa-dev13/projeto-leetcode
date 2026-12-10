"""Traducoes do nivel 27 (guloso e dividir para conquistar) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 27: meta ----
    "Greedy & Divide and Conquer": "Guloso e Dividir para Conquistar",
    "Greedy commits to the best local option and proves it safe; divide and conquer splits the problem into smaller copies of itself. The level covers the two properties that justify a greedy rule, the classic counterexamples where it fails, and the divide-conquer-combine pattern behind merge sort, binary search and fast exponentiation.":
        "O guloso compromete-se com a melhor opção local e prova que é segura; dividir para conquistar parte o problema em cópias menores dele. O nível cobre as duas propriedades que justificam uma regra gulosa, os contraexemplos clássicos onde falha e o padrão dividir-conquistar-combinar por trás do merge sort, da pesquisa binária e da exponenciação rápida.",
    "Activity Selection": "Seleção de Atividades",
    "Read N, then N intervals given as 'start end' on separate lines. Two intervals overlap when one starts before the other ends; touching endpoints do not overlap. Choose the largest set of intervals that do not overlap and print how many were chosen. The classic sweep: order by finishing time and take each interval that starts after the last one taken.":
        "Lê N e depois N intervalos dados como 'início fim' em linhas separadas. Dois intervalos sobrepõem-se quando um começa antes de o outro acabar; extremos que se tocam não se sobrepõem. Escolhe o maior conjunto de intervalos que não se sobrepõem e imprime quantos foram escolhidos. A varredura clássica: ordena pelo tempo de fim e toma cada intervalo que começa depois do último tomado.",
    "Sort the intervals by their end": "Ordena os intervalos pelo fim",
    "Keep the first interval that starts at or after the end of the last one taken":
        "Guarda o primeiro intervalo que começa no fim do último tomado ou depois",
    "The count of kept intervals is the answer": "A contagem dos intervalos guardados é a resposta",
    "Fewest Platforms": "Menos Plataformas",
    "Read N, then a line with N arrival times, then a line with N departure times, given as four-digit clock values (arrival strictly before departure). A train occupies a platform from its arrival to its departure. Print the smallest number of platforms that serves every train without any train waiting for a free one.":
        "Lê N, depois uma linha com N horas de chegada e depois uma linha com N horas de partida, dadas como valores de relógio de quatro dígitos (chegada estritamente antes da partida). Um comboio ocupa uma plataforma da chegada à partida. Imprime o menor número de plataformas que serve todos os comboios sem nenhum esperar por uma livre.",
    "Sort the arrivals and the departures, each on its own":
        "Ordena as chegadas e as partidas, cada lista por si",
    "Walk both lists at once: an arrival before the next departure needs a new platform":
        "Percorre as duas listas ao mesmo tempo: uma chegada antes da partida seguinte precisa de uma plataforma nova",
    "The peak of the running count is the answer": "O pico da contagem corrente é a resposta",
    "Power Modulo": "Potência Modular",
    "Read a, b and m with m at least 2. Print a to the power b, modulo m. The exponent can be large, so repeated multiplication one factor at a time is too slow: halve the exponent, square the half result, and multiply by the base only when the exponent is odd.":
        "Lê a, b e m com m pelo menos 2. Imprime a elevado a b, módulo m. O expoente pode ser grande, por isso multiplicar fator a fator é demasiado lento: divide o expoente a meio, eleva o resultado da metade ao quadrado e multiplica pela base só quando o expoente é ímpar.",
    "Any even exponent splits into two equal halves":
        "Qualquer expoente par divide-se em duas metades iguais",
    "Square the result of the smaller power, then multiply by the base if the exponent was odd":
        "Eleva ao quadrado o resultado da potência menor e multiplica pela base se o expoente era ímpar",
    "Apply the modulus at every step to keep the numbers small":
        "Aplica o módulo em cada passo para manter os números pequenos",

    # ---- conceitos ----
    "What is a greedy algorithm?": "O que é um algoritmo guloso?",
    "It builds the solution step by step, always taking the best option available at that moment":
        "Constrói a solução passo a passo, tomando sempre a melhor opção disponível nesse momento",
    "It tries every combination and keeps the best one": "Tenta todas as combinações e guarda a melhor",
    "It splits the problem into smaller copies of itself":
        "Divide o problema em cópias menores dele",
    "It starts from the answer and works backwards": "Começa na resposta e trabalha para trás",
    "Each choice is final: nothing is revisited, which is why the local option has to be safe.":
        "Cada escolha é final: nada é revisitado, e é por isso que a opção local tem de ser segura.",
    "Which two properties make a greedy rule correct?":
        "Que duas propriedades tornam uma regra gulosa correta?",
    "Overlapping subproblems and memoisation": "Subproblemas sobrepostos e memoização",
    "The greedy choice property and optimal substructure":
        "A propriedade da escolha gulosa e a subestrutura ótima",
    "A sorted input and a divide step": "Uma entrada ordenada e um passo de divisão",
    "A base case and a recurrence": "Um caso base e uma recorrência",
    "Without the first, the first step can already be wrong; without the second, a good first step still cannot be finished.":
        "Sem a primeira, o primeiro passo já pode estar errado; sem a segunda, um bom primeiro passo ainda não se consegue terminar.",
    "The input arrives already sorted": "A entrada chega já ordenada",
    "Each step must look ahead at every remaining option":
        "Cada passo tem de olhar para todas as opções restantes",
    "An optimal solution is built from optimal solutions to its subproblems":
        "Uma solução ótima é construída a partir de soluções ótimas dos seus subproblemas",
    "The problem has exactly one optimal answer": "O problema tem exatamente uma resposta ótima",
    "Substructure is the licence to decide one piece at a time without losing the best whole.":
        "A subestrutura é a licença para decidir peça a peça sem perder o melhor todo.",
    "What is the exchange argument?": "O que é o argumento de troca?",
    "A loop that swaps neighbours until the sequence is sorted":
        "Um ciclo que troca vizinhos até a sequência estar ordenada",
    "A way to trade elements between two arrays of equal size":
        "Uma forma de trocar elementos entre dois arrays do mesmo tamanho",
    "A proof that averages two answers to get a third":
        "Uma prova que faz a média de duas respostas para obter uma terceira",
    "A proof that swapping any other first choice for the greedy one cannot improve the result":
        "Uma prova de que trocar qualquer outra primeira escolha pela gulosa não melhora o resultado",
    "The exchange shows the greedy step is safe, not merely convenient.":
        "A troca mostra que o passo guloso é seguro, não apenas conveniente.",
    "Which of these problems is solved greedily?":
        "Qual destes problemas se resolve de forma gulosa?",
    "Choosing the activity that finishes earliest among those still compatible":
        "Escolher a atividade que acaba mais cedo entre as ainda compatíveis",
    "0/1 knapsack with arbitrary weights": "Mochila 0/1 com pesos arbitrários",
    "Longest common subsequence": "Maior subsequência comum",
    "Edit distance between two words": "Distância de edição entre duas palavras",
    "The other three are dynamic programming: the subproblems overlap, so greedy cannot see the whole picture.":
        "Os outros três são programação dinâmica: os subproblemas sobrepõem-se, por isso o guloso não vê o quadro todo.",
    "Why does greedy fail on the 0/1 knapsack?":
        "Porque é que o guloso falha na mochila 0/1?",
    "The weights cannot be put in order": "Os pesos não podem ser ordenados",
    "A locally best item can block a better combination of lighter items":
        "Um item melhor localmente pode bloquear uma combinação melhor de itens mais leves",
    "The values are too small to compare": "Os valores são pequenos demais para comparar",
    "It needs a priority queue to work at all": "Precisa de uma fila de prioridade para funcionar",
    "Taking the best density first can fill the bag in a way that no later item can improve.":
        "Tomar primeiro a melhor densidade pode encher o saco de forma que nenhum item posterior melhore.",
    "What is the first step of activity selection?":
        "Qual é o primeiro passo da seleção de atividades?",
    "Sort the activities by starting time": "Ordenar as atividades pela hora de início",
    "Sort the activities by duration": "Ordenar as atividades pela duração",
    "Sort the activities by finishing time": "Ordenar as atividades pela hora de fim",
    "Sort the activities by value": "Ordenar as atividades pelo valor",
    "Finishing earliest leaves the most room for everything that comes after.":
        "Acabar mais cedo deixa mais espaço para tudo o que vem depois.",
    "When does greedy coin change return the fewest coins?":
        "Quando é que o troco guloso devolve o menor número de moedas?",
    "Always, whatever the denominations are": "Sempre, sejam quais forem as denominações",
    "Only when every denomination divides the next": "Só quando cada denominação divide a seguinte",
    "Never; coin change is always dynamic programming": "Nunca; o troco é sempre programação dinâmica",
    "When the smallest fitting coin is always at least as good as any combination below it":
        "Quando a menor moeda que cabe é sempre pelo menos tão boa como qualquer combinação abaixo dela",
    "Canonical systems make the shortcut safe; others need the full table.":
        "Os sistemas canónicos tornam o atalho seguro; os outros precisam da tabela toda.",
    "Split the problem into smaller copies of itself, solve them, and combine the answers":
        "Dividir o problema em cópias menores dele, resolvê-las e combinar as respostas",
    "Take the best local option at every step": "Tomar a melhor opção local em cada passo",
    "Try all possible orders and keep the best": "Tentar todas as ordens possíveis e guardar a melhor",
    "Reduce the problem to a search on a graph": "Reduzir o problema a uma pesquisa num grafo",
    "The three phases - divide, conquer, combine - are the whole shape of the technique.":
        "As três fases — dividir, conquistar, combinar — são a forma toda da técnica.",
    "What are the three phases of divide and conquer, in order?":
        "Quais são as três fases de dividir para conquistar, por ordem?",
    "Sort, scan, print": "Ordenar, percorrer, imprimir",
    "Divide, conquer, combine": "Dividir, conquistar, combinar",
    "Split, hash, reduce": "Dividir, calcular hash, reduzir",
    "Divide, explore, prune": "Dividir, explorar, podar",
    "Exploring and pruning belong to search; divide and conquer solves both halves the same way.":
        "Explorar e podar pertencem à pesquisa; dividir para conquistar resolve as duas metades da mesma forma.",
    "Which classic sort is divide and conquer?": "Que ordenação clássica é dividir para conquistar?",
    "Merge sort splits in half, sorts each half, and merges; the others work in place on the whole sequence.":
        "O merge sort divide a meio, ordena cada metade e junta; as outras trabalham no local sobre a sequência toda.",
    "To choose the pivot element": "Para escolher o elemento pivô",
    "To decide which half to keep": "Para decidir que metade manter",
    "To count the total number of steps": "Para contar o número total de passos",
    "To stop when the piece is small enough to answer directly":
        "Para parar quando a peça é pequena o suficiente para responder diretamente",
    "Without a base case the division never ends; with it, the direct answer is the seed.":
        "Sem caso base a divisão nunca acaba; com ele, a resposta direta é a semente.",
    "What does the combine phase of merge sort do?":
        "O que faz a fase de combinar do merge sort?",
    "Merges two sorted halves into one sorted sequence":
        "Junta duas metades ordenadas numa sequência ordenada",
    "Picks a pivot and partitions around it": "Escolhe um pivô e particiona à volta dele",
    "Swaps neighbouring pairs until sorted": "Troca pares vizinhos até estar ordenado",
    "Counts the elements in each half": "Conta os elementos de cada metade",
    "Both halves are already ordered, so one pass with two pointers produces the whole.":
        "As duas metades já estão ordenadas, por isso uma passagem com dois ponteiros produz o todo.",
    "Why is the merge of two sorted halves linear?":
        "Porque é que a junção de duas metades ordenadas é linear?",
    "Both halves are already the final answer": "As duas metades já são a resposta final",
    "Each step advances the pointer in one of the two halves":
        "Cada passo avança o ponteiro numa das duas metades",
    "The two halves always have the same length": "As duas metades têm sempre o mesmo comprimento",
    "Merging runs on a background thread": "A junção corre numa thread em segundo plano",
    "Every comparison consumes one element, so the number of steps equals the number of elements.":
        "Cada comparação consome um elemento, por isso o número de passos é igual ao número de elementos.",
    "What does the master theorem describe?":
        "O que descreve o teorema mestre?",
    "Which pivot produces the most balanced partition":
        "Que pivô produz a partição mais equilibrada",
    "The maximum depth of any recursion": "A profundidade máxima de qualquer recursão",
    "How the running time of a divide-and-conquer recurrence behaves":
        "Como se comporta o tempo de execução de uma recorrência de dividir para conquistar",
    "How to sort without comparisons": "Como ordenar sem comparações",
    "The recurrence says how the work splits; the theorem turns it into a cost.":
        "A recorrência diz como o trabalho se divide; o teorema transforma-a num custo.",
    "A recurrence of T(n) = 2T(n/2) + O(n) describes the cost of which algorithm?":
        "Uma recorrência T(n) = 2T(n/2) + O(n) descreve o custo de que algoritmo?",
    "Insertion into a sorted array": "Inserção num array ordenado",
    "Naive recursive Fibonacci": "Fibonacci recursivo ingénuo",
    "Two halves plus a linear merge is exactly the merge sort shape.":
        "Duas metades mais uma junção linear é exatamente a forma do merge sort.",
    "What does binary search divide?":
        "O que divide a pesquisa binária?",
    "The range of positions that could still hold the target":
        "O intervalo de posições que ainda podem conter o alvo",
    "The array into two halves that are both searched":
        "O array em duas metades que são ambas pesquisadas",
    "The comparisons into two separate passes": "As comparações em duas passagens separadas",
    "The problem into independent subproblems": "O problema em subproblemas independentes",
    "Only one half survives each step, which is where the logarithm comes from.":
        "Só uma metade sobrevive a cada passo, e é daí que vem o logaritmo.",
    "Which computation is done by square-and-multiply?":
        "Que cálculo é feito por quadrado-e-multiplica?",
    "A square root to many decimal places": "Uma raiz quadrada com muitas casas decimais",
    "A large power with a logarithmic number of multiplications":
        "Uma potência grande com um número logarítmico de multiplicações",
    "A test for whether a number is a perfect square": "Um teste para saber se um número é quadrado perfeito",
    "A count of the divisors of a number": "Uma contagem dos divisores de um número",
    "Halving the exponent each squaring is divide and conquer applied to arithmetic.":
        "Dividir o expoente a meio em cada quadrado é dividir para conquistar aplicado à aritmética.",
    "What does modular exponentiation avoid?":
        "O que evita a exponenciação modular?",
    "Negative exponents": "Expoentes negativos",
    "The need for the base to be prime": "A necessidade de a base ser prima",
    "Numbers that grow beyond any useful size during the calculation":
        "Números que crescem para lá de qualquer tamanho útil durante o cálculo",
    "Division by zero": "Divisão por zero",
    "The modulus is applied at every step, so the operands never leave a fixed range.":
        "O módulo é aplicado em cada passo, por isso os operandos nunca saem de um intervalo fixo.",
    "What is the closest pair of points problem?":
        "O que é o problema do par de pontos mais próximo?",
    "Grouping the points by their coordinates": "Agrupar os pontos pelas suas coordenadas",
    "Finding a pair whose distance equals a given value":
        "Encontrar um par cuja distância é igual a um valor dado",
    "Counting how many pairs share an x coordinate": "Contar quantos pares partilham a coordenada x",
    "Finding the two nearest points among a set in the plane":
        "Encontrar os dois pontos mais próximos de um conjunto no plano",
    "The clever part is the combine: only a narrow strip beside the dividing line needs checking.":
        "A parte engenhosa é a combinação: só uma faixa estreita junto à linha de divisão precisa de verificação.",
    "What makes the combine step of closest pair work?":
        "O que faz funcionar a fase de combinar do par mais próximo?",
    "Only points within the current best distance of the dividing line need checking":
        "Só os pontos a menos da melhor distância atual da linha de divisão precisam de verificação",
    "Both halves are re-sorted by y on every merge": "As duas metades são reordenadas por y em cada junção",
    "Every pair is compared one final time": "Todos os pares são comparados uma última vez",
    "The points are rounded to integers": "Os pontos são arredondados para inteiros",
    "Better than the best half-pair is impossible outside the strip, so the strip is all the combine sees.":
        "Melhor do que o melhor par de uma metade é impossível fora da faixa, por isso a faixa é tudo o que a combinação vê.",
    "What does inversion counting measure?":
        "O que mede a contagem de inversões?",
    "How many times each value appears": "Quantas vezes cada valor aparece",
    "How far a sequence is from being sorted, counted in pairs that are out of order":
        "Quão longe uma sequência está de estar ordenada, contada em pares fora de ordem",
    "The number of distinct values": "O número de valores distintos",
    "The length of the longest run": "O comprimento da maior sequência",
    "Each inversion is a pair that a sort would have to swap relative to each other.":
        "Cada inversão é um par que uma ordenação teria de trocar entre si.",
    "Which sort's combine step can count inversions as it runs?":
        "A fase de combinar de que ordenação pode contar inversões enquanto corre?",
    "Counting sort by key alone": "Counting sort só pela chave",
    "While merging, every element taken from the right half before the left one is an inversion.":
        "Ao juntar, cada elemento tirado da metade direita antes de um da esquerda é uma inversão.",
    "What is tail recursion?": "O que é recursão de cauda?",
    "A recursion that calls itself twice": "Uma recursão que se chama duas vezes",
    "A recursion with no base case": "Uma recursão sem caso base",
    "A recursion that only works on lists": "Uma recursão que só funciona com listas",
    "A recursion whose last action is the recursive call, so no work waits for it to return":
        "Uma recursão cuja última ação é a chamada recursiva, por isso nenhum trabalho espera pelo retorno",
    "Nothing is pending, so the current frame can be replaced instead of stacked.":
        "Nada está pendente, por isso o frame atual pode ser substituído em vez de empilhado.",
    "Why can a compiler turn tail recursion into a loop?":
        "Porque é que um compilador pode transformar recursão de cauda num ciclo?",
    "No pending work remains, so the stack frame can be reused":
        "Não resta trabalho pendente, por isso o frame da pilha pode ser reutilizado",
    "It detects the pattern and caches the answer": "Deteta o padrão e guarda a resposta em cache",
    "The recursion is bounded by a constant": "A recursão é limitada por uma constante",
    "Each call is independent of the previous one": "Cada chamada é independente da anterior",
    "A loop that updates the parameters expresses exactly the same steps.":
        "Um ciclo que atualiza os parâmetros exprime exatamente os mesmos passos.",
    "What separates greedy from dynamic programming?":
        "O que separa o guloso da programação dinâmica?",
    "Greedy is recursive and dynamic programming is not":
        "O guloso é recursivo e a programação dinâmica não",
    "Greedy commits to each choice; dynamic programming keeps every viable choice alive":
        "O guloso compromete-se com cada escolha; a programação dinâmica mantém viva cada escolha viável",
    "Dynamic programming always runs faster": "A programação dinâmica é sempre mais rápida",
    "Greedy needs the input sorted and dynamic programming does not":
        "O guloso precisa da entrada ordenada e a programação dinâmica não",
    "One decision per step versus one table per subproblem: that is the whole difference.":
        "Uma decisão por passo contra uma tabela por subproblema: é toda a diferença.",
    "When is divide and conquer the wrong tool?":
        "Quando é dividir para conquistar a ferramenta errada?",
    "When the input is too large to sort": "Quando a entrada é grande demais para ordenar",
    "When the answer is a single number": "Quando a resposta é um só número",
    "When the subproblems share pieces, so the same work is done twice":
        "Quando os subproblemas partilham peças, por isso o mesmo trabalho é feito duas vezes",
    "When the combine step is cheap": "Quando a fase de combinar é barata",
    "Shared pieces mean overlapping subproblems, which is the case for dynamic programming instead.":
        "Peças partilhadas significam subproblemas sobrepostos, que é o caso da programação dinâmica.",
    "What does the recursion tree show?": "O que mostra a árvore de recursão?",
    "The exact number of comparisons at runtime": "O número exato de comparações em execução",
    "The order in which values are printed": "A ordem em que os valores são impressos",
    "The memory layout of the call stack": "A disposição da memória da pilha de chamadas",
    "The size of each subproblem and how the work is distributed across the levels":
        "O tamanho de cada subproblema e como o trabalho se distribui pelos níveis",
    "The tree turns the recurrence into a picture: cost per level times number of levels.":
        "A árvore transforma a recorrência numa imagem: custo por nível vezes número de níveis.",
    "Which problem is the greedy classic with deadlines?":
        "Que problema é o clássico guloso com prazos?",
    "Choosing jobs by profit, each before its deadline":
        "Escolher trabalhos pelo lucro, cada um antes do seu prazo",
    "Running the shortest job last": "Correr o trabalho mais curto no fim",
    "Giving every job the same time slice": "Dar a cada trabalho a mesma fatia de tempo",
    "Starting every job at the same time": "Começar todos os trabalhos ao mesmo tempo",
    "Pick the best job that still fits a free slot before its deadline; the slot, not the order, is the resource.":
        "Escolhe o melhor trabalho que ainda cabe num lugar livre antes do prazo; o recurso é o lugar, não a ordem.",
    "What does a fractional knapsack allow that a 0/1 knapsack does not?":
        "O que permite a mochila fracionária que a 0/1 não permite?",
    "Taking the items in any order": "Levar os itens em qualquer ordem",
    "Taking part of an item": "Levar parte de um item",
    "Skipping the lightest item": "Saltar o item mais leve",
    "Carrying more than the capacity": "Levar mais do que a capacidade",
    "Fractions make the density order safe: taking the best density first never blocks a better whole.":
        "As frações tornam a ordem por densidade segura: tomar primeiro a melhor densidade nunca bloqueia um todo melhor.",
}
