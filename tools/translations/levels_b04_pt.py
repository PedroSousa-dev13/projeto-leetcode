"""Traducoes do nivel 4 (ciclos) nos cinco ficheiros de lingua.

Enunciados com codigo entram pela primeira linha. As saidas dos programas
("*", "abc", "***") ficam como estao.
"""

STRINGS = {
    # ---- nivel 4: meta ----
    "Loops": "Ciclos",
    "Repeat work automatically instead of copying lines.":
        "Repete trabalho automaticamente em vez de copiar linhas.",
    "Count Up": "Contagem Crescente",
    "Read a number n and print the numbers from 1 to n, one per line.":
        "Lê um número n e imprime os números de 1 a n, um por linha.",
    "A loop repeats an action; a for loop counts.":
        "Um ciclo repete uma ação; um ciclo for conta.",
    "Start at 1 and stop after n.": "Começa em 1 e pára depois de n.",
    "Sum to N": "Soma até N",
    "Read a number n and print the sum 1 + 2 + ... + n.":
        "Lê um número n e imprime a soma 1 + 2 + ... + n.",
    "Keep a running total while the loop runs.":
        "Mantém um total corrente enquanto o ciclo corre.",
    "Times Five": "Tabuada do Cinco",
    "Read a number n and print its multiplication table from 1 to 5, one line each, in the form: n x k = result.":
        "Lê um número n e imprime a sua tabuada de 1 a 5, uma linha por cada, no formato: n x k = resultado.",
    "The loop runs five times, for k = 1 to 5.":
        "O ciclo corre cinco vezes, com k de 1 a 5.",
    "Build each line by joining the pieces.":
        "Constrói cada linha juntando as peças.",
    "How many times does this loop run?": "Quantas vezes corre este ciclo?",
    "How many times does this for loop run?": "Quantas vezes corre este ciclo for?",
    "How many iterations does this run?": "Quantas iterações corre isto?",
    "How many lines does this print?": "Quantas linhas imprime isto?",
    "How many times does this print?": "Quantas vezes imprime isto?",

    # ---- C++ ----
    "The index starts at 0 and increments by one until the condition fails: 5 iterations.":
        "O índice começa em 0 e sobe um até a condição falhar: 5 iterações.",
    "The index starts at 1 and increments by one until the condition fails: 5 iterations.":
        "O índice começa em 1 e sobe um até a condição falhar: 5 iterações.",
    "Count the iterations: the index starts at the initial value, advances by the step, and stops when the condition fails.":
        "Conta as iterações: o índice começa no valor inicial, avança pelo passo e pára quando a condição falha.",
    "Which for loop never ends?": "Que ciclo for nunca termina?",
    "for (;;) has no condition, so nothing stops the loop.":
        "O for (;;) não tem condição, por isso nada pára o ciclo.",
    "for (;;) has no condition at all, so nothing ever stops the loop.":
        "O for (;;) não tem condição nenhuma, por isso nada pára o ciclo.",
    "Which loop never ends?": "Que ciclo nunca termina?",
    "What does break do inside a loop?": "O que faz o break dentro de um ciclo?",
    "Skips one iteration": "Salta uma iteração",
    "Leaves the loop immediately": "Sai do ciclo de imediato",
    "Jumps to the next iteration": "Salta para a iteração seguinte",
    "Restarts the loop": "Reinicia o ciclo",
    "What does continue do inside a loop?": "O que faz o continue dentro de um ciclo?",
    "Ends the loop": "Termina o ciclo",
    "continue skips the rest of this iteration and jumps to the next one.":
        "O continue salta o resto desta iteração e passa à seguinte.",
    "Each iteration prints one line; count them (nested loops multiply).":
        "Cada iteração imprime uma linha; conta-as (os ciclos encadeados multiplicam).",
    "The loop writes each value of i in turn, so the output is the numbers from 1 to 3.":
        "O ciclo escreve cada valor de i por ordem, por isso a saída são os números de 1 a 3.",
    "The loop writes each value of i in turn, so the output is the numbers from 1 to 5.":
        "O ciclo escreve cada valor de i por ordem, por isso a saída são os números de 1 a 5.",
    "total adds every i from 1 to 5, which is the sum 15.":
        "O total soma todos os i de 1 a 5, o que dá 15.",
    "total adds every i from 1 to 10, which is the sum 55.":
        "O total soma todos os i de 1 a 10, o que dá 55.",
    "Which loop checks its condition after running the body?":
        "Que ciclo verifica a condição depois de correr o corpo?",
    "do-while runs the body first and checks the condition afterwards.":
        "O do-while corre o corpo primeiro e verifica a condição depois.",
    "How many times does a do-while with a false condition run its body?":
        "Quantas vezes corre o corpo de um do-while com uma condição falsa?",
    "Never": "Nunca",
    "Once": "Uma vez",
    "The body runs once, because the condition is only checked after it.":
        "O corpo corre uma vez, porque a condição só é verificada depois.",
    "What is the final value of i after: for (int i = 0; i < 5; i++) { }?":
        "Qual é o valor final de i depois de: for (int i = 0; i < 5; i++) { }?",
    "After the loop the index has already passed the failing condition.":
        "No fim do ciclo o índice já passou pela condição que falhou.",
    "Which loop walks every element of an array without an index?":
        "Que ciclo percorre todos os elementos de um array sem índice?",
    "A range-based for walks the elements without any index.":
        "O for sobre intervalo percorre os elementos sem usar índice.",
    "product starts at 1 and is multiplied by each i from 1 to 4, giving 24.":
        "O produto começa em 1 e é multiplicado por cada i de 1 a 4, o que dá 24.",
    "What is wrong with for (size_t i = 0; i >= 0; i++)?":
        "O que está mal em for (size_t i = 0; i >= 0; i++)?",
    "It never ends": "Nunca termina",
    "i >= 0 is true for every unsigned value, so the loop never ends.":
        "i >= 0 é verdadeiro para qualquer valor sem sinal, por isso o ciclo nunca termina.",
    "What does i++ do?": "O que faz o i++?",
    "Adds one to i": "Soma um a i",
    "Subtracts one from i": "Subtrai um a i",
    "i++ adds one to i; doubling would be i *= 2.":
        "O i++ soma um a i; duplicar seria i *= 2.",
    "++ always adds one to i; a question about doubling would use i *= 2.":
        "O ++ soma sempre um a i; uma pergunta sobre duplicar usaria i *= 2.",
    "How do you skip the rest of an iteration?":
        "Como saltas o resto de uma iteração?",
    "continue skips the rest of the iteration; return leaves the function.":
        "O continue salta o resto da iteração; o return sai da função.",
    "The loop increments count until the condition count < 3 fails, so the final value is 3.":
        "O ciclo sobe count até a condição count < 3 falhar, por isso o valor final é 3.",
    "The loop increments count until the condition count < 5 fails, so the final value is 5.":
        "O ciclo sobe count até a condição count < 5 falhar, por isso o valor final é 5.",
    "The loop increments count until the condition count < 4 fails, so the final value is 4.":
        "O ciclo sobe count até a condição count < 4 falhar, por isso o valor final é 4.",
    "The index goes 0, 2, ... and stops when the condition fails: that is 3 iterations.":
        "O índice vai 0, 2, ... e pára quando a condição falha: são 3 iterações.",
    "The index goes 0, 3, ... and stops when the condition fails: that is 2 iterations.":
        "O índice vai 0, 3, ... e pára quando a condição falha: são 2 iterações.",
    "The index goes 0, 5, ... and stops when the condition fails: that is 2 iterations.":
        "O índice vai 0, 5, ... e pára quando a condição falha: são 2 iterações.",
    "The loop tests every i from 1 to 4; the condition is true 2 time(s), so count goes from 0 to 2.":
        "O ciclo testa cada i de 1 a 4; a condição é verdadeira 2 vez(es), por isso count vai de 0 a 2.",
    "The loop tests every i from 1 to 6; the condition is true 3 time(s), so count goes from 0 to 3.":
        "O ciclo testa cada i de 1 a 6; a condição é verdadeira 3 vez(es), por isso count vai de 0 a 3.",
    "The outer loop picks i and the inner loop runs every j for it, writing i * j each time; traced out that gives 1 2 2 4 3 6.":
        "O ciclo exterior escolhe i e o interior percorre todos os j, escrevendo i * j de cada vez; seguindo o rasto dá 1 2 2 4 3 6.",
    "The loop keeps adding 2 to i until the condition fails; the first failing value is 6.":
        "O ciclo soma 2 a i até a condição falhar; o primeiro valor que falha é 6.",
    "How do you repeat work exactly 10 times?":
        "Como repetes trabalho exatamente 10 vezes?",
    "i < 10 gives exactly the ten values 0..9, so the body runs 10 times.":
        "i < 10 dá exatamente os dez valores 0..9, por isso o corpo corre 10 vezes.",
    "Fix the Count Up": "Corrige a Contagem Crescente",
    "This loop stops one number too early. It should print every number from 1 to n, inclusive.":
        "Este ciclo pára um número demasiado cedo. Deve imprimir todos os números de 1 a n, inclusive.",
    "Look at the loop condition, not the body.":
        "Olha para a condição do ciclo, não para o corpo.",
    "<= and < differ by exactly one iteration.":
        "O <= e o < diferem em exatamente uma iteração.",
    "Fix the Sum to N": "Corrige a Soma até N",
    "The sum is always missing its last term. Repair the loop so it adds every number from 1 to n.":
        "A soma falha sempre o último termo. Corrige o ciclo para somar todos os números de 1 a n.",
    "Write the terms out for n = 3 and compare.":
        "Escreve os termos para n = 3 e compara.",
    "The loop bound is the suspect.": "O limite do ciclo é o suspeito.",
    "Look at the loop condition.": "Olha para a condição do ciclo.",
    "Inclusive bounds use <=.": "Os limites inclusivos usam <=.",
    "Which loop walks every element of a list?":
        "Que ciclo percorre todos os elementos de uma lista?",
    "for with a manual index": "for com índice manual",
    "foreach walks every element of the list for you.":
        "O foreach percorre todos os elementos da lista por ti.",
    "What is wrong with for (int i = 0; i <= list.Count; i++)?":
        "O que está mal em for (int i = 0; i <= list.Count; i++)?",
    "Index out of bounds": "Índice fora dos limites",
    "i <= list.Count lets i reach list.Count, one past the last index, so the loop reads out of bounds.":
        "i <= list.Count deixa i chegar a list.Count, um além do último índice, por isso o ciclo lê fora dos limites.",
    "It skips items": "Salta itens",
    "The loop prints word[0], word[1] and word[2]: c, o, d.":
        "O ciclo imprime word[0], word[1] e word[2]: c, o, d.",
    "Multiply the outer count by the inner count: each outer iteration runs the whole inner loop.":
        "Multiplica a contagem exterior pela interior: cada iteração exterior corre o ciclo interior inteiro.",
    "What does a for-each loop need?": "O que precisa um ciclo for-each?",
    "A counter": "Um contador",
    "An array or collection": "Um array ou uma coleção",
    "A for-each loop walks the array or collection itself, so no counter is needed.":
        "Um ciclo for-each percorre o próprio array ou coleção, por isso não precisa de contador.",
    "With int[] a = {3, 1, 2}, which loop sums every element?":
        "Com int[] a = {3, 1, 2}, que ciclo soma todos os elementos?",
    "What is the classic loop error with i <= a.length?":
        "Qual é o erro clássico de ciclo com i <= a.length?",
    "It skips the last item": "Salta o último item",
    "It goes out of bounds": "Sai fora dos limites",
    "This loop prints 1 up to n-1. It should print every number from 1 to n, inclusive. Find the defect and repair it without rewriting the loop.":
        "Este ciclo imprime de 1 até n-1. Deve imprimir todos os números de 1 a n, inclusive. Encontra o defeito e corrige-o sem reescrever o ciclo.",
    "Look closely at where the range ends.": "Repara bem onde o intervalo termina.",
    "The upper bound of a range is exclusive.":
        "O limite superior de um intervalo é exclusivo.",

    # ---- Python ----
    "How many numbers does range(5) produce?":
        "Quantos números produz range(5)?",
    "A single-argument range produces that many numbers, counting from 0 up to one less than the argument.":
        "Um range com um só argumento produz essa quantidade de números, de 0 até um menos que o argumento.",
    "How many numbers does range(1, 6) produce?":
        "Quantos números produz range(1, 6)?",
    "range(a, b) stops before b, so it produces b-a numbers.":
        "O range(a, b) pára antes de b, por isso produz b-a números.",
    "How many numbers does range(0, 10, 2) produce?":
        "Quantos números produz range(0, 10, 2)?",
    "range(a, b, c) jumps by c each time, so it produces ceil((b-a)/c) numbers.":
        "O range(a, b, c) salta c de cada vez, por isso produz ceil((b-a)/c) números.",
    "How many numbers does range(1, 10, 3) produce?":
        "Quantos números produz range(1, 10, 3)?",
    "With n = 1 the loop runs once and prints just 1.":
        "Com n = 1 o ciclo corre uma vez e imprime só 1.",
    "With n = 3 the loop prints 1, 2 and 3, one per line.":
        "Com n = 3 o ciclo imprime 1, 2 e 3, um por linha.",
    "With n = 5 the loop prints the numbers from 1 to 5, one per line.":
        "Com n = 5 o ciclo imprime os números de 1 a 5, um por linha.",
    "The range starts at 1 and runs while i is below n, and total accumulates each value: 15.":
        "O intervalo começa em 1 e corre enquanto i é menor que n, e o total acumula cada valor: 15.",
    "The range starts at 1 and runs while i is below n, and total accumulates each value: 55.":
        "O intervalo começa em 1 e corre enquanto i é menor que n, e o total acumula cada valor: 55.",
    "The range starts at 1 and runs while i is below n, and total accumulates each value: 5050.":
        "O intervalo começa em 1 e corre enquanto i é menor que n, e o total acumula cada valor: 5050.",
    "print(\"*\", end=\"\") writes the stars side by side, so three iterations give ***.":
        "print(\"*\", end=\"\") escreve as estrelas lado a lado, por isso três iterações dão ***.",
    "Which loop runs forever?": "Que ciclo corre para sempre?",
    "while True: has a condition that is always true, so the body repeats forever.":
        "O while True: tem uma condição sempre verdadeira, por isso o corpo repete para sempre.",
    "What does the break statement do?": "O que faz a instrução break?",
    "What does the continue statement do?": "O que faz a instrução continue?",
    "It stops the loop immediately": "Pára o ciclo de imediato",
    "It skips one iteration": "Salta uma iteração",
    "It jumps to the next iteration": "Salta para a iteração seguinte",
    "It restarts the loop": "Reinicia o ciclo",
    "It stops the loop": "Pára o ciclo",
    "It pauses the program": "Faz uma pausa no programa",
    "How many lines does a loop of \"3 rows of 3 stars\" (nested loops) print?":
        "Quantas linhas imprime um ciclo de «3 linhas de 3 estrelas» (ciclos encadeados)?",
    "Nested loops multiply: rows times columns gives the number of lines.":
        "Os ciclos encadeados multiplicam: linhas vezes colunas dá o número de linhas.",
    "The loop adds 1 each pass and stops once count reaches 3 or more; tracing 3 pass(es) gives 3.":
        "O ciclo soma 1 em cada passagem e pára quando count chega a 3 ou mais; seguindo 3 passagem(ns) dá 3.",
    "Iterating a string yields one character at a time, and print puts each on its own line: a, b, c.":
        "Iterar uma string dá um caractere de cada vez, e o print põe cada um na sua linha: a, b, c.",
    "product starts at 1 and is multiplied by each i from 1 up to 3: the running value becomes 6.":
        "O produto começa em 1 e é multiplicado por cada i de 1 a 3: o valor corrente fica 6.",
    "The loop adds 1 each pass and stops once count reaches 3 or more; tracing 0 pass(es) gives 3.":
        "O ciclo soma 1 em cada passagem e pára quando count chega a 3 ou mais; seguindo 0 passagem(ns) dá 3.",
    "The loop adds 1 each pass and stops once count reaches 5 or more; tracing 1 pass(es) gives 5.":
        "O ciclo soma 1 em cada passagem e pára quando count chega a 5 ou mais; seguindo 1 passagem(ns) dá 5.",
    "The loop adds 1 each pass and stops once count reaches 4 or more; tracing 0 pass(es) gives 4.":
        "O ciclo soma 1 em cada passagem e pára quando count chega a 4 ou mais; seguindo 0 passagem(ns) dá 4.",
    "How many values does range(0, 5, 2) produce?":
        "Quantos valores produz range(0, 5, 2)?",
    "How many values does range(0, 6, 3) produce?":
        "Quantos valores produz range(0, 6, 3)?",
    "How many values does range(0, 10, 5) produce?":
        "Quantos valores produz range(0, 10, 5)?",
    "It checks each i from 1 to 4 and counts the even ones (2 of them), so count becomes 2.":
        "Verifica cada i de 1 a 4 e conta os pares (2 deles), por isso count fica 2.",
    "It checks each i from 1 to 6 and counts the even ones (3 of them), so count becomes 3.":
        "Verifica cada i de 1 a 6 e conta os pares (3 deles), por isso count fica 3.",
    "The outer loop picks i, the inner loop multiplies it by every j in turn; written side by side that gives 1 2 2 4 3 6.":
        "O ciclo exterior escolhe i e o interior multiplica-o por cada j; escrito lado a lado dá 1 2 2 4 3 6.",
    "The loop keeps adding the step until i no longer satisfies the condition; the last value written is 6.":
        "O ciclo soma o passo até i deixar de satisfazer a condição; o último valor escrito é 6.",

    # ---- Rust ----
    "Repeat work with loop, while and for; get comfortable with iterators.":
        "Repete trabalho com loop, while e for; fica à vontade com iteradores.",
    "Countdown": "Contagem Decrescente",
    "Read a positive integer n and print the numbers from n down to 1, one per line.":
        "Lê um inteiro positivo n e imprime os números de n até 1, um por linha.",
    "A for loop over a range is the simplest approach.":
        "Um ciclo for sobre um intervalo é a abordagem mais simples.",
    "Remember that 1..=n includes its upper bound.":
        "Lembra-te de que 1..=n inclui o limite superior.",
    "Read a non-negative integer n and print the sum of all integers from 1 to n.":
        "Lê um inteiro não negativo n e imprime a soma de todos os inteiros de 1 a n.",
    "An inclusive range 1..=n includes n.": "O intervalo inclusivo 1..=n inclui n.",
    "Start the accumulator at zero.": "Começa o acumulador em zero.",
    "Repeat the Word": "Repete a Palavra",
    "Read a word and then a count, one per line, and print the word that many times, once per line.":
        "Lê uma palavra e depois uma contagem, uma por linha, e imprime a palavra essa quantidade de vezes, uma por linha.",
    "The word may contain any non-space characters.":
        "A palavra pode ter quaisquer caracteres que não sejam espaços.",
    "Use a range of 0..count.": "Usa um intervalo 0..count.",
    "Fix the Countdown": "Corrige a Contagem Decrescente",
    "The countdown skips both ends. It should print n down to 1, inclusive.":
        "A contagem salta os dois extremos. Deve imprimir de n até 1, inclusive.",
    "Look at the range, not the reversal.": "Olha para o intervalo, não para a inversão.",
    "Rust ranges are half-open at the top.":
        "Os intervalos de Rust são abertos no limite superior.",
    "What does a plain loop do?": "O que faz um loop simples?",
    "Repeats until break": "Repete até um break",
    "Runs exactly once": "Corre exatamente uma vez",
    "Runs while a condition is false": "Corre enquanto uma condição é falsa",
    "Iterates over a range": "Itera sobre um intervalo",
    "loop starts an unconditional infinite loop; leave it with break or a return.":
        "O loop inicia um ciclo infinito sem condição; sai dele com break ou com um return.",
    "Exits the loop": "Sai do ciclo",
    "Restarts the program": "Reinicia o programa",
    "Returns from main": "Volta do main",
    "break transfers control to the statement after the enclosing loop.":
        "O break passa o controlo para a instrução seguinte ao ciclo que o contém.",
    "Skips the rest of the current iteration": "Salta o resto da iteração atual",
    "Repeats only the first iteration": "Repete só a primeira iteração",
    "continue jumps to the next iteration, including the loop condition in while loops.":
        "O continue salta para a iteração seguinte, incluindo a condição nos ciclos while.",
    "When does a while loop stop?": "Quando pára um ciclo while?",
    "After ten iterations": "Depois de dez iterações",
    "When continue is used": "Quando se usa continue",
    "When the body is empty": "Quando o corpo está vazio",
    "When its condition becomes false": "Quando a sua condição fica falsa",
    "while checks the condition before each iteration.":
        "O while verifica a condição antes de cada iteração.",
    "Which values does 0..5 produce in a for loop?":
        "Que valores produz 0..5 num ciclo for?",
    "0 through 5": "De 0 a 5 inclusive",
    "1 through 5": "De 1 a 5",
    "The exclusive range operator .. omits its upper bound.":
        "O operador de intervalo exclusivo .. omite o limite superior.",
    "Which values does 0..=5 produce?": "Que valores produz 0..=5?",
    "0 through 4": "De 0 a 4",
    "Only 5": "Só 5",
    "The inclusive range operator ..= includes the upper bound.":
        "O operador de intervalo inclusivo ..= inclui o limite superior.",
    "What does for x in [1, 2, 3] do?": "O que faz for x in [1, 2, 3]?",
    "Borrows each element": "Empresta cada elemento",
    "Copies the whole array into x": "Copia o array inteiro para x",
    "Moves each array element into x": "Move cada elemento do array para x",
    "Runs three times with zero": "Corre três vezes com zero",
    "IntoIterator for an array yields owned values, so the array is consumed.":
        "O IntoIterator de um array dá valores próprios, por isso o array é consumido.",
    "What does iter() provide for a collection?":
        "O que fornece o iter() numa coleção?",
    "An iterator over owned values": "Um iterador sobre valores próprios",
    "A copy of the collection": "Uma cópia da coleção",
    "The collection length": "O comprimento da coleção",
    "An iterator over shared references": "Um iterador sobre referências partilhadas",
    "iter() borrows elements, while into_iter() consumes the collection and yields owned values.":
        "O iter() empresta os elementos, enquanto o into_iter() consome a coleção e dá valores próprios.",
    "What does into_iter() do for a Vec?": "O que faz o into_iter() num Vec?",
    "Consumes the Vec and yields owned elements":
        "Consome o Vec e dá elementos próprios",
    "Sorts the Vec": "Ordena o Vec",
    "Returns a slice": "Devolve uma fatia (slice)",
    "The owned iterator takes the collection apart, so the Vec cannot be used afterwards.":
        "O iterador próprio desmonta a coleção, por isso o Vec já não pode ser usado depois.",
    "What does enumerate() add to an iterator?":
        "O que acrescenta o enumerate() a um iterador?",
    "A random value": "Um valor aleatório",
    "The index together with each item": "O índice junto com cada item",
    "Only the last item": "Só o último item",
    "The item count": "A contagem de itens",
    "enumerate wraps each item in a (index, item) tuple.":
        "O enumerate embrulha cada item num tuple (índice, item).",
    "How can a loop produce a value?": "Como pode um ciclo produzir um valor?",
    "return value; from a for loop": "Com return value; dentro de um ciclo for",
    "By assigning inside while": "Atribuindo dentro de um while",
    "break value; from a loop expression": "Com break value; numa expressão loop",
    "Loops never produce values": "Os ciclos nunca produzem valores",
    "Only loop can break with a value; for and while are statements.":
        "Só o loop pode terminar com um valor; o for e o while são instruções.",
    "What is a loop label such as 'outer used for?":
        "Para que serve uma etiqueta de ciclo como 'outer?",
    "Naming a variable": "Dar nome a uma variável",
    "Declaring a lifetime": "Declarar um tempo de vida",
    "Marking a function": "Marcar uma função",
    "Breaking or continuing a specific outer loop":
        "Sair ou continuar um ciclo exterior específico",
    "Labels disambiguate which nested loop break or continue targets.":
        "As etiquetas dizem qual dos ciclos encadeados o break ou o continue atinge.",
    "What does while let Some(x) = it.next() do?":
        "O que faz while let Some(x) = it.next()?",
    "Loops while the iterator keeps yielding items":
        "Repete enquanto o iterador continua a dar itens",
    "Loops forever": "Repete para sempre",
    "Checks only the first item": "Verifica só o primeiro item",
    "Requires a match inside": "Exige um match lá dentro",
    "while let repeats a pattern match, ending as soon as the pattern stops matching.":
        "O while let repete uma comparação de padrão e termina logo que o padrão deixe de corresponder.",
    "What does map do on an iterator?": "O que faz o map num iterador?",
    "Immediately builds a new Vec": "Constrói logo um novo Vec",
    "Transforms each item lazily": "Transforma cada item de forma preguiçosa",
    "Removes items": "Remove itens",
    "Counts items": "Conta itens",
    "Adapters such as map are lazy: work happens when the iterator is consumed.":
        "Adaptadores como o map são preguiçosos: o trabalho só acontece quando o iterador é consumido.",
    "What does filter keep?": "O que mantém o filter?",
    "All items unchanged": "Todos os itens sem alteração",
    "Only the first item": "Só o primeiro item",
    "Only items passing a predicate": "Só os itens que passam num predicado",
    "filter's closure returns a bool deciding whether each item is yielded.":
        "A closure do filter devolve um bool que decide se cada item é dado.",
    "What does collect() do?": "O que faz o collect()?",
    "Prints the items": "Imprime os itens",
    "Returns the first item": "Devolve o primeiro item",
    "Sorts the items": "Ordena os itens",
    "Consumes an iterator into a collection": "Consome um iterador numa coleção",
    "collect uses the target type to decide which FromIterator implementation to build.":
        "O collect usa o tipo de destino para escolher que implementação de FromIterator construir.",
    "Why does sum() sometimes need a type annotation?":
        "Porque é que o sum() às vezes precisa de uma anotação de tipo?",
    "Several numeric types implement Sum": "Vários tipos numéricos implementam Sum",
    "It only works on floats": "Só funciona com floats",
    "It returns an iterator": "Devolve um iterador",
    "It is not a method": "Não é um método",
    "The compiler needs to know which numeric type to produce from the iterator.":
        "O compilador tem de saber que tipo numérico produzir a partir do iterador.",
    "What does step_by(2) do?": "O que faz o step_by(2)?",
    "Doubles each item": "Duplica cada item",
    "Yields every second item": "Dá um item em cada dois",
    "Stops after two items": "Pára depois de dois itens",
    "Starts at item two": "Começa no segundo item",
    "step_by skips a fixed number of items between yields.":
        "O step_by salta um número fixo de itens entre cada resultado.",
    "What does rev() do on an iterator?": "O que faz o rev() num iterador?",
    "Reverses each string": "Inverte cada string",
    "Returns only the last item": "Devolve só o último item",
    "Reverses the order of iteration": "Inverte a ordem de iteração",
    "Sorts descending": "Ordena por ordem descendente",
    "rev requires a DoubleEndedIterator so items can be taken from the back.":
        "O rev exige um DoubleEndedIterator, para os itens poderem ser tirados do fim.",
    "What does the underscore in for _ in 0..3 mean?":
        "O que significa o underscore em for _ in 0..3?",
    "The loop runs zero times": "O ciclo corre zero vezes",
    "It is a typo": "É um erro de escrita",
    "It means infinity": "Significa infinito",
    "The value is intentionally ignored": "O valor é ignorado de propósito",
    "An underscore binding discards the value without creating a variable.":
        "Uma ligação com underscore descarta o valor sem criar variável.",
    "How is a for loop implemented in Rust?":
        "Como é implementado um ciclo for em Rust?",
    "As syntactic sugar over an Iterator": "Como açúcar sintático sobre um Iterator",
    "As a C-style counting loop": "Como um ciclo de contagem à C",
    "Using recursion only": "Só com recursão",
    "Using threads": "Com threads",
    "for calls into_iter on its expression and advances the iterator until it is exhausted.":
        "O for chama into_iter na sua expressão e avança o iterador até ele estar esgotado.",
    "What does next() return for an iterator?":
        "O que devolve o next() num iterador?",
    "The item or panic": "O item ou pânico",
    "An Option of the next item": "Um Option com o item seguinte",
    "The remaining count": "A contagem restante",
    "None signals that the iterator is exhausted.":
        "O None indica que o iterador está esgotado.",
    "What does count() do?": "O que faz o count()?",
    "Consumes the iterator and counts items": "Consome o iterador e conta os itens",
    "Creates a Vec": "Cria um Vec",
    "count walks the whole iterator, so the iterator cannot be reused afterwards.":
        "O count percorre o iterador inteiro, por isso o iterador já não pode ser reutilizado.",
    "What does take(3) do?": "O que faz o take(3)?",
    "Skips three items": "Salta três itens",
    "Multiplies items by three": "Multiplica os itens por três",
    "Repeats three times": "Repete três vezes",
    "Limits the iterator to three items": "Limita o iterador a três itens",
    "take stops after at most the requested number of items.":
        "O take pára depois de, no máximo, o número de itens pedido.",
    "Why can iterators avoid some bounds checks?":
        "Porque é que os iteradores evitam algumas verificações de limites?",
    "The compiler can prove the iteration stays in range":
        "O compilador consegue provar que a iteração fica dentro dos limites",
    "They never touch slices": "Nunca tocam em fatias",
    "They disable memory safety": "Desligam a segurança de memória",
    "They run on another thread": "Correm noutra thread",
    "Iterator-based traversal is easier for the optimizer to reason about than manual indexing.":
        "A travessia com iteradores é mais fácil de analisar pelo otimizador do que a indexação manual.",
    "What does chars() yield for a String?": "O que dá o chars() numa String?",
    "Raw bytes": "Bytes crus",
    "Unicode scalar values": "Valores escalares Unicode",
    "Words": "Palavras",
    "Lines": "Linhas",
    "chars walks Unicode scalar values, while bytes yields the underlying UTF-8 bytes.":
        "O chars percorre valores escalares Unicode, enquanto o bytes dá os bytes UTF-8 por baixo.",
    "Which loop is preferred for a known range?":
        "Que ciclo é preferível para um intervalo conhecido?",
    "for expresses the range and termination directly, so it is both shorter and safer.":
        "O for expressa o intervalo e o fim diretamente, por isso é mais curto e mais seguro.",
    "Which loop expresses an intentional infinite loop most clearly?":
        "Que ciclo exprime melhor um ciclo infinito intencional?",
    "loop makes the intent explicit and can break with a value.":
        "O loop torna a intenção explícita e pode terminar com um valor.",
    "What does for x in &vec do?": "O que faz for x in &vec?",
    "Iterates over shared references to the elements":
        "Itera sobre referências partilhadas aos elementos",
    "Moves the Vec": "Move o Vec",
    "Copies each element": "Copia cada elemento",
    "Iterates over indices": "Itera sobre índices",
    "Borrowing the Vec keeps ownership with the caller while still visiting every element.":
        "Emprestar o Vec mantém a posse com quem chama e continua a visitar todos os elementos.",
    "What does it mean that iterators are lazy?":
        "O que significa que os iteradores são preguiçosos?",
    "They run in the background": "Correm em segundo plano",
    "Work happens only when consumed": "O trabalho só acontece quando são consumidos",
    "They store all items up front": "Guardam todos os itens logo",
    "They cannot be chained": "Não podem ser encadeados",
    "Chaining adapters builds a pipeline; map and filter execute as items are pulled by a consumer.":
        "Encadear adaptadores monta uma linha de montagem; o map e o filter correm à medida que o consumidor puxa os itens.",
}
