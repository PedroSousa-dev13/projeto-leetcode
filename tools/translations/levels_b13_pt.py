"""Traducoes do nivel 13 (complexidade e Big-O) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 13: meta ----
    "Complexity & Big-O": "Complexidade e Big-O",
    "Halving Steps": "Passos a Dividir por Dois",
    "Read n and print how many times you can halve it before it reaches 0 or below. Start at n, replace it with n // 2 each step, and count the steps. This is the shape of a binary search.":
        "Lê n e imprime quantas vezes o podes dividir por dois até chegar a 0 ou menos. Começa em n, substitui-o por n // 2 em cada passo e conta os passos. É a forma de uma pesquisa binária.",
    "Count before or after halving, but be consistent.":
        "Conta antes ou depois de dividir, mas sê coerente.",
    "n = 1 needs one step; n = 0 needs none.":
        "n = 1 precisa de um passo; n = 0 não precisa de nenhum.",
    "Pair Count": "Contagem de Pares",
    "Read n and print how many unordered pairs of distinct items you can form from n items. This is the work done by a loop that compares every item with every later item.":
        "Lê n e imprime quantos pares não ordenados de itens distintos podes formar com n itens. É o trabalho de um ciclo que compara cada item com todos os seguintes.",
    "Each pair is chosen once, so divide the ordered count by two.":
        "Cada par é escolhido uma vez, por isso divide a contagem ordenada por dois.",
    "With n = 3 there are three pairs.": "Com n = 3 há três pares.",
    "Sum of Squares": "Soma de Quadrados",
    "Read n and print 1^2 + 2^2 + ... + n^2. A loop would take n steps; there is a closed formula that takes a constant number of operations, which is the whole point of Big-O.":
        "Lê n e imprime 1^2 + 2^2 + ... + n^2. Um ciclo levaria n passos; há uma fórmula fechada com um número constante de operações, e é esse o ponto do Big-O.",
    "The closed form is n(n + 1)(2n + 1) / 6.": "A fórmula fechada é n(n + 1)(2n + 1) / 6.",
    "Use a 64-bit integer: n = 1000 gives a result above a billion.":
        "Usa um inteiro de 64 bits: n = 1000 dá um resultado acima de mil milhões.",

    # ---- conceitos ----
    "What does Big-O notation describe about an algorithm?":
        "O que descreve a notação Big-O sobre um algoritmo?",
    "How its cost grows as the input grows":
        "Como o seu custo cresce à medida que a entrada cresce",
    "How many lines of code it has": "Quantas linhas de código tem",
    "How fast the computer is": "Quão rápido é o computador",
    "How much memory the process uses at start-up":
        "Quanta memória o processo usa ao arrancar",
    "Big-O describes growth, not seconds: it answers 'if n doubles, what happens to the work?'.":
        "O Big-O descreve o crescimento, não os segundos: responde a «se n duplica, o que acontece ao trabalho?».",
    "An algorithm runs in O(1). What does that mean?":
        "Um algoritmo corre em O(1). O que significa?",
    "It always takes one second": "Leva sempre um segundo",
    "The work does not depend on the input size": "O trabalho não depende do tamanho da entrada",
    "It runs exactly one instruction": "Corre exatamente uma instrução",
    "It only works on one element": "Só funciona com um elemento",
    "O(1) means constant work: the input can be ten or ten million items and the cost is the same.":
        "O(1) significa trabalho constante: a entrada pode ter dez ou dez milhões de itens e o custo é o mesmo.",
    "What is the cost of reading one element by index from an array?":
        "Qual é o custo de ler um elemento por índice num array?",
    "Indexing computes an address directly, so one element costs the same regardless of array length.":
        "Indexar calcula um endereço diretamente, por isso um elemento custa o mesmo independentemente do comprimento.",
    "What is the cost of a single loop that visits every element of a list of n items?":
        "Qual é o custo de um único ciclo que visita todos os elementos de uma lista com n itens?",
    "The work is proportional to n: twice the items, twice the visits.":
        "O trabalho é proporcional a n: o dobro dos itens, o dobro das visitas.",
    "What is the cost of two nested loops, each running n times over the same list?":
        "Qual é o custo de dois ciclos encadeados, cada um a correr n vezes sobre a mesma lista?",
    "O(2n)": "O(2n)",
    "The inner loop runs n times for each of the n outer steps, so the total is n times n.":
        "O ciclo interior corre n vezes por cada um dos n passos exteriores, por isso o total é n vezes n.",
    "What is the cost of two separate loops over the same list, one after the other?":
        "Qual é o custo de dois ciclos separados sobre a mesma lista, um a seguir ao outro?",
    "O(2n^2)": "O(2n^2)",
    "Sequential loops add up: n + n = 2n, and constants are dropped, leaving O(n).":
        "Os ciclos sequenciais somam-se: n + n = 2n, e as constantes caem, ficando O(n).",
    "What is the running time of binary search on a sorted array?":
        "Qual é o tempo de execução da pesquisa binária num array ordenado?",
    "Each step discards half of what is left, so the number of steps is the number of times you can halve n.":
        "Cada passo descarta metade do que resta, por isso o número de passos é o número de vezes que podes dividir n por dois.",
    "What is the cost of a loop that halves its counter every step, such as while n > 0: n = n // 2?":
        "Qual é o custo de um ciclo que divide o contador por dois em cada passo, como while n > 0: n = n // 2?",
    "O(n/2)": "O(n/2)",
    "Halving reaches zero in about log2(n) steps: 1000 items need roughly 10 halvings.":
        "Dividir por dois chega a zero em cerca de log2(n) passos: 1000 itens precisam de cerca de 10 divisões.",
    "What is the running time of merge sort?":
        "Qual é o tempo de execução do merge sort?",
    "It splits the input log n times and merges n items at each level, giving n log n.":
        "Divide a entrada log n vezes e junta n itens em cada nível, o que dá n log n.",
    "What is the running time of bubble sort in its usual form?":
        "Qual é o tempo de execução do bubble sort na sua forma habitual?",
    "Every element is compared with every other element, so the work grows with the square of the input.":
        "Cada elemento é comparado com todos os outros, por isso o trabalho cresce com o quadrado da entrada.",
    "What is the average cost of looking up a key in a hash map?":
        "Qual é o custo médio de procurar uma chave num hash map?",
    "The hash computes the bucket directly; the average case does not scan the other keys.":
        "O hash calcula o balde diretamente; o caso médio não percorre as outras chaves.",
    "Which of these grows fastest as n becomes large?":
        "Qual destes cresce mais depressa quando n fica grande?",
    "Exponential growth dwarfs every polynomial: each extra element doubles the work.":
        "O crescimento exponencial ofusca todos os polinómios: cada elemento extra duplica o trabalho.",
    "Which of these grows slowest as n becomes large?":
        "Qual destes cresce mais devagar quando n fica grande?",
    "Constant work never grows at all; everything else increases with n.":
        "O trabalho constante nunca cresce; tudo o resto aumenta com n.",
    "For large n, which is better?": "Para n grande, qual é melhor?",
    "Fewer steps at scale means a faster program; log n is the smallest of the three that still grows.":
        "Menos passos à escala significa um programa mais rápido; log n é o menor dos três que ainda cresce.",
    "3n + 5 simplifies to which Big-O class?":
        "3n + 5 simplifica-se para que classe Big-O?",
    "O(3n)": "O(3n)",
    "O(5)": "O(5)",
    "Constants are dropped: multiplying every step by 3 does not change the shape of the growth.":
        "As constantes caem: multiplicar cada passo por 3 não muda a forma do crescimento.",
    "n^2 + n simplifies to which Big-O class?":
        "n^2 + n simplifica-se para que classe Big-O?",
    "O(n^3)": "O(n^3)",
    "The largest term dominates; when n is a million, n^2 is a million times bigger than n.":
        "O maior termo domina; quando n é um milhão, n^2 é um milhão de vezes maior do que n.",
    "Which class describes T(n) = 2T(n/2) + n, two recursive calls on half the input plus linear work?":
        "Que classe descreve T(n) = 2T(n/2) + n, duas chamadas recursivas sobre metade da entrada mais trabalho linear?",
    "Two halves with linear merge work at each of the log n levels gives n log n - the merge sort shape.":
        "Duas metades com junção linear em cada um dos log n níveis dá n log n — a forma do merge sort.",
    "Which class describes T(n) = T(n - 1) + 1, one recursive call on n - 1 plus constant work?":
        "Que classe descreve T(n) = T(n - 1) + 1, uma chamada recursiva sobre n - 1 mais trabalho constante?",
    "Subtracting one instead of halving means n calls before the base case: the chain is linear.":
        "Subtrair um em vez de dividir por dois significa n chamadas antes do caso base: a cadeia é linear.",
    "How much extra space does copying a list of n items into a new list need?":
        "Quanto espaço extra precisa copiar uma lista de n itens para uma lista nova?",
    "The copy holds one extra slot per element, so the memory grows with the input.":
        "A cópia guarda um lugar extra por elemento, por isso a memória cresce com a entrada.",
    "How much extra space does reversing a list in place, with a temporary variable, need?":
        "Quanto espaço extra precisa inverter uma lista no local, com uma variável temporária?",
    "Only a couple of variables are needed no matter how long the list is.":
        "Só são precisas umas duas variáveis, por mais comprida que a lista seja.",
    "Why is an O(2^n) algorithm usually unusable for n = 50?":
        "Porque é que um algoritmo O(2^n) é normalmente inútil para n = 50?",
    "The number of steps is astronomically large": "O número de passos é astronomicamente grande",
    "It needs too much source code": "Precisa de código-fonte a mais",
    "It cannot be compiled": "Não pode ser compilado",
    "It uses too many variables": "Usa variáveis a mais",
    "2^50 is about a quadrillion steps; no machine finishes that in a human lifetime.":
        "2^50 são cerca de mil biliões de passos; nenhuma máquina acaba isso numa vida humana.",
    "Roughly how many steps does an O(n^2) algorithm take for n = 1000?":
        "Aproximadamente quantos passos dá um algoritmo O(n^2) com n = 1000?",
    "One thousand": "Mil",
    "One million": "Um milhão",
    "Ten thousand": "Dez mil",
    "One billion": "Mil milhões",
    "n^2 with n = 1000 is 1000 x 1000 = 1 000 000 - noticeable but still fast.":
        "n^2 com n = 1000 é 1000 x 1000 = 1 000 000 — nota-se, mas ainda é rápido.",
    "Which pair is ordered from cheaper to more expensive?":
        "Que par está ordenado do mais barato para o mais caro?",
    "O(n), O(log n), O(1)": "O(n), O(log n), O(1)",
    "O(n^2), O(n), O(log n)": "O(n^2), O(n), O(log n)",
    "O(log n), O(n), O(n^2)": "O(log n), O(n), O(n^2)",
    "O(1), O(n^2), O(n)": "O(1), O(n^2), O(n)",
    "Growth order runs constant, logarithmic, linear, n log n, quadratic, exponential.":
        "A ordem de crescimento vai de constante, logarítmica, linear, n log n, quadrática a exponencial.",
    "Doubling the input of an O(n) algorithm does what to the work?":
        "Duplicar a entrada de um algoritmo O(n) faz o que ao trabalho?",
    "It stays the same": "Fica igual",
    "It quadruples": "Quadruplica",
    "It grows by one": "Cresce em um",
    "It doubles": "Duplica",
    "Linear means proportional: twice the input, twice the work.":
        "Linear significa proporcional: o dobro da entrada, o dobro do trabalho.",
    "Doubling the input of an O(n^2) algorithm does what to the work?":
        "Duplicar a entrada de um algoritmo O(n^2) faz o que ao trabalho?",
    "It grows by two": "Cresce em dois",
    "The input is squared, so doubling n multiplies the work by four.":
        "A entrada é elevada ao quadrado, por isso duplicar n multiplica o trabalho por quatro.",
    "What must be true before binary search can be used?":
        "O que tem de ser verdade antes de usar a pesquisa binária?",
    "The data must be unique": "Os dados têm de ser únicos",
    "The data must be sorted": "Os dados têm de estar ordenados",
    "The data must be numbers": "Os dados têm de ser números",
    "The data must fit in memory twice": "Os dados têm de caber duas vezes na memória",
    "Discarding half only works if the order tells you which half to keep.":
        "Descartar metade só funciona se a ordem disser qual metade manter.",
    "Linear search finds the element at the first position. What is its best case?":
        "A pesquisa linear encontra o elemento na primeira posição. Qual é o melhor caso?",
    "The best case is a single comparison; Big-O usually quotes the worst case, which is O(n).":
        "O melhor caso é uma só comparação; o Big-O cita normalmente o pior caso, que é O(n).",
    "Linear search never finds the element. What is its worst case?":
        "A pesquisa linear nunca encontra o elemento. Qual é o pior caso?",
    "Every element is inspected once before the answer is known.":
        "Todos os elementos são inspecionados uma vez antes de se saber a resposta.",
    "Appending to a dynamic array is described as amortized O(1). What does amortized mean?":
        "Acrescentar a um array dinâmico é descrito como O(1) amortizado. O que significa amortizado?",
    "Occasional expensive resizes averaged over many cheap appends":
        "Redimensionamentos caros ocasionais, em média diluídos por muitos acrescentos baratos",
    "The operation is always instant": "A operação é sempre instantânea",
    "The array never resizes": "O array nunca redimensiona",
    "The operation is O(n) every time": "A operação é O(n) de cada vez",
    "Most appends are constant; the rare resize copies everything, and the average over many appends stays constant.":
        "A maioria dos acrescentos é constante; o redimensionamento raro copia tudo e a média por muitos acrescentos fica constante.",
    "Two algorithms solve the same problem: O(n log n) and O(n^2). For small n they feel the same. Why prefer the first?":
        "Dois algoritmos resolvem o mesmo problema: O(n log n) e O(n^2). Para n pequeno parecem iguais. Porque preferir o primeiro?",
    "It always uses less memory": "Usa sempre menos memória",
    "Its cost grows far more slowly as the input grows":
        "O seu custo cresce muito mais devagar à medida que a entrada cresce",
    "It has fewer lines of code": "Tem menos linhas de código",
    "It never needs sorting": "Nunca precisa de ordenação",
    "At n = 10 000 the difference is roughly 130 000 steps against 100 000 000.":
        "Com n = 10 000 a diferença é de cerca de 130 000 passos contra 100 000 000.",
}
