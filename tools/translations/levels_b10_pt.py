"""Traducoes do nivel 10 (ordenacao e pesquisa) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 10: meta ----
    "Sorting & Searching": "Ordenação e Pesquisa",
    "Order data and find things fast: built-in sorts, binary search and the complexity behind them.":
        "Ordena dados e encontra coisas depressa: ordenações nativas, pesquisa binária e a complexidade por trás.",
    "Sort the Line": "Ordenar a Linha",
    "Read a line of integers and print them sorted from smallest to largest, separated by spaces.":
        "Lê uma linha de inteiros e imprime-os por ordem crescente, separados por espaços.",
    "Every language has a built-in sort - use it.":
        "Todas as linguagens têm uma ordenação nativa — usa-a.",
    "Join the sorted values with a single space.":
        "Junta os valores ordenados com um só espaço.",
    "Binary Search": "Pesquisa Binária",
    "Read a sorted line of integers, then one target number. Print the 0-based index of the target, or -1 if it is absent.":
        "Lê uma linha ordenada de inteiros e depois um número alvo. Imprime o índice do alvo (a começar em 0), ou -1 se não existir.",
    "Keep a low and a high index and look at the middle.":
        "Guarda um índice baixo e um alto e olha para o meio.",
    "Halve the range each step: that is why it is fast.":
        "Reduz o intervalo a metade em cada passo: é por isso que é rápido.",
    "Second Largest": "Segundo Maior",
    "Read a line of integers and print the second largest distinct value, or none if there is only one distinct value.":
        "Lê uma linha de inteiros e imprime o segundo maior valor distinto, ou none se só houver um valor distinto.",
    "Duplicates do not count as a second value.":
        "Os repetidos não contam como segundo valor.",
    "Sorting and removing duplicates makes it easy.":
        "Ordenar e remover repetidos torna isto fácil.",
    "Fix the Sort": "Corrigir a Ordenação",
    "The numbers come out in descending order. They should come out ascending. The sort itself is correct — the defect is after it.":
        "Os números saem por ordem decrescente. Deviam sair por ordem crescente. A ordenação está correta — o defeito está depois dela.",
    "Read the output loop, not the sort call.":
        "Lê o ciclo de saída, não a chamada de ordenação.",
    "A descending walk over a sorted array reverses it.":
        "Percorrer um array ordenado de trás para a frente inverte-o.",

    # ---- conceitos ----
    "What is sorting?": "O que é ordenar?",
    "Arranging elements in a defined order":
        "Dispor os elementos numa ordem definida",
    "Removing duplicates": "Remover repetidos",
    "Searching for a value": "Procurar um valor",
    "Copying a collection": "Copiar uma coleção",
    "Ascending is the usual default.": "A ordem crescente é o habitual.",
    "What is the complexity of the best comparison sorts?":
        "Qual é a complexidade das melhores ordenações por comparação?",
    "O(n log n)": "O(n log n)",
    "Comparison-based sorting cannot do better in the worst case.":
        "A ordenação por comparação não consegue melhor no pior caso.",
    "Which sorts are simple but O(n^2) worst case?":
        "Que ordenações são simples mas O(n^2) no pior caso?",
    "Merge sort": "Merge sort",
    "Quick sort": "Quicksort",
    "Bubble, selection and insertion sort":
        "Bubble sort, selection sort e insertion sort",
    "Heap sort": "Heap sort",
    "They are teaching sorts, fine for small data.":
        "São ordenações didáticas, boas para dados pequenos.",
    "Is merge sort stable?": "O merge sort é estável?",
    "Only for numbers": "Só para números",
    "Equal elements keep their relative order.":
        "Os elementos iguais mantêm a ordem relativa.",
    "Is quicksort stable in general?": "O quicksort é estável em geral?",
    "Only in C++": "Só em C++",
    "Only for strings": "Só para textos",
    "Partitioning can reorder equal elements.":
        "A partição pode reordenar elementos iguais.",
    "What does a stable sort preserve?":
        "O que preserva uma ordenação estável?",
    "The original array": "O array original",
    "The relative order of equal elements":
        "A ordem relativa dos elementos iguais",
    "The duplicates": "Os repetidos",
    "The memory usage": "O uso de memória",
    "Sort by one key after another and the last key wins.":
        "Ordena por uma chave e depois por outra e a última chave ganha.",
    "What does binary search require?": "O que exige a pesquisa binária?",
    "A linked list": "Uma lista ligada",
    "A sorted collection": "Uma coleção ordenada",
    "Unique elements": "Elementos únicos",
    "Each step compares the middle element.":
        "Cada passo compara o elemento do meio.",
    "What is the complexity of binary search?":
        "Qual é a complexidade da pesquisa binária?",
    "The range halves each step.": "O intervalo reduz-se a metade em cada passo.",
    "What is the complexity of linear search?":
        "Qual é a complexidade da pesquisa linear?",
    "Every element may need checking.": "Pode ser preciso verificar todos os elementos.",
    "What does binary search do at each step?":
        "O que faz a pesquisa binária em cada passo?",
    "Swaps two elements": "Troca dois elementos",
    "Compares the middle and discards half the range":
        "Compara o meio e descarta metade do intervalo",
    "Sorts the array": "Ordena o array",
    "Hashes the target": "Calcula o hash do alvo",
    "That halving gives the log factor.":
        "Essa divisão em metades dá o fator log.",
    "What is quicksort's worst case?": "Qual é o pior caso do quicksort?",
    "O(n^2), with bad pivot choices": "O(n^2), com más escolhas de pivô",
    "Already sorted input with a first-element pivot is the classic trap.":
        "Entrada já ordenada com o pivô no primeiro elemento é a armadilha clássica.",
    "What is quicksort's average complexity?":
        "Qual é a complexidade média do quicksort?",
    "Good pivots split the array roughly in half.":
        "Bons pivôs dividem o array mais ou menos a meio.",
    "Which sort is usually fastest in practice for arrays?":
        "Que ordenação é normalmente mais rápida na prática com arrays?",
    "Quicksort (or introsort, its hybrid)": "Quicksort (ou introsort, o seu híbrido)",
    "Bubble sort": "Bubble sort",
    "Selection sort": "Selection sort",
    "Insertion sort": "Insertion sort",
    "Good constants and cache behaviour.":
        "Bons fatores constantes e bom uso da cache.",
    "What is an in-place sort?": "O que é uma ordenação in-place?",
    "One that sorts the original only": "Uma que ordena só o original",
    "One that uses O(1) extra memory": "Uma que usa O(1) de memória extra",
    "One that prints the result": "Uma que imprime o resultado",
    "One that copies the input": "Uma que copia a entrada",
    "It rearranges the elements inside the array.":
        "Reorganiza os elementos dentro do array.",
    "Which sort is in-place?": "Que ordenação é in-place?",
    "Counting sort": "Counting sort",
    "Radix sort": "Radix sort",
    "Merge sort needs an auxiliary array.":
        "O merge sort precisa de um array auxiliar.",
    "Which sort needs O(n) extra memory?":
        "Que ordenação precisa de O(n) de memória extra?",
    "It merges into a temporary buffer.": "Junta num buffer temporário.",
    "What is a comparator?": "O que é um comparador?",
    "A function that decides the order of two elements":
        "Uma função que decide a ordem de dois elementos",
    "A counter of comparisons": "Um contador de comparações",
    "A type of loop": "Um tipo de ciclo",
    "A sorted array": "Um array ordenado",
    "Custom order, e.g. by length or descending.":
        "Ordem à escolha, por exemplo por comprimento ou decrescente.",
    "Why sort before searching many times?":
        "Porque ordenar antes de procurar muitas vezes?",
    "Sorting is free": "Ordenar é grátis",
    "Binary search only works on sorted data, and it is much faster":
        "A pesquisa binária só funciona com dados ordenados, e é muito mais rápida",
    "It removes duplicates": "Remove repetidos",
    "Searching needs hashing": "A pesquisa precisa de hashing",
    "One sort, many O(log n) searches.":
        "Uma ordenação, muitas procuras O(log n).",
    "When is a set better than a sorted list for lookups?":
        "Quando é um conjunto melhor do que uma lista ordenada para procuras?",
    "Always": "Sempre",
    "When you do not need order: membership is O(1) on average":
        "Quando não precisas de ordem: a pertença é O(1) em média",
    "Sets trade order for speed.": "Os conjuntos trocam a ordem pela velocidade.",
    "Which sort is best for nearly-sorted data?":
        "Que ordenação é melhor para dados quase ordenados?",
    "Quick sort with a random pivot": "Quicksort com pivô aleatório",
    "Insertion sort - it approaches O(n)": "Insertion sort — aproxima-se de O(n)",
    "Few elements are out of place.": "Poucos elementos estão fora do lugar.",
    "What does counting sort require?":
        "O que exige o counting sort?",
    "A small range of integer keys": "Um intervalo pequeno de chaves inteiras",
    "A comparator": "Um comparador",
    "A hash function": "Uma função de hash",
    "A tree": "Uma árvore",
    "It counts occurrences per value.": "Conta as ocorrências por valor.",
    "Why is bubble sort rarely used in practice?":
        "Porque é que o bubble sort é raramente usado na prática?",
    "It is unstable": "É instável",
    "It is O(n^2) with many swaps": "É O(n^2) com muitas trocas",
    "It needs extra memory": "Precisa de memória extra",
    "It only works on strings": "Só funciona com textos",
    "Fine only for tiny inputs.": "Só serve para entradas minúsculas.",
    "What is the lower bound argument for comparison sorting?":
        "Qual é o argumento do limite inferior para a ordenação por comparação?",
    "Arrays are slow": "Os arrays são lentos",
    "Swaps are expensive": "As trocas são caras",
    "With n items there are n! orders, and log2(n!) is O(n log n)":
        "Com n itens há n! ordens, e log2(n!) é O(n log n)",
    "Recursion is required": "A recursão é obrigatória",
    "Each comparison distinguishes two groups of orders.":
        "Cada comparação distingue dois grupos de ordens.",
    "What does heap sort guarantee?": "O que garante o heap sort?",
    "Stability": "Estabilidade",
    "O(n) best case": "O(n) no melhor caso",
    "Less memory than quicksort": "Menos memória do que o quicksort",
    "O(n log n) worst case, in place": "O(n log n) no pior caso, in-place",
    "A heap gives predictable performance.": "Um heap dá desempenho previsível.",

    # ---- C++ ----
    "Is std::sort stable?": "O std::sort é estável?",
    "No - use std::stable_sort if you need stability":
        "Não — usa std::stable_sort se precisares de estabilidade",
    "Only for integers": "Só para inteiros",
    "Only in C++20": "Só em C++20",
    "std::sort is introsort and does not preserve the order of equal elements; std::stable_sort does.":
        "O std::sort é introsort e não preserva a ordem dos elementos iguais; o std::stable_sort preserva.",
    "What does std::sort take as arguments?":
        "O que recebe o std::sort como argumentos?",
    "The array only": "Só o array",
    "Two iterators (begin/end), plus an optional comparator":
        "Dois iteradores (início/fim), mais um comparador opcional",
    "A comparator only": "Só um comparador",
    "A size only": "Só um tamanho",
    "It sorts the half-open range.": "Ordena o intervalo semiaberto.",
    "What does std::lower_bound return on a sorted range?":
        "O que devolve std::lower_bound num intervalo ordenado?",
    "The last element not greater than the value":
        "O último elemento não maior do que o valor",
    "The middle element": "O elemento do meio",
    "The first element not less than the value":
        "O primeiro elemento não menor do que o valor",
    "The count of matches": "A contagem de correspondências",
    "It gives the insertion point.": "Dá o ponto de inserção.",
    "What does std::find do?": "O que faz o std::find?",
    "A binary search": "Uma pesquisa binária",
    "A sort": "Uma ordenação",
    "A hash lookup": "Uma procura por hash",
    "A linear search over a range, returning an iterator":
        "Uma pesquisa linear num intervalo, que devolve um iterador",
    "It works on unsorted data, O(n).": "Funciona com dados desordenados, O(n).",
    "Which container keeps its elements sorted automatically?":
        "Que contentor mantém os elementos ordenados automaticamente?",
    "std::set keeps the elements ordered on every insertion, so iteration is always sorted.":
        "O std::set mantém os elementos ordenados em cada inserção, por isso a iteração sai sempre ordenada.",
    "What is the complexity of std::sort?":
        "Qual é a complexidade do std::sort?",
    "O(n log n) worst case (introsort)": "O(n log n) no pior caso (introsort)",
    "O(n^2) always": "O(n^2) sempre",
    "The introsort hybrid guarantees it.": "O híbrido introsort garante-o.",

    # ---- C# ----
    "What does Array.Sort(arr) return?": "O que devolve Array.Sort(arr)?",
    "Nothing - it sorts the array in place": "Nada — ordena o array no próprio local",
    "A new array": "Um novo array",
    "The smallest element": "O menor elemento",
    "The number of swaps": "O número de trocas",
    "Use OrderBy for a new sequence.": "Usa OrderBy para uma nova sequência.",
    "Is Array.Sort stable?": "O Array.Sort é estável?",
    "No - do not rely on equal elements keeping order":
        "Não — não contes com os elementos iguais a manter a ordem",
    "Use OrderBy (stable) if you need stability.":
        "Usa OrderBy (estável) se precisares de estabilidade.",
    "What does Array.BinarySearch require?": "O que exige Array.BinarySearch?",
    "A hash set": "Um hash set",
    "Unique values": "Valores únicos",
    "An even length": "Comprimento par",
    "It returns the index or a negative complement.":
        "Devolve o índice ou o complemento negativo.",
    "What does Enumerable.OrderBy return?": "O que devolve Enumerable.OrderBy?",
    "It sorts the list in place": "Ordena a lista no local",
    "It returns the first element": "Devolve o primeiro elemento",
    "It returns a dictionary": "Devolve um dicionário",
    "A new sorted sequence (lazy)": "Uma nova sequência ordenada (preguiçosa)",
    "OrderBy returns a new lazy sequence and leaves the original list untouched.":
        "O OrderBy devolve uma nova sequência preguiçosa e deixa a lista original intacta.",
    "What does a negative result from Array.BinarySearch mean?":
        "O que significa um resultado negativo de Array.BinarySearch?",
    "The element is absent; its complement is the insertion point":
        "O elemento falta; o complemento é o ponto de inserção",
    "The element is last": "O elemento é o último",
    "The element is first": "O elemento é o primeiro",
    "The array was unsorted": "O array estava desordenado",
    "The bitwise complement of a negative result gives the insertion point the missing element would take.":
        "O complemento bit a bit de um resultado negativo dá o ponto de inserção que o elemento em falta ocuparia.",
    "How does List<T>.Sort() sort?": "Como ordena List<T>.Sort()?",
    "A copy": "Uma cópia",
    "In place, using the default comparer": "No local, com o comparador por omissão",
    "Only strings": "Só textos",
    "Only ascending without a comparer option":
        "Só por ordem crescente, sem opção de comparador",
    "Pass a Comparison<T> for custom order.":
        "Passa uma Comparison<T> para ordem à escolha.",

    # ---- Java ----
    "What does Arrays.sort(nums) do for an int[]?":
        "O que faz Arrays.sort(nums) num int[]?",
    "Sorts in place, ascending": "Ordena no local, por ordem crescente",
    "Returns a new array": "Devolve um novo array",
    "Removes duplicates": "Remove repetidos",
    "Primitives use a dual-pivot quicksort variant.":
        "Os tipos primitivos usam uma variante de quicksort com pivô duplo.",
    "Is Arrays.sort for objects stable?": "O Arrays.sort é estável em objetos?",
    "Yes - objects are sorted with Timsort": "Sim — os objetos são ordenados com Timsort",
    "Only for Strings": "Só para Strings",
    "Only for Integer": "Só para Integer",
    "Primitives use quicksort, objects use Timsort.":
        "Os primitivos usam quicksort, os objetos usam Timsort.",
    "What does Arrays.binarySearch require?":
        "O que exige Arrays.binarySearch?",
    "The array sorted ascending": "O array ordenado por ordem crescente",
    "The result is undefined otherwise.": "Caso contrário o resultado é indefinido.",
    "What does Collections.sort(list) do?":
        "O que faz Collections.sort(list)?",
    "Returns a new list": "Devolve uma nova lista",
    "Only works on arrays": "Só funciona com arrays",
    "Sorts the list in place using natural order":
        "Ordena a lista no local pela ordem natural",
    "Use a Comparator for custom order.":
        "Usa um Comparator para ordem à escolha.",
    "Can you sort an int[] in descending order directly with Arrays.sort?":
        "Podes ordenar um int[] por ordem decrescente diretamente com Arrays.sort?",
    "No - sort ascending then reverse, or box to Integer[] with a comparator":
        "Não — ordena crescente e inverte, ou converte para Integer[] com um comparador",
    "Yes with -1 as argument": "Sim, com -1 como argumento",
    "Yes, Arrays.sortDesc": "Sim, Arrays.sortDesc",
    "Only in Java 21": "Só no Java 21",
    "Primitive arrays have no comparator overload.":
        "Os arrays de primitivos não têm sobrecarga com comparador.",
    "What does list.sort(Comparator.reverseOrder()) do?":
        "O que faz list.sort(Comparator.reverseOrder())?",
    "Sorts ascending": "Ordena crescente",
    "Sorts the list from largest to smallest": "Ordena a lista do maior para o menor",
    "Sorts by hash": "Ordena pelo hash",
    "A comparator defines the order.": "Um comparador define a ordem.",

    # ---- Python ----
    "What does list.sort() return?": "O que devolve list.sort()?",
    "None - it sorts in place": "None — ordena no local",
    "A new sorted list": "Uma nova lista ordenada",
    "Use sorted() when you want a new list.":
        "Usa sorted() quando queres uma nova lista.",
    "What does sorted(nums, reverse=True) do?":
        "O que faz sorted(nums, reverse=True)?",
    "Sorts in place": "Ordena no local",
    "Returns a new list sorted from largest to smallest":
        "Devolve uma nova lista do maior para o menor",
    "Returns a set": "Devolve um conjunto",
    "sorted never modifies the input.": "O sorted nunca modifica a entrada.",
    "What does sorted(words, key=len) sort by?":
        "Por que ordena sorted(words, key=len)?",
    "The first character": "Pelo primeiro caractere",
    "The last character": "Pelo último caractere",
    "The length of each word": "Pelo comprimento de cada palavra",
    "Alphabetically": "Alfabeticamente",
    "key maps each element to its sort value.":
        "O key mapeia cada elemento para o valor de ordenação.",
    "Which module provides binary search helpers?":
        "Que módulo dá funções de pesquisa binária?",
    "math": "math",
    "itertools": "itertools",
    "functools": "functools",
    "bisect": "bisect",
    "The bisect module provides bisect_left and bisect_right for binary search on sorted lists.":
        "O módulo bisect dá bisect_left e bisect_right para pesquisa binária em listas ordenadas.",
    "Is Python's sorted() stable?": "O sorted() do Python é estável?",
    "Yes - it uses Timsort": "Sim — usa Timsort",
    "Only with key=": "Só com key=",
    "Timsort is stable by design: equal elements keep their order.":
        "O Timsort é estável por desenho: os elementos iguais mantêm a ordem.",
    "How does nums = sorted(nums) differ from nums.sort()?":
        "Como difere nums = sorted(nums) de nums.sort()?",
    "Nothing, they are the same": "Nada, são iguais",
    "The first rebinds a new list, the second mutates in place":
        "O primeiro liga uma nova lista, o segundo altera no local",
    "The first is faster always": "O primeiro é sempre mais rápido",
    "The second returns a list": "O segundo devolve uma lista",
    "Both order the values, only sort() changes the original.":
        "Ambos ordenam os valores; só o sort() muda o original.",

    # ---- Rust ----
    "Ordering data and finding values fast: built-in sorts, binary search and complexity.":
        "Ordenar dados e encontrar valores depressa: ordenações nativas, pesquisa binária e complexidade.",
    "sort orders the Vec in place.": "O sort ordena o Vec no local.",
    "join turns the values into one line with single spaces.":
        "O join transforma os valores numa linha com um só espaço.",
    "Halve the range each step.": "Reduz o intervalo a metade em cada passo.",
    "Sort, dedup, then take the element before the last.":
        "Ordena, remove repetidos e toma o elemento antes do último.",
    "sort needs a mutable Vec and orders it from smallest to largest.":
        "O sort precisa de um Vec mutável e ordena-o do menor para o maior.",
    "What does sort_by take?": "O que recebe o sort_by?",
    "A key": "Uma chave",
    "A comparator closure": "Uma closure comparadora",
    "A number": "Um número",
    "sort_by compares two elements and returns an Ordering.":
        "O sort_by compara dois elementos e devolve um Ordering.",
    "What does sort_by_key take?": "O que recebe o sort_by_key?",
    "A target value": "Um valor alvo",
    "A closure that extracts the key to compare":
        "Uma closure que extrai a chave a comparar",
    "An index": "Um índice",
    "sort_by_key compares the keys produced by the closure instead of the elements themselves.":
        "O sort_by_key compara as chaves produzidas pela closure em vez dos próprios elementos.",
    "Is Vec::sort stable?": "O Vec::sort é estável?",
    "No, it may reorder equals": "Não, pode reordenar os iguais",
    "Only in release builds": "Só em builds release",
    "Yes, equal elements keep their relative order":
        "Sim, os elementos iguais mantêm a ordem relativa",
    "The stable sort costs a little memory but preserves the order of equal elements.":
        "A ordenação estável custa um pouco de memória mas preserva a ordem dos elementos iguais.",
    "What does sort_unstable do differently?":
        "O que faz o sort_unstable de diferente?",
    "It may reorder equal elements but is often faster":
        "Pode reordenar os elementos iguais mas muitas vezes é mais rápido",
    "It sorts descending": "Ordena decrescente",
    "It sorts strings only": "Só ordena textos",
    "It returns a new Vec": "Devolve um novo Vec",
    "Without the stability guarantee the algorithm can use less memory and skip work.":
        "Sem a garantia de estabilidade o algoritmo pode usar menos memória e evitar trabalho.",
    "What does binary_search require of the slice?":
        "O que exige o binary_search da slice?",
    "That it has no duplicates": "Que não tenha repetidos",
    "That it is sorted": "Que esteja ordenada",
    "That it is mutable": "Que seja mutável",
    "That it is a Vec": "Que seja um Vec",
    "Binary search relies on the ordering to discard half of the range at each step.":
        "A pesquisa binária apoia-se na ordem para descartar metade do intervalo em cada passo.",
    "What does slice.binary_search(&x) return?":
        "O que devolve slice.binary_search(&x)?",
    "Option<usize>": "Option<usize>",
    "Result<usize, usize>": "Result<usize, usize>",
    "Ok holds the index when found; Err holds the insertion point when absent.":
        "O Ok guarda o índice quando encontra; o Err guarda o ponto de inserção quando falta.",
    "Each step halves the remaining range.":
        "Cada passo reduz o intervalo restante a metade.",
    "What is the typical complexity of a comparison sort?":
        "Qual é a complexidade típica de uma ordenação por comparação?",
    "Comparison sorts such as merge sort and the standard sort run in O(n log n).":
        "Ordenações por comparação como o merge sort e a ordenação padrão correm em O(n log n).",
    "In the worst case every element must be inspected.":
        "No pior caso é preciso inspecionar todos os elementos.",
    "What is the best case of linear search?":
        "Qual é o melhor caso da pesquisa linear?",
    "O(1), when the first element matches": "O(1), quando o primeiro elemento coincide",
    "Finding the target immediately ends the scan.":
        "Encontrar o alvo termina logo a pesquisa.",
    "What does v.reverse() do?": "O que faz v.reverse()?",
    "Returns a reversed copy": "Devolve uma cópia invertida",
    "Reverses the order in place": "Inverte a ordem no local",
    "reverse flips the Vec without comparing elements.":
        "O reverse inverte o Vec sem comparar elementos.",
    "What does v.sort() return?": "O que devolve v.sort()?",
    "A new Vec": "Um novo Vec",
    "sort works in place and returns the unit type.":
        "O sort trabalha no local e devolve o tipo unit.",
    "Which method handles f64 values that may contain NaN?":
        "Que método trata valores f64 que podem ter NaN?",
    "sort() directly": "sort() diretamente",
    "sort_by with partial_cmp and a fallback":
        "sort_by com partial_cmp e um valor de recurso",
    "dedup": "dedup",
    "f64 has no total order because of NaN, so a custom comparator is needed.":
        "O f64 não tem ordem total por causa do NaN, por isso é preciso um comparador próprio.",
    "What does dedup after sorting remove?":
        "O que remove o dedup depois de ordenar?",
    "Every duplicate value": "Todos os valores repetidos",
    "Sorting puts equal values side by side, so dedup removes them all in one pass.":
        "Ordenar põe os valores iguais lado a lado, por isso o dedup remove-os numa só passagem.",
    "When binary_search returns Err(i), what is i?":
        "Quando binary_search devolve Err(i), o que é i?",
    "The index of the nearest value": "O índice do valor mais próximo",
    "The first duplicate": "O primeiro repetido",
    "The position where the value would be inserted": "A posição onde o valor seria inserido",
    "The slice stays sorted if the value is inserted at that position.":
        "A slice fica ordenada se o valor for inserido nessa posição.",
    "What are the three steps of merge sort?":
        "Quais são os três passos do merge sort?",
    "Split, sort each half, merge": "Dividir, ordenar cada metade, juntar",
    "Partition, pivot, recurse": "Particionar, pivô, recorrer",
    "Scan, swap, stop": "Percorrer, trocar, parar",
    "Hash, bucket, collect": "Hash, balde, juntar",
    "The merge of two sorted halves is linear, which gives the O(n log n) total.":
        "A junção de duas metades ordenadas é linear, o que dá O(n log n) no total.",
    "What is a pivot in quicksort?": "O que é um pivô no quicksort?",
    "The first index": "O primeiro índice",
    "The value that partitions the other elements": "O valor que divide os outros elementos",
    "The sorted result": "O resultado ordenado",
    "The largest value": "O maior valor",
    "Elements smaller and larger than the pivot go to opposite sides.":
        "Os elementos menores e maiores do que o pivô vão para lados opostos.",
    "Which sort is stable: merge sort or quicksort?":
        "Que ordenação é estável: merge sort ou quicksort?",
    "Neither": "Nenhuma",
    "Both": "Ambas",
    "Merge sort keeps equal elements in order; the usual quicksort does not.":
        "O merge sort mantém a ordem dos elementos iguais; o quicksort habitual não.",
    "When can a search stop early in a sorted list?":
        "Quando pode uma pesquisa parar antes do fim numa lista ordenada?",
    "Only at the end": "Só no fim",
    "Only with duplicates": "Só com repetidos",
    "When the current value passes the target": "Quando o valor atual ultrapassa o alvo",
    "Once the values are larger than the target, the rest cannot contain it.":
        "Quando os valores passam a ser maiores do que o alvo, o resto já não o pode conter.",
    "What does the two-pointer technique need to work?":
        "O que precisa a técnica dos dois ponteiros para funcionar?",
    "Ordered data": "Dados ordenados",
    "Recursion": "Recursão",
    "A stack": "Uma pilha",
    "Moving the left or right pointer only makes sense when the order is known.":
        "Mover o ponteiro esquerdo ou o direito só faz sentido quando a ordem é conhecida.",
    "How do you find the minimum and maximum in one pass?":
        "Como encontras o mínimo e o máximo numa só passagem?",
    "Sort first": "Ordena primeiro",
    "Track both while scanning": "Segue ambos durante a passagem",
    "Use binary search": "Usa pesquisa binária",
    "Use two nested loops": "Usa dois ciclos encadeados",
    "A single scan can keep the smallest and largest seen so far.":
        "Uma só passagem pode guardar o menor e o maior vistos até ali.",
    "What does v.iter().max() return?": "O que devolve v.iter().max()?",
    "Option<&T>": "Option<&T>",
    "A panic on an empty Vec": "Um pânico num Vec vazio",
    "max returns None for an empty iterator and Some otherwise.":
        "O max devolve None num iterador vazio e Some caso contrário.",
    "Which sort is usually fastest on nearly sorted data?":
        "Que ordenação é normalmente mais rápida em dados quase ordenados?",
    "Quicksort with a bad pivot": "Quicksort com um pivô mau",
    "An adaptive sort such as the standard one": "Uma ordenação adaptativa como a padrão",
    "Modern standard sorts detect existing order and reduce the work.":
        "As ordenações padrão modernas detetam a ordem existente e reduzem o trabalho.",
    "How do you get the second largest distinct value?":
        "Como obténs o segundo maior valor distinto?",
    "Sort and remove duplicates, then take the one before last":
        "Ordena e remove repetidos, depois toma o penúltimo",
    "Take the last element": "Toma o último elemento",
    "Use binary_search": "Usa binary_search",
    "Sum the values": "Soma os valores",
    "Removing duplicates makes the previous position the second distinct value.":
        "Remover repetidos faz da posição anterior o segundo valor distinto.",
    "With duplicates, which index does binary_search return?":
        "Com repetidos, que índice devolve o binary_search?",
    "Always the first": "Sempre o primeiro",
    "Any matching index": "Qualquer índice correspondente",
    "Always the last": "Sempre o último",
    "It fails": "Falha",
    "The standard binary search does not promise which duplicate it finds.":
        "A pesquisa binária padrão não promete qual repetido encontra.",
    "What is quicksort's worst-case complexity?":
        "Qual é a complexidade do pior caso do quicksort?",
    "A consistently bad pivot splits the data into one large and one empty part.":
        "Um pivô sempre mau divide os dados numa parte grande e numa vazia.",
    "What extra memory does merge sort need?":
        "Que memória extra precisa o merge sort?",
    "The merge step needs a temporary buffer for the combined output.":
        "A junção precisa de um buffer temporário para a saída combinada.",
    "Why is binary search fast?": "Porque é que a pesquisa binária é rápida?",
    "It halves the range at each step": "Reduz o intervalo a metade em cada passo",
    "It checks every element": "Verifica todos os elementos",
    "It uses a hash": "Usa um hash",
    "It sorts while searching": "Ordena enquanto procura",
    "Halving turns n elements into about log2(n) steps.":
        "Dividir em metades reduz n elementos a cerca de log2(n) passos.",
    "What does sort_by(|a, b| b.cmp(a)) produce?":
        "O que produz sort_by(|a, b| b.cmp(a))?",
    "Ascending order": "Ordem crescente",
    "Descending order": "Ordem decrescente",
    "No change": "Nada muda",
    "Reversing the comparator reverses the order.":
        "Inverter o comparador inverte a ordem.",
}
