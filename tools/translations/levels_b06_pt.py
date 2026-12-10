"""Traducoes do nivel 6 (listas e arrays) nos cinco ficheiros de lingua.

Uma entrada por frase inglesa; codigo e saidas ficam iguais. As frases que o
gerador deixou quebradas em ingles ("1(ordinal-suffix)", "Adding all 0 values
gives 0.") estao traduzidas pela leitura correta e anotadas em
TRANSLATION-ISSUES.md, para corrigir a fonte depois.
"""

STRINGS = {
    # ---- nivel 6: meta (igual nas cinco linguagens) ----
    "Lists & Arrays": "Listas e Arrays",
    "Handle a whole group of numbers at once.":
        "Trata um grupo inteiro de números de uma vez.",
    "Sum a Whole Line": "Somar a Linha Toda",
    "Read a line with several numbers separated by spaces and print their sum.":
        "Lê uma linha com vários números separados por espaços e imprime a soma.",
    "Biggest of the Line": "O Maior da Linha",
    "Read a line with several numbers separated by spaces and print the largest one.":
        "Lê uma linha com vários números separados por espaços e imprime o maior.",
    "Keep the biggest number seen so far as you go.":
        "Vai guardando o maior número visto até ao momento.",
    "Count Above Ten": "Contar Acima de Dez",
    "Read a line with several numbers separated by spaces and print how many of them are greater than 10.":
        "Lê uma linha com vários números separados por espaços e imprime quantos são maiores que 10.",
    "Count only the numbers that pass the test.":
        "Conta só os números que passam no teste.",
    "Greater than 10, not 10 itself.":
        "Maior que 10, não o próprio 10.",

    # ---- COMUM: frases repetidas nas varias linguagens ----
    "Read the slot at that zero-based index.":
        "Lê a posição desse índice, que começa em zero.",
    "Collections and arrays are zero-indexed: the first position is 0.":
        "As coleções e os arrays começam em zero: a primeira posição é 0.",
    "With int[] a = {10, 20, 30}, what is a[0]?":
        "Com int[] a = {10, 20, 30}, quanto é a[0]?",
    "With int[] a = {10, 20, 30}, what is a[1]?":
        "Com int[] a = {10, 20, 30}, quanto é a[1]?",
    "With int[] a = {10, 20, 30}, what is a[2]?":
        "Com int[] a = {10, 20, 30}, quanto é a[2]?",
    "With int[] a = {4, 8, 12}, what is the sum of the elements?":
        "Com int[] a = {4, 8, 12}, qual é a soma dos elementos?",
    "With int[] a = {4, 8, 12}, which element is the largest?":
        "Com int[] a = {4, 8, 12}, qual elemento é o maior?",
    "With int[] a = {2, 5, 9, 1}, what is the sum of the elements?":
        "Com int[] a = {2, 5, 9, 1}, qual é a soma dos elementos?",
    "With int[] a = {2, 5, 9, 1}, which element is the largest?":
        "Com int[] a = {2, 5, 9, 1}, qual elemento é o maior?",
    "With int[] a = {-5, 3, -2}, how many elements are negative?":
        "Com int[] a = {-5, 3, -2}, quantos elementos são negativos?",
    "With int[] a = {0, -1, -7}, how many elements are negative?":
        "Com int[] a = {0, -1, -7}, quantos elementos são negativos?",
    "With int[] a = {2, 4, 6}, what is the sum of the even elements?":
        "Com int[] a = {2, 4, 6}, qual é a soma dos elementos pares?",
    "With int[] a = {1, 3, 5, 7}, what is the sum of the even elements?":
        "Com int[] a = {1, 3, 5, 7}, qual é a soma dos elementos pares?",
    "What is a[0] after int[] a = {3, 1, 2};?":
        "Quanto vale a[0] depois de int[] a = {3, 1, 2};?",
    "What does new int[5] fill the array with?":
        "Com que valores o new int[5] enche o array?",
    "What happens when you read a[5] of a 5-element array?":
        "O que acontece quando lês a[5] de um array de 5 elementos?",
    "It returns 0": "Devolve 0",
    "It wraps around": "Dá a volta",
    "Which loop visits every element of an array?":
        "Que ciclo visita todos os elementos de um array?",
    "How do you change a[0] to 9?":
        "Como mudas a[0] para 9?",
    "a[0] = 9; stores 9 in the first slot; a[1] would be the second.":
        "O a[0] = 9; guarda 9 na primeira posição; a[1] seria a segunda.",
    "Index 1 (zero-based) holds 2, which is what gets printed.":
        "O índice 1 (a contar de zero) tem 2, que é o que fica impresso.",
    "Index 2 (zero-based) holds 3, which is what gets printed.":
        "O índice 2 (a contar de zero) tem 3, que é o que fica impresso.",
    "Which is the largest valid index of a 10-element array?":
        "Qual é o maior índice válido de um array de 10 elementos?",
    "Indexes start at 0 and end at length-1, so the last valid index is the length minus one.":
        "Os índices vão de 0 a comprimento-1, por isso o último índice válido é o comprimento menos um.",
    "How do you create an array with the values 1, 2 and 3?":
        "Como crias um array com os valores 1, 2 e 3?",
    "Curly braces with the values initialise the array: int[] a = {1, 2, 3};":
        "As chavetas com os valores inicializam o array: int[] a = {1, 2, 3};",
    "What is wrong with int[] a = new int[3]; a[3] = 1;?":
        "O que está errado em int[] a = new int[3]; a[3] = 1;?",
    "It creates a 4-element array": "Cria um array de 4 elementos",
    "How do you sum every element of int[] a = {1, 2, 3}?":
        "Como somas todos os elementos de int[] a = {1, 2, 3}?",
    "b is another name for the same array, so changing b[i] also changes a[i]; reading a back gives 9.":
        "O b é outro nome para o mesmo array, por isso mudar b[i] também muda a[i]; ler a dá 9.",
    "A new numeric array is filled with the default value 0.":
        "Um array numérico novo fica cheio com o valor por omissão 0.",
    "The number of elements": "O número de elementos",
    "The last index": "O último índice",
    "Returns a new sorted array": "Devolve um novo array ordenado",

    # ---- C++ ----
    "Read until the input ends, keeping a running total.":
        "Lê até a entrada acabar, mantendo o total corrente.",
    "Fix the Biggest of the Line": "Corrige o Maior da Linha",
    "The program reports 0 whenever every number on the line is negative. Repair it.":
        "O programa dá 0 sempre que todos os números da linha são negativos. Corrige-o.",
    "What value does the accumulator start at?":
        "Com que valor começa o acumulador?",
    "A maximum needs a starting point below every input.":
        "Um máximo precisa de um ponto de partida abaixo de qualquer entrada.",
    "With int a[] = {10, 20, 30}, what is a[0]?":
        "Com int a[] = {10, 20, 30}, quanto é a[0]?",
    "With int a[] = {10, 20, 30}, what is a[1]?":
        "Com int a[] = {10, 20, 30}, quanto é a[1]?",
    "With int a[] = {10, 20, 30}, what is a[2]?":
        "Com int a[] = {10, 20, 30}, quanto é a[2]?",
    "With int a[3] = {1, 2, 3}, what is the index of the last element?":
        "Com int a[3] = {1, 2, 3}, qual é o índice do último elemento?",
    "The last index is always size-1 (the first index is 0).":
        "O último índice é sempre tamanho-1 (o primeiro índice é 0).",
    "What is the index of the first item of a C++ array?":
        "Qual é o índice do primeiro elemento de um array C++?",
    "What do uninitialised local int arrays contain?":
        "O que contêm os arrays locais de int não inicializados?",
    "Whatever was in memory (garbage)":
        "O que estava na memória (lixo)",
    "Local arrays are not initialised: they hold whatever was in that memory.":
        "Os arrays locais não são inicializados: ficam com o que estava nessa memória.",
    "With int a[] = {4, 8, 12}, what is the sum of the elements?":
        "Com int a[] = {4, 8, 12}, qual é a soma dos elementos?",
    "Adding the three values 4 + 8 + 12 gives 24.":
        "Somar os três valores 4 + 8 + 12 dá 24.",
    "With int a[] = {4, 8, 12}, which element is the largest?":
        "Com int a[] = {4, 8, 12}, qual elemento é o maior?",
    "Comparing the values, 12 is the largest.":
        "Comparando os valores, 12 é o maior.",
    "With int a[] = {2, 5, 9, 1}, what is the sum of the elements?":
        "Com int a[] = {2, 5, 9, 1}, qual é a soma dos elementos?",
    "Adding the four values 2 + 5 + 9 + 1 gives 17.":
        "Somar os quatro valores 2 + 5 + 9 + 1 dá 17.",
    "With int a[] = {2, 5, 9, 1}, which element is the largest?":
        "Com int a[] = {2, 5, 9, 1}, qual elemento é o maior?",
    "Comparing the values, 9 is the largest.":
        "Comparando os valores, 9 é o maior.",
    "A range-based for visits every element without an index.":
        "Um for por intervalo visita todos os elementos sem índice.",
    "How do you declare an array of 5 integers?":
        "Como declaras um array de 5 inteiros?",
    "C++ declares the size in brackets: int a[5];":
        "C++ declara o tamanho entre parênteses retos: int a[5];",
    "What does std::vector<int> v; v.push_back(4); do?":
        "O que faz std::vector<int> v; v.push_back(4);?",
    "Overwrites the first element": "Substitui o primeiro elemento",
    "Adds 4 to the end of the vector": "Acrescenta 4 ao fim do vetor",
    "How do you get the number of elements of a vector?":
        "Como obténs o número de elementos de um vetor?",
    "v.size() returns the number of elements; sizeof measures bytes.":
        "O v.size() devolve o número de elementos; o sizeof mede bytes.",
    "How do you sum every element of int a[] = {1, 2} with a loop?":
        "Como somas todos os elementos de int a[] = {1, 2} com um ciclo?",
    "Why prefer std::vector over a C-style array?":
        "Porque preferir std::vector a um array à moda de C?",
    "It is faster to type": "É mais rápido de escrever",
    "It can grow and knows its size": "Pode crescer e sabe o seu tamanho",
    "It cannot be indexed": "Não pode ser indexado",
    "With int a[] = {-5, 3, -2}, how many elements are negative?":
        "Com int a[] = {-5, 3, -2}, quantos elementos são negativos?",
    "Only -5 and -2 are below zero, so the count is 2.":
        "Só -5 e -2 estão abaixo de zero, por isso a contagem é 2.",
    "With int a[] = {0, -1, -7}, how many elements are negative?":
        "Com int a[] = {0, -1, -7}, quantos elementos são negativos?",
    "Only -1 and -7 are below zero, so the count is 2.":
        "Só -1 e -7 estão abaixo de zero, por isso a contagem é 2.",
    "With int a[] = {2, 4, 6}, what is the sum of the even elements?":
        "Com int a[] = {2, 4, 6}, qual é a soma dos elementos pares?",
    "With int a[] = {1, 3, 5, 7}, what is the sum of the even elements?":
        "Com int a[] = {1, 3, 5, 7}, qual é a soma dos elementos pares?",
    "The assignment replaces only that slot, and the following cout reads it back: 9.":
        "A atribuição substitui só essa posição e o cout seguinte lê-a de volta: 9.",
    "How do you sum every element of int a[] = {1, 2, 3}?":
        "Como somas todos os elementos de int a[] = {1, 2, 3}?",
    "What is a[0] after int a[] = {3, 1, 2};?":
        "Quanto vale a[0] depois de int a[] = {3, 1, 2};?",
    "Index 0 of {3, 1, 2} holds 3.":
        "O índice 0 de {3, 1, 2} tem 3.",
    "What does sizeof(a) / sizeof(a[0]) give for an array?":
        "O que dá sizeof(a) / sizeof(a[0]) num array?",
    "The size in bytes": "O tamanho em bytes",
    "push_back appends the element to the end of the vector.":
        "O push_back acrescenta o elemento ao fim do vetor.",

    # ---- C# ----
    "With int[] a = {1, 2, 3}, what is a.Length?":
        "Com int[] a = {1, 2, 3}, quanto é a.Length?",
    "length is the number of elements in the array.":
        "O length é o número de elementos do array.",
    "What is the index of the first item of a C# array?":
        "Qual é o índice do primeiro elemento de um array C#?",
    "new int[5] zeroes every element: all five slots start at 0.":
        "O new int[5] põe zero em todos os elementos: as cinco posições começam em 0.",
    "Index 5 is outside a 5-element array (valid indexes are 0..4), so the runtime throws IndexOutOfRangeException.":
        "A posição 5 está fora de um array de 5 elementos (os índices válidos são 0..4), por isso o runtime lança IndexOutOfRangeException.",
    "foreach walks every element of the array for you.":
        "O foreach percorre todos os elementos do array por ti.",
    "How do you add an item to a List<int>?":
        "Como acrescentas um item a uma List<int>?",
    "Add inserts the value at the end of the list; Push does not exist for List<T>.":
        "O Add insere o valor no fim da lista; o Push não existe em List<T>.",
    "Which property gives the number of items in a List<T>?":
        "Que propriedade dá o número de itens de uma List<T>?",
    "Count is the List<T> property holding the number of items.":
        "O Count é a propriedade da List<T> que guarda o número de itens.",
    "How do you print every element of int[] a = {1, 2}?":
        "Como imprimes todos os elementos de int[] a = {1, 2}?",
    "What does Array.Sort do?":
        "O que faz o Array.Sort?",
    "Sorts the array in place": "Ordena o array no próprio sítio",
    "Array.Sort orders the elements in place, from smallest to largest.":
        "O Array.Sort ordena os elementos no próprio sítio, do menor para o maior.",
    "Length gives the number of elements (3), and the extra value is added to it: 4.":
        "O Length dá o número de elementos (3) e o valor extra é somado a ele: 4.",
}

# --- FIM (nao remover) ---
