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
    "Reading index 5 of a 5-element array throws ArrayIndexOutOfBoundsException.": "Ler o índice 5 de um array com 5 elementos lança ArrayIndexOutOfBoundsException.",
    "Index 5 is past the end of the array: undefined behaviour, not a safe read.": "O índice 5 está fora do array: comportamento indefinido, não uma leitura segura.",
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
    # ---- Java ----
    "With int[] a = {1, 2, 3}, what is a.length?":
        "Com int[] a = {1, 2, 3}, quanto é a.length?",
    "What is the index of the first item of a Java array?":
        "Qual é o índice do primeiro elemento de um array Java?",
    "Random numbers": "Números aleatórios",
    "A for-each loop (for (int x : a)) visits every element without an index.":
        "Um ciclo for-each (for (int x : a)) visita todos os elementos sem índice.",
    "Each index": "Cada índice",
    "Each element in turn": "Cada elemento, um a um",
    "What does a.length return for arrays?":
        "O que devolve a.length nos arrays?",
    "length is the number of elements in the array, not the last index.":
        "O length é o número de elementos do array, não o último índice.",
    "A for-each loop prints each element in turn without index arithmetic.":
        "Um ciclo for-each imprime cada elemento, um a um, sem contas de índice.",
    "What does Arrays.sort do?":
        "O que faz o Arrays.sort?",
    "Arrays.sort orders the elements in place, from smallest to largest.":
        "O Arrays.sort ordena os elementos no próprio sítio, do menor para o maior.",
    "What does a for-each loop over an array give you?":
        "O que te dá um ciclo for-each sobre um array?",
    "The loop variable holds each element value, one at a time.":
        "A variável do ciclo guarda o valor de cada elemento, um de cada vez.",

    # ---- Python ----
    "Fix the Sum": "Corrige a Soma",
    "This program should add every number on the line, but the total is always short. Find the defect and repair it.":
        "Este programa devia somar todos os números da linha, mas o total fica sempre curto. Encontra o defeito e corrige-o.",
    "Count how many values the slice keeps.":
        "Conta quantos valores a fatia guarda.",
    "A slice starting at 1 drops one element.":
        "Uma fatia a começar em 1 perde um elemento.",
    "With nums = [10, 20, 30], what is nums[0]?":
        "Com nums = [10, 20, 30], quanto é nums[0]?",
    "Arrays are zero-indexed, so index 0 holds the 1(ordinal-suffix) value: 10.":
        "As listas começam em zero, por isso a posição 0 tem o primeiro valor: 10.",
    "With nums = [10, 20, 30], what is nums[1]?":
        "Com nums = [10, 20, 30], quanto é nums[1]?",
    "Arrays are zero-indexed, so index 1 holds the 2(ordinal-suffix) value: 20.":
        "As listas começam em zero, por isso a posição 1 tem o segundo valor: 20.",
    "With nums = [10, 20, 30], what is nums[2]?":
        "Com nums = [10, 20, 30], quanto é nums[2]?",
    "Arrays are zero-indexed, so index 2 holds the 3(ordinal-suffix) value: 30.":
        "As listas começam em zero, por isso a posição 2 tem o terceiro valor: 30.",
    "With nums = [5, 10, 15], what is len(nums)?":
        "Com nums = [5, 10, 15], quanto é len(nums)?",
    "Applying the built-in over the list gives 3.":
        "Aplicar a função pronta à lista dá 3.",
    "With nums = [5, 10, 15], what is sum(nums)?":
        "Com nums = [5, 10, 15], quanto é sum(nums)?",
    "Applying the built-in over the list gives 30.":
        "Aplicar a função pronta à lista dá 30.",
    "With nums = [5, 10, 15], what is max(nums)?":
        "Com nums = [5, 10, 15], quanto é max(nums)?",
    "Applying the built-in over the list gives 15.":
        "Aplicar a função pronta à lista dá 15.",
    "With nums = [1, 2, 3, 4], what is len(nums)?":
        "Com nums = [1, 2, 3, 4], quanto é len(nums)?",
    "Applying the built-in over the list gives 4.":
        "Aplicar a função pronta à lista dá 4.",
    "With nums = [1, 2, 3, 4], what is sum(nums)?":
        "Com nums = [1, 2, 3, 4], quanto é sum(nums)?",
    "Applying the built-in over the list gives 10.":
        "Aplicar a função pronta à lista dá 10.",
    "With nums = [1, 2, 3, 4], what is max(nums)?":
        "Com nums = [1, 2, 3, 4], quanto é max(nums)?",
    "With nums = [7], what is len(nums)?":
        "Com nums = [7], quanto é len(nums)?",
    "Applying the built-in over the list gives 1.":
        "Aplicar a função pronta à lista dá 1.",
    "With nums = [7], what is sum(nums)?":
        "Com nums = [7], quanto é sum(nums)?",
    "Applying the built-in over the list gives 7.":
        "Aplicar a função pronta à lista dá 7.",
    "With nums = [7], what is max(nums)?":
        "Com nums = [7], quanto é max(nums)?",
    "With nums = [1, 2, 3], what happens when you read nums[3]?":
        "Com nums = [1, 2, 3], o que acontece quando lês nums[3]?",
    "A 3-element list has indexes 0-2, so nums[3] is out of range and raises IndexError.":
        "Uma lista de 3 elementos tem os índices 0-2, por isso nums[3] está fora do intervalo e lança IndexError.",
    "How do you add the number 4 to the end of nums = [1, 2, 3]?":
        "Como acrescentas o número 4 ao fim de nums = [1, 2, 3]?",
    "append adds one element to the end of a list; add and push do not exist in Python.":
        "O append acrescenta um elemento ao fim da lista; o add e o push não existem em Python.",
    "What is the index of the first item of a Python list?":
        "Qual é o índice do primeiro elemento de uma lista Python?",
    "nums[0] = 9 replaces the first element, so the list becomes [9, 2, 3].":
        "O nums[0] = 9 substitui o primeiro elemento, por isso a lista fica [9, 2, 3].",
    "sort() orders the list in place from smallest to largest: [1, 2, 3].":
        "O sort() ordena a lista no próprio sítio, do menor para o maior: [1, 2, 3].",
    "reverse() flips the order of the elements in place, so the list prints backwards.":
        "O reverse() inverte a ordem dos elementos no próprio sítio, por isso a lista sai ao contrário.",
    "What does 2 in [1, 2, 3] return?":
        "O que devolve 2 in [1, 2, 3]?",
    "in tests membership: True when the value appears among the elements.":
        "O in testa pertença: é True quando o valor aparece entre os elementos.",
    "range(N) generates N values, so the list built from it has that many items: 3.":
        "O range(N) gera N valores, por isso a lista feita a partir dele tem essa quantidade de itens: 3.",
    "With nums = [5, 10, 15, 20], what does sum(1 for x in nums if x > 10) return?":
        "Com nums = [5, 10, 15, 20], o que devolve sum(1 for x in nums if x > 10)?",
    "Only the values above 10 qualify; there are 2 of them, each contributing 1, so the generator sums to 2.":
        "Só os valores acima de 10 contam; são 2, cada um contribuindo com 1, por isso o gerador soma 2.",
    "Each append adds to the end, so 3 and 4 are appended to [1, 2].":
        "Cada append acrescenta ao fim, por isso 3 e 4 ficam depois de [1, 2].",
    "sorted(nums) returns a new list in ascending order: [1, 2, 3].":
        "O sorted(nums) devolve uma lista nova por ordem crescente: [1, 2, 3].",
    "pop() removes the last element, so [1, 2, 3] becomes [1, 2].":
        "O pop() remove o último elemento, por isso [1, 2, 3] fica [1, 2].",
    "With nums = [-5, 3, -2], how many are negative?":
        "Com nums = [-5, 3, -2], quantos são negativos?",
    "Count the values below zero: there are 2.":
        "Conta os valores abaixo de zero: são 2.",
    "With nums = [0, -1, -7], how many are negative?":
        "Com nums = [0, -1, -7], quantos são negativos?",
    "With nums = [2, 4, 6], what is the sum of the even numbers?":
        "Com nums = [2, 4, 6], qual é a soma dos números pares?",
    "Adding only the even values (2, 4, 6) gives 12.":
        "Somar só os valores pares (2, 4, 6) dá 12.",
    "With nums = [1, 3, 5, 7], what is the sum of the even numbers?":
        "Com nums = [1, 3, 5, 7], qual é a soma dos números pares?",
    "What does 3 in [1, 2, 3, 4] return?":
        "O que devolve 3 in [1, 2, 3, 4]?",
    "What does [1, 2, 3].index(2) return?":
        "O que devolve [1, 2, 3].index(2)?",
    "index returns the zero-based position of the value in the list.":
        "O index devolve a posição do valor na lista, a contar de zero.",

    # ---- Rust ----
    "Collections in Rust: arrays, Vec, slices, iteration and the common operations.":
        "Coleções em Rust: arrays, Vec, fatias, iteração e as operações do dia a dia.",
    "split_whitespace ignores any run of spaces and newlines.":
        "O split_whitespace ignora qualquer sequência de espaços e de mudanças de linha.",
    "parse each part and let sum add them.":
        "Faz parse de cada parte e deixa o sum somá-las.",
    "Parse the line into numbers.":
        "Faz parse da linha em números.",
    "The iterator has a max method.":
        "O iterador tem um método max.",
    "filter keeps only the values that pass the test.":
        "O filter guarda só os valores que passam no teste.",
    "10 itself does not count.":
        "O próprio 10 não conta.",
    "Which Rust type is a growable list?":
        "Que tipo de Rust é uma lista que cresce?",
    "Vec<T> owns a heap buffer and can grow or shrink at runtime.":
        "O Vec<T> é dono de um buffer no heap e pode crescer ou encolher em execução.",
    "Which type is a fixed-size array?":
        "Que tipo é um array de tamanho fixo?",
    "An array [T; N] has its length in the type and lives inline.":
        "Um array [T; N] tem o comprimento no tipo e vive no próprio sítio.",
    "What does vec![1, 2, 3] create?":
        "O que cria vec![1, 2, 3]?",
    "A slice": "Uma fatia",
    "A set": "Um conjunto",
    "A Vec with three elements": "Um Vec com três elementos",
    "An array": "Um array",
    "The vec! macro builds a Vec containing the listed values.":
        "A macro vec! constrói um Vec com os valores listados.",
    "let v = vec![10, 20, 30]; What is v[1]?":
        "let v = vec![10, 20, 30]; Quanto é v[1]?",
    "A panic": "Um pânico",
    "Vec indexing is zero-based, so index 1 holds the second value.":
        "A indexação do Vec começa em zero, por isso a posição 1 tem o segundo valor.",
    "What happens when you read v[5] on a three-element Vec?":
        "O que acontece quando lês v[5] num Vec de três elementos?",
    "It returns None": "Devolve None",
    "It grows the Vec": "Aumenta o Vec",
    "The index operator panics on an out-of-bounds index.":
        "O operador de índice entra em pânico quando o índice está fora do intervalo.",
    "Which call returns an Option instead of panicking on a bad index?":
        "Que chamada devolve um Option em vez de entrar em pânico com um índice inválido?",
    "get returns Some(&T) or None and never panics on a bad index.":
        "O get devolve Some(&T) ou None e nunca entra em pânico com um índice inválido.",
    "What does v.len() return?":
        "O que devolve v.len()?",
    "The capacity": "A capacidade",
    "The byte size": "O tamanho em bytes",
    "len is the number of elements currently stored.":
        "O len é o número de elementos guardados neste momento.",
    "How do you append a value to a Vec?":
        "Como acrescentas um valor a um Vec?",
    "push appends to the end and is the standard way to grow a Vec.":
        "O push acrescenta ao fim e é a forma normal de fazer crescer um Vec.",
    "What does v.pop() return?":
        "O que devolve v.pop()?",
    "The last element": "O último elemento",
    "pop removes the last element and returns it as an Option.":
        "O pop remove o último elemento e devolve-o como Option.",
    "How do you iterate over a Vec without moving it?":
        "Como percorres um Vec sem o mover?",
    "Iterating over &v borrows each element; for x in v would move the Vec.":
        "Percorrer &v empresta cada elemento; for x in v moveria o Vec.",
    "What does v.iter().sum::<i32>() compute?":
        "O que calcula v.iter().sum::<i32>()?",
    "The product": "O produto",
    "The count": "A contagem",
    "The sum of the elements": "A soma dos elementos",
    "The maximum": "O máximo",
    "sum adds the values produced by the iterator.":
        "O sum soma os valores que o iterador produz.",
    "Which method sorts a Vec in place?":
        "Que método ordena um Vec no próprio sítio?",
    "sort orders the Vec in place and needs a mutable binding.":
        "O sort ordena o Vec no próprio sítio e precisa de uma variável mutável.",
    "What does v.contains(&3) test?":
        "O que testa v.contains(&3)?",
    "Whether the value 3 is in the Vec":
        "Se o valor 3 está no Vec",
    "Whether index 3 exists":
        "Se o índice 3 existe",
    "Whether the Vec has three elements":
        "Se o Vec tem três elementos",
    "Whether v[3] is nonzero":
        "Se v[3] é diferente de zero",
    "contains searches for the value and ignores positions.":
        "O contains procura o valor e ignora as posições.",
    "let mut v = vec![1, 2]; v.push(3); What is v.len()?":
        "let mut v = vec![1, 2]; v.push(3); Quanto é v.len()?",
    "push adds one element to the two that were already there.":
        "O push acrescenta um elemento aos dois que já lá estavam.",
    "What does Vec::with_capacity(10) do?":
        "O que faz Vec::with_capacity(10)?",
    "Creates a Vec with ten zeroes": "Cria um Vec com dez zeros",
    "Creates a fixed array of ten": "Cria um array fixo de dez",
    "Reserves room for ten elements without filling them":
        "Reserva espaço para dez elementos sem os preencher",
    "Sets the length to ten": "Põe o comprimento a dez",
    "with_capacity reserves memory but the length stays zero until values are pushed.":
        "O with_capacity reserva memória, mas o comprimento fica em zero até se fazer push de valores.",
    "What does v.first() return?":
        "O que devolve v.first()?",
    "first returns None for an empty Vec and Some(&T) otherwise.":
        "O first devolve None num Vec vazio e Some(&T) nos outros casos.",
    "What does v.last() return when the Vec is empty?":
        "O que devolve v.last() quando o Vec está vazio?",
    "last is safe and returns None when there is no element.":
        "O last é seguro e devolve None quando não há elemento.",
    "How do you change every element in place?":
        "Como mudas todos os elementos no próprio sítio?",
    "Iterating over &mut v gives mutable borrows of each element.":
        "Percorrer &mut v dá empréstimos mutáveis de cada elemento.",
    "What does v.extend([4, 5]) do?":
        "O que faz v.extend([4, 5])?",
    "Replaces the Vec": "Substitui o Vec",
    "Inserts at the front": "Insere à frente",
    "Appends the items 4 and 5": "Acrescenta os itens 4 e 5",
    "Doubles the capacity": "Duplica a capacidade",
    "extend appends every item produced by the iterator.":
        "O extend acrescenta todos os itens que o iterador produz.",
    "What is a slice &[T]?":
        "O que é uma fatia &[T]?",
    "An owned list": "Uma lista própria",
    "A fixed array on the stack": "Um array fixo na stack",
    "A hash map": "Um mapa hash",
    "A view into a contiguous sequence":
        "Uma vista sobre uma sequência contígua",
    "A slice borrows a range of elements without owning them.":
        "Uma fatia empresta um intervalo de elementos sem os possuir.",
    "What does &v[1..3] produce?":
        "O que produz &v[1..3]?",
    "Two elements, indexes 1 and 2":
        "Dois elementos, os índices 1 e 2",
    "Three elements": "Três elementos",
    "The element at index 3": "O elemento no índice 3",
    "A copy of the Vec": "Uma cópia do Vec",
    "A range excludes its end, so 1..3 covers indexes 1 and 2.":
        "Um intervalo exclui o fim, por isso 1..3 cobre os índices 1 e 2.",
    "What does v.windows(3) iterate over?":
        "Sobre o que percorre v.windows(3)?",
    "Every third element": "Cada terceiro elemento",
    "Overlapping slices of length 3":
        "Fatias sobrepostas de comprimento 3",
    "Three-element chunks without overlap":
        "Blocos de três elementos sem sobreposição",
    "The first three elements": "Os primeiros três elementos",
    "windows slides a fixed-size window one element at a time, so windows overlap.":
        "O windows desliza uma janela de tamanho fixo, um elemento de cada vez, por isso as janelas sobrepõem-se.",
    "What does v.chunks(3) iterate over?":
        "Sobre o que percorre v.chunks(3)?",
    "Overlapping windows": "Janelas sobrepostas",
    "Non-overlapping slices of up to 3":
        "Fatias sem sobreposição, de até 3",
    "Three separate Vecs": "Três Vec separados",
    "chunks cuts the Vec into consecutive pieces that do not overlap.":
        "O chunks corta o Vec em pedaços seguidos que não se sobrepõem.",
    "What does v.dedup() remove?":
        "O que remove v.dedup()?",
    "All duplicates anywhere":
        "Todas as duplicações, em qualquer sítio",
    "Every element": "Todos os elementos",
    "Consecutive duplicates": "Duplicações seguidas",
    "dedup removes neighbours that compare equal; it does not find duplicates far apart.":
        "O dedup remove vizinhos iguais; não encontra duplicações afastadas.",
    "Why sort before dedup when removing all duplicates?":
        "Porque ordenar antes do dedup quando queres remover todas as duplicações?",
    "dedup only removes consecutive duplicates":
        "O dedup só remove duplicações seguidas",
    "dedup is faster on sorted data":
        "O dedup é mais rápido em dados ordenados",
    "sort changes the type": "O sort muda o tipo",
    "dedup requires a sorted Vec to compile":
        "O dedup exige um Vec ordenado para compilar",
    "Sorting brings equal values together, which is exactly what dedup removes.":
        "Ordenar junta os valores iguais, que é precisamente o que o dedup remove.",
    "What does v.retain(|x| *x > 0) do?":
        "O que faz v.retain(|x| *x > 0)?",
    "Removes the first element": "Remove o primeiro elemento",
    "Keeps only the elements that match":
        "Guarda só os elementos que passam",
    "Clears the Vec": "Limpa o Vec",
    "retain keeps the elements for which the closure returns true.":
        "O retain guarda os elementos para os quais a função devolve true.",
    "What does v.insert(1, 9) do?":
        "O que faz v.insert(1, 9)?",
    "Replaces index 1": "Substitui o índice 1",
    "Appends 9": "Acrescenta 9",
    "Inserts 9 at index 1, shifting the rest":
        "Insere 9 no índice 1 e desloca o resto",
    "Removes index 1": "Remove o índice 1",
    "insert places the value at the index and moves the following elements right.":
        "O insert põe o valor no índice e empurra os elementos seguintes para a direita.",
    "What does v.remove(1) do?":
        "O que faz v.remove(1)?",
    "Removes the value 1": "Remove o valor 1",
    "Removes the last element": "Remove o último elemento",
    "Clears index 1": "Esvazia o índice 1",
    "Removes and returns the element at index 1":
        "Remove e devolve o elemento no índice 1",
    "remove takes an index, returns the element and shifts the rest left.":
        "O remove recebe um índice, devolve o elemento e puxa o resto para a esquerda.",
    "With a fixed [i32; 3], which is the largest valid index?":
        "Num [i32; 3] fixo, qual é o maior índice válido?",
    "Indexes run from 0 to length minus one, so a three-element array ends at 2.":
        "Os índices vão de 0 a comprimento menos um, por isso um array de três elementos acaba em 2.",
    "What does `let b = a;` do when a is a Vec?":
        "O que faz `let b = a;` quando a é um Vec?",
    "Copies the elements": "Copia os elementos",
    "Moves the Vec, so a cannot be used":
        "Move o Vec, por isso a já não pode ser usado",
    "Clones the Vec automatically": "Clona o Vec automaticamente",
    "Vec does not implement Copy; assignment moves ownership to b.":
        "O Vec não implementa Copy; a atribuição passa a posse para b.",
}

# --- FIM (nao remover) ---
