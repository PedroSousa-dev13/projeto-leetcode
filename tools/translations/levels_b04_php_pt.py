"""Traducoes do track de PHP nos niveis 4 a 8."""

STRINGS = {
    # ---- nivel 4: ciclos ----
    "Look closely at the loop condition.":
        "Olha com atenção para a condição do ciclo.",
    "The condition decides whether n itself is printed.":
        "A condição decide se o próprio n é impresso.",
    "Which loop counts a fixed number of times with three parts?":
        "Que ciclo conta um número fixo de vezes com três partes?",
    "The for loop puts the start, the condition and the step in one line.":
        "O ciclo for põe o início, a condição e o passo numa só linha.",
    "How many parts does the for loop header have?":
        "Quantas partes tem o cabeçalho do ciclo for?",
    "The header holds the start, the condition and the step, separated by semicolons.":
        "O cabeçalho tem o início, a condição e o passo, separados por pontos e vírgulas.",
    "What does the condition of a loop decide?":
        "O que decide a condição de um ciclo?",
    "How many lines print": "Quantas linhas se imprimem",
    "Whether the body runs again": "Se o corpo volta a correr",
    "The loop checks the condition before every pass and stops when it is false.":
        "O ciclo verifica a condição antes de cada passagem e para quando ela é falsa.",
    "The loop runs for 1, 2 and 3, and echo prints them side by side.":
        "O ciclo corre para 1, 2 e 3, e o echo imprime-os lado a lado.",
    "Starting at zero and stopping before three prints 0, 1 and 2.":
        "Começar em zero e parar antes de três imprime 0, 1 e 2.",
    "What does $i++ do in a for loop?":
        "O que faz $i++ num ciclo for?",
    "Adds one before the loop": "Soma um antes do ciclo",
    "Adds one after each pass": "Soma um depois de cada passagem",
    "The step runs at the end of every pass, so the counter moves forward.":
        "O passo corre no fim de cada passagem, por isso o contador avança.",
    "Which loop repeats while a condition stays true?":
        "Que ciclo repete enquanto uma condição se mantém verdadeira?",
    "while checks its condition before every pass and repeats while it holds.":
        "O while verifica a condição antes de cada passagem e repete enquanto ela se verifica.",
    "The counter starts at 1, prints, grows, and the loop stops after 3.":
        "O contador começa em 1, imprime, cresce, e o ciclo para depois de 3.",
    "What happens when a while condition never turns false?":
        "O que acontece quando a condição de um while nunca fica falsa?",
    "The loop never stops": "O ciclo nunca para",
    "The loop runs once": "O ciclo corre uma vez",
    "PHP stops it after 100 passes": "O PHP para-o depois de 100 passagens",
    "The condition turns false alone": "A condição fica falsa sozinha",
    "Without a change that makes the condition false, the loop keeps running forever.":
        "Sem uma mudança que torne a condição falsa, o ciclo continua a correr para sempre.",
    "Which loop visits every value of an array?":
        "Que ciclo visita todos os valores de um array?",
    "foreach takes each element in turn without an index.":
        "O foreach toma cada elemento por sua vez, sem índice.",
    "foreach prints each value of the array in order.":
        "O foreach imprime cada valor do array por ordem.",
    "What does do while do differently from while?":
        "O que faz o do while de diferente do while?",
    "It never runs the body": "Nunca corre o corpo",
    "It skips the condition": "Salta a condição",
    "It runs the body at least once": "Corre o corpo pelo menos uma vez",
    "do while checks the condition after the body, so the first pass always happens.":
        "O do while verifica a condição depois do corpo, por isso a primeira passagem acontece sempre.",
    "Which keyword jumps to the next pass of a loop?":
        "Que palavra-chave salta para a passagem seguinte de um ciclo?",
    "continue stops the current pass and starts the next one.":
        "O continue para a passagem atual e começa a seguinte.",
    "Which keyword leaves a loop immediately?":
        "Que palavra-chave sai de um ciclo de imediato?",
    "break ends the loop at once and the code after it runs.":
        "O break termina o ciclo de imediato e o código a seguir corre.",
    "The loop stops when the counter reaches 3, so only 1 and 2 print.":
        "O ciclo para quando o contador chega a 3, por isso só imprimem 1 e 2.",
    "continue skips the pass where the counter is 2, so 1, 3 and 4 print.":
        "O continue salta a passagem em que o contador é 2, por isso imprimem 1, 3 e 4.",
    "The counter starts at 5 and goes down to 1, so the digits come out backwards.":
        "O contador começa em 5 e desce até 1, por isso os dígitos saem ao contrário.",
    "How do you add the counter to a running total inside a loop?":
        "Como somas o contador a um total corrente dentro de um ciclo?",
    "The += operator adds each value to the total without losing what is already there.":
        "O operador += soma cada valor ao total sem perder o que já lá está.",
    "What must a running total start at?":
        "Em que valor tem de começar um total corrente?",
    "A sum starts at zero, so the first addition keeps the whole value.":
        "Uma soma começa em zero, por isso a primeira adição guarda o valor todo.",
    "Adding 1, 2, 3 and 4 gives 10.": "Somar 1, 2, 3 e 4 dá 10.",
    "Each echo ends with a line break, so every number lands on its own line.":
        "Cada echo termina com uma mudança de linha, por isso cada número fica na sua linha.",
    "What is the loop variable usually called?":
        "Como se chama normalmente a variável do ciclo?",
    "By convention the counter is $i, then $j for an inner loop.":
        "Por convenção o contador é $i, e depois $j para um ciclo interior.",
    "The loop multiplies the fixed value 3 by each counter from 1 to 5.":
        "O ciclo multiplica o valor fixo 3 por cada contador de 1 a 5.",
    "Which loop is the natural choice for a multiplication table from 1 to 5?":
        "Que ciclo é a escolha natural para uma tabuada de 1 a 5?",
    "A for loop counts from 1 to 5 in a single line.":
        "Um ciclo for conta de 1 a 5 numa só linha.",
    "What does $i-- do?": "O que faz $i--?",
    "Subtracts one after each pass": "Subtrai um depois de cada passagem",
    "The decrement moves the counter down, which suits a countdown.":
        "O decremento faz descer o contador, o que serve bem para uma contagem decrescente.",
    "The counter goes 3, 2, 1 and stops when it reaches zero.":
        "O contador vai 3, 2, 1 e para quando chega a zero.",
    "What is the difference between = and += inside a loop?":
        "Qual é a diferença entre = e += dentro de um ciclo?",
    "= also keeps the old value": "O = também guarda o valor antigo",
    "+= resets the variable": "O += reinicia a variável",
    "+= keeps the old value and adds to it": "O += guarda o valor antigo e soma-lhe",
    "A plain = replaces the value, while += adds to what is already stored.":
        "Um = simples substitui o valor, enquanto o += soma ao que já está guardado.",
    "How many lines does this program print?":
        "Quantas linhas imprime este programa?",
    "The counter takes the values 0 and 1, so the body runs twice.":
        "O contador toma os valores 0 e 1, por isso o corpo corre duas vezes.",
    "Can a for loop run zero times?": "Um ciclo for pode correr zero vezes?",
    "Yes, when the condition is false from the start":
        "Sim, quando a condição é falsa desde o início",
    "No, it always runs once": "Não, corre sempre uma vez",
    "Only with a negative start": "Só com um início negativo",
    "The condition is checked first, so a false condition skips the body completely.":
        "A condição é verificada primeiro, por isso uma condição falsa salta o corpo por completo.",
    "What does the step part of a for loop do?":
        "O que faz a parte do passo num ciclo for?",
    "It runs before the loop starts": "Corre antes de o ciclo começar",
    "It runs after every pass": "Corre depois de cada passagem",
    "It runs only once": "Corre só uma vez",
    "It picks the output": "Escolhe a saída",
    "The step is the third part of the header and runs at the end of each pass.":
        "O passo é a terceira parte do cabeçalho e corre no fim de cada passagem.",

    # ---- nivel 5: strings ----
    "Which function gives the length of a text value?":
        "Que função dá o comprimento de um texto?",
    "strlen returns the number of bytes in the text, which is the number of characters for plain ASCII.":
        "O strlen devolve o número de bytes do texto, que é o número de caracteres em ASCII simples.",
    "What does strlen(\"hello\") give?": "O que dá strlen(\"hello\")?",
    "The five letters count one byte each, so the length is 5.":
        "As cinco letras contam um byte cada, por isso o comprimento é 5.",
    "What does strlen(\"\") give?": "O que dá strlen(\"\")?",
    "An empty text has no characters, so its length is zero.":
        "Um texto vazio não tem caracteres, por isso o comprimento é zero.",
    "Which function converts text to upper case?":
        "Que função converte texto para maiúsculas?",
    "strtoupper returns a new text with every letter in upper case.":
        "O strtoupper devolve um texto novo com todas as letras em maiúsculas.",
    "What does strtoupper(\"hi\") give?": "O que dá strtoupper(\"hi\")?",
    "Both letters move to upper case, so the result is HI.":
        "As duas letras passam a maiúsculas, por isso o resultado é HI.",
    "Which function converts text to lower case?":
        "Que função converte texto para minúsculas?",
    "strtolower returns a new text with every letter in lower case.":
        "O strtolower devolve um texto novo com todas as letras em minúsculas.",
    "How do you get the first character of $s?":
        "Como obténs o primeiro caractere de $s?",
    "Square brackets take the character at that position, and positions start at zero.":
        "Os parênteses retos tomam o caractere nessa posição, e as posições começam em zero.",
    "What does \"python\"[0] give?": "O que dá \"python\"[0]?",
    "Positions start at zero, so position 0 holds the first character.":
        "As posições começam em zero, por isso a posição 0 tem o primeiro caractere.",
    "What does \"python\"[1] give?": "O que dá \"python\"[1]?",
    "Position 1 holds the second character, which is y.":
        "A posição 1 tem o segundo caractere, que é y.",
    "Position 4 is the fifth character, the o.":
        "A posição 4 é o quinto caractere, o o.",
    "Which function returns part of a text?":
        "Que função devolve parte de um texto?",
    "substr takes a start position and an optional length.":
        "O substr toma uma posição inicial e um comprimento opcional.",
    "What does substr(\"python\", 1, 3) give?":
        "O que dá substr(\"python\", 1, 3)?",
    "It starts at position 1 and takes three characters: y, t and h.":
        "Começa na posição 1 e toma três caracteres: y, t e h.",
    "What does substr(\"hello\", 1) give?": "O que dá substr(\"hello\", 1)?",
    "Without a length, substr takes everything from the start position to the end.":
        "Sem comprimento, o substr toma tudo desde a posição inicial até ao fim.",
    "Which function joins the pieces of an array into one text?":
        "Que função junta as peças de um array num só texto?",
    "implode puts the pieces together with an optional separator between them.":
        "O implode junta as peças com um separador opcional entre elas.",
    "Which function splits a text into an array?":
        "Que função divide um texto num array?",
    "explode cuts the text at the separator and returns the pieces in an array.":
        "O explode corta o texto no separador e devolve as peças num array.",
    "What does explode(\",\", \"a,b,c\") give?":
        "O que dá explode(\",\", \"a,b,c\")?",
    "The text is cut at every comma, giving three pieces.":
        "O texto é cortado em cada vírgula, dando três peças.",
    "Which function replaces part of a text?":
        "Que função substitui parte de um texto?",
    "str_replace swaps every occurrence of the search text for the new text.":
        "O str_replace troca cada ocorrência do texto procurado pelo texto novo.",
    "What does str_replace(\"l\", \"L\", \"hello\") give?":
        "O que dá str_replace(\"l\", \"L\", \"hello\")?",
    "Both l characters are replaced, so the result is heLLo.":
        "Os dois caracteres l são substituídos, por isso o resultado é heLLo.",
    "Which function removes the spaces at both ends of a text?":
        "Que função remove os espaços dos dois extremos de um texto?",
    "trim removes whitespace from the start and the end of the text.":
        "O trim remove espaços em branco do início e do fim do texto.",
    "What does trim(\"  hi  \") give?": "O que dá trim(\"  hi  \")?",
    "The spaces at both ends go away, leaving only the word.":
        "Os espaços dos dois extremos desaparecem, deixando só a palavra.",
    "Which function finds the position of a piece of text?":
        "Que função encontra a posição de um pedaço de texto?",
    "strpos returns the position of the first match, or false when the text is absent.":
        "O strpos devolve a posição da primeira ocorrência, ou false quando o texto não existe.",
    "What does strpos(\"hello\", \"l\") give?":
        "O que dá strpos(\"hello\", \"l\")?",
    "The first l sits at position 2, counting from zero.":
        "O primeiro l está na posição 2, contando de zero.",
    "What does strpos(\"hello\", \"z\") give?":
        "O que dá strpos(\"hello\", \"z\")?",
    "strpos gives false when the text does not appear.":
        "O strpos dá false quando o texto não aparece.",
    "Which operator joins two texts in PHP?":
        "Que operador junta dois textos em PHP?",
    "The dot joins texts, as in \"ab\" . \"cd\" giving abcd.":
        "O ponto junta textos, como em \"ab\" . \"cd\" que dá abcd.",
    "What does \"Hello\" . \", \" . \"world\" give?":
        "O que dá \"Hello\" . \", \" . \"world\"?",
    "Hello . , . world": "Hello . , . world",
    "The dot joins the three pieces in order, with the comma and space in the middle.":
        "O ponto junta as três peças por ordem, com a vírgula e o espaço no meio.",
    "Which quotes let a variable be replaced by its value?":
        "Que aspas deixam uma variável ser substituída pelo seu valor?",
    "Only double quotes interpolate, so a variable inside them shows its value.":
        "Só as aspas duplas interpolam, por isso uma variável dentro delas mostra o seu valor.",
    "What does ucfirst(\"hello\") give?": "O que dá ucfirst(\"hello\")?",
    "ucfirst makes only the first letter upper case.":
        "O ucfirst põe só a primeira letra em maiúscula.",
    "What does str_repeat(\"ab\", 3) give?": "O que dá str_repeat(\"ab\", 3)?",
    "str_repeat repeats the text the given number of times.":
        "O str_repeat repete o texto o número de vezes indicado.",
    "What does \"5\" . 3 give?": "O que dá \"5\" . 3?",
    "The dot joins text, so the number becomes part of the text and the result is 53.":
        "O ponto junta texto, por isso o número passa a fazer parte do texto e o resultado é 53.",
    "Which function counts the words in a text?":
        "Que função conta as palavras de um texto?",
    "str_word_count splits the text into words and counts them.":
        "O str_word_count divide o texto em palavras e conta-as.",

    # ---- nivel 6: listas e arrays ----
    "Which function counts the elements of an array?":
        "Que função conta os elementos de um array?",
    "count returns the number of elements, while strlen measures text.":
        "O count devolve o número de elementos, enquanto o strlen mede texto.",
    "What does count([4, 5, 6]) give?": "O que dá count([4, 5, 6])?",
    "The array holds three elements, so count gives 3.":
        "O array tem três elementos, por isso o count dá 3.",
    "What does [10, 20, 30][0] give?": "O que dá [10, 20, 30][0]?",
    "Arrays start at index zero, so index 0 holds 10.":
        "Os arrays começam no índice zero, por isso o índice 0 tem 10.",
    "What does [10, 20, 30][2] give?": "O que dá [10, 20, 30][2]?",
    "Index 2 is the third element, which is 30.":
        "O índice 2 é o terceiro elemento, que é 30.",
    "Which index does the last element of a three-element array have?":
        "Que índice tem o último elemento de um array de três elementos?",
    "Indexes run from 0, so a three-element array ends at index 2.":
        "Os índices vão de 0, por isso um array de três elementos acaba no índice 2.",
    "What happens when you read an index that does not exist?":
        "O que acontece quando lês um índice que não existe?",
    "PHP warns and gives null": "O PHP avisa e dá null",
    "An unknown index raises a warning and the value is null, so the program continues.":
        "Um índice desconhecido dá um aviso e o valor é null, por isso o programa continua.",
    "How do you add 4 to the end of an array?":
        "Como acrescentas 4 ao fim de um array?",
    "Empty square brackets append the value at the end of the array.":
        "Parênteses retos vazios acrescentam o valor no fim do array.",
    "Which function adds an element to the end of an array?":
        "Que função acrescenta um elemento ao fim de um array?",
    "array_push adds one or more values at the end and returns the new length.":
        "O array_push acrescenta um ou mais valores no fim e devolve o novo comprimento.",
    "Which function sums the values of an array?":
        "Que função soma os valores de um array?",
    "array_sum adds every number in the array and returns the total.":
        "O array_sum soma todos os números do array e devolve o total.",
    "What does array_sum([10, 20, 30]) give?":
        "O que dá array_sum([10, 20, 30])?",
    "Ten plus twenty plus thirty is sixty.":
        "Dez mais vinte mais trinta é sessenta.",
    "Which function gives the largest value of an array?":
        "Que função dá o maior valor de um array?",
    "max reads the whole array and returns the biggest value.":
        "O max lê o array todo e devolve o maior valor.",
    "What does max([10, 20, 30]) give?": "O que dá max([10, 20, 30])?",
    "The largest of the three values is 30.":
        "O maior dos três valores é 30.",
    "Which function gives the smallest value of an array?":
        "Que função dá o menor valor de um array?",
    "min reads the array and returns the smallest value.":
        "O min lê o array e devolve o menor valor.",
    "Which loop visits each element of an array?":
        "Que ciclo visita cada elemento de um array?",
    "foreach takes each value of the array in turn, without an index.":
        "O foreach toma cada valor do array por sua vez, sem índice.",
    "What does foreach over an array do with each value?":
        "O que faz o foreach sobre um array com cada valor?",
    "Gives it to the loop variable in turn":
        "Dá-o à variável do ciclo, por sua vez",
    "The loop runs once per element, and the loop variable holds the current value.":
        "O ciclo corre uma vez por elemento, e a variável do ciclo tem o valor atual.",
    "Which function applies a conversion to every element of an array?":
        "Que função aplica uma conversão a cada elemento de um array?",
    "array_map runs the function on every element and returns a new array.":
        "O array_map corre a função em cada elemento e devolve um array novo.",
    "What does array_map('intval', ['1', '2']) give?":
        "O que dá array_map('intval', ['1', '2'])?",
    "intval converts each text piece into a number, so the result is two integers.":
        "O intval converte cada peça de texto num número, por isso o resultado são dois inteiros.",
    "Which function sorts an array in place?":
        "Que função ordena um array no local?",
    "sort orders the values and changes the array itself.":
        "O sort ordena os valores e muda o próprio array.",
    "sort orders the values in place, so the array reads 1, 2, 3.":
        "O sort ordena os valores no local, por isso o array fica 1, 2, 3.",
    "Which function cuts a piece out of an array?":
        "Que função corta um pedaço de um array?",
    "array_slice takes a start index and an optional length, like substr for text.":
        "O array_slice toma um índice inicial e um comprimento opcional, como o substr para texto.",
    "What does array_slice([10, 20, 30], 1) give?":
        "O que dá array_slice([10, 20, 30], 1)?",
    "Starting at index 1 keeps the second and third values.":
        "Começar no índice 1 mantém o segundo e o terceiro valores.",
    "What does count($a) return after $a = []; $a[] = 5;?":
        "O que devolve count($a) depois de $a = []; $a[] = 5;?",
    "One value was appended, so the array now holds one element.":
        "Foi acrescentado um valor, por isso o array tem agora um elemento.",
    "How do you read the number of elements of an array inside a loop?":
        "Como lês o número de elementos de um array dentro de um ciclo?",
    "count gives the number of elements and works anywhere, including the loop condition.":
        "O count dá o número de elementos e funciona em qualquer sítio, incluindo a condição do ciclo.",
    "Which operator appends a value to an array?":
        "Que operador acrescenta um valor a um array?",
    "Empty square brackets after the variable name append at the end.":
        "Parênteses retos vazios depois do nome da variável acrescentam no fim.",
    "What does in_array(2, [1, 2, 3]) give?":
        "O que dá in_array(2, [1, 2, 3])?",
    "in_array checks whether the value appears anywhere in the array.":
        "O in_array verifica se o valor aparece em algum ponto do array.",
    "What does array_sum([]) give?": "O que dá array_sum([])?",
    "The sum of no values is zero.": "A soma de nenhum valor é zero.",
    "What does max([]) give in PHP 8?": "O que dá max([]) no PHP 8?",
    "An empty array has no maximum, so PHP 8 raises a ValueError.":
        "Um array vazio não tem máximo, por isso o PHP 8 dá um ValueError.",
    "Adding the three values gives 6.": "Somar os três valores dá 6.",
    "Only 15 is above 10, so the counter ends at 1.":
        "Só 15 está acima de 10, por isso o contador acaba em 1.",
    "The line is cut at the spaces, giving three pieces.":
        "A linha é cortada nos espaços, dando três peças.",

    # ---- nivel 7: funcoes e ambito ----
    "Which keyword defines a function in PHP?":
        "Que palavra-chave define uma função em PHP?",
    "function names the function, takes the parameter list and opens the body.":
        "O function dá nome à função, recebe a lista de parâmetros e abre o corpo.",
    "What must a function do to give a value back to the caller?":
        "O que tem uma função de fazer para devolver um valor a quem chama?",
    "return ends the function and hands the value to the caller.":
        "O return termina a função e entrega o valor a quem chama.",
    "What does a function give back when it has no return?":
        "O que devolve uma função quando não tem return?",
    "A function without a return gives null, which prints as an empty text.":
        "Uma função sem return dá null, que se imprime como texto vazio.",
    "Where does a parameter live?": "Onde vive um parâmetro?",
    "Everywhere in the file": "Em todo o ficheiro",
    "In the global array": "No array global",
    "Inside the function only": "Só dentro da função",
    "Parameters are local names that exist only while the function runs.":
        "Os parâmetros são nomes locais que só existem enquanto a função corre.",
    "What is the scope of a variable created inside a function?":
        "Qual é o âmbito de uma variável criada dentro de uma função?",
    "A local variable disappears when the function ends and is invisible outside.":
        "Uma variável local desaparece quando a função termina e é invisível fora.",
    "Can a function see a global variable directly?":
        "Uma função vê uma variável global diretamente?",
    "No, it needs global or a parameter": "Não, precisa de global ou de um parâmetro",
    "Only when the name is short": "Só quando o nome é curto",
    "PHP keeps function scope separate, so a global has to be passed in or named with global.":
        "O PHP mantém o âmbito da função separado, por isso uma global tem de ser passada ou nomeada com global.",
    "What does global $total; inside a function do?":
        "O que faz global $total; dentro de uma função?",
    "Points the name at the global variable": "Aponta o nome para a variável global",
    "The global keyword makes the function use the variable from the file scope.":
        "A palavra-chave global faz a função usar a variável do âmbito do ficheiro.",
    "The call passes 2 and 3, the function returns 5, and echo prints it.":
        "A chamada passa 2 e 3, a função devolve 5, e o echo imprime-o.",
    "The function doubles the value it receives, so 7 becomes 14.":
        "A função duplica o valor que recebe, por isso 7 fica 14.",
    "What are the values given to a function called?":
        "Como se chamam os valores dados a uma função?",
    "The caller passes arguments, and the function receives them as parameters.":
        "Quem chama passa argumentos, e a função recebe-os como parâmetros.",
    "How many values can a function return with one return?":
        "Quantos valores pode uma função devolver com um return?",
    "As many as it wants": "Quantos quiser",
    "return hands back a single value, which can be an array when several are needed.":
        "O return entrega um só valor, que pode ser um array quando são precisos vários.",
    "The parameter receives Ada and the returned text is Hi, Ada.":
        "O parâmetro recebe Ada e o texto devolvido é Hi, Ada.",
    "What happens when you call a function with too few arguments?":
        "O que acontece quando chamas uma função com poucos argumentos?",
    "PHP raises an ArgumentCountError": "O PHP dá um ArgumentCountError",
    "The missing value is 0": "O valor em falta é 0",
    "The function returns null": "A função devolve null",
    "A required parameter without a value is an error in PHP 8.":
        "Um parâmetro obrigatório sem valor é um erro no PHP 8.",
    "Which keyword stops a function and returns a value?":
        "Que palavra-chave para uma função e devolve um valor?",
    "return leaves the function at once and hands the value to the caller.":
        "O return sai da função de imediato e entrega o valor a quem chama.",
    "What does exit do inside a function?":
        "O que faz o exit dentro de uma função?",
    "Returns to the caller": "Volta para quem chama",
    "Stops the whole program": "Para o programa todo",
    "exit ends the script, not just the function that called it.":
        "O exit termina o script, não só a função que o chamou.",
    "A function that returns null": "Uma função que devolve null",
    "A function called twice": "Uma função chamada duas vezes",
    "Recursion needs a base case, or the calls never stop.":
        "A recursão precisa de um caso base, senão as chamadas nunca param.",
    "Which call is correct for a function total($a, $b)?":
        "Que chamada está correta para uma função total($a, $b)?",
    "Arguments go between parentheses, separated by commas.":
        "Os argumentos vão entre parênteses, separados por vírgulas.",
    "What does a default parameter allow?":
        "O que permite um parâmetro por omissão?",
    "Calling the function without that argument":
        "Chamar a função sem esse argumento",
    "A parameter with a default value can be left out of the call.":
        "Um parâmetro com valor por omissão pode ficar de fora da chamada.",
    "Which is a valid function name in PHP?":
        "Qual é um nome de função válido em PHP?",
    "A function name starts with a letter or underscore and holds no spaces or dashes.":
        "Um nome de função começa com uma letra ou underscore e não tem espaços nem hífenes.",
    "Are function names case-sensitive in PHP?":
        "Os nomes de funções em PHP distinguem maiúsculas de minúsculas?",
    "No, they ignore case": "Não, ignoram as maiúsculas",
    "PHP finds totalSum and totalsum as the same function, but variable names do differ by case.":
        "O PHP encontra totalSum e totalsum como a mesma função, mas os nomes de variáveis distinguem maiúsculas.",
    "twice(4) gives 8, and adding the outer 4 gives 12.":
        "twice(4) dá 8, e somar o 4 de fora dá 12.",
    "Does changing a parameter inside the function change the caller's variable?":
        "Mudar um parâmetro dentro da função muda a variável de quem chama?",
    "No, the function gets a copy of the value":
        "Não, a função recebe uma cópia do valor",
    "The parameter is a local copy, so the caller keeps its own value.":
        "O parâmetro é uma cópia local, por isso quem chama fica com o seu valor.",
    "bump returns 2 but the outer $x stays 1, so the pieces print 2 then 1.":
        "O bump devolve 2 mas o $x de fora fica 1, por isso as peças imprimem 2 e depois 1.",
    "Why break a long program into functions?":
        "Porque dividir um programa longo em funções?",
    "To make it run faster": "Para correr mais depressa",
    "To reuse code and keep each part small": "Para reutilizar código e manter cada parte pequena",
    "Small functions are easier to read, test and call again.":
        "Funções pequenas são mais fáceis de ler, testar e chamar outra vez.",
    "The chain of function calls still running": "A cadeia de chamadas ainda em curso",
    "The list of global variables": "A lista de variáveis globais",
    "The order of the file": "A ordem do ficheiro",
    "Each call waits on the stack until the function it called returns.":
        "Cada chamada espera na pilha até a função que chamou retornar.",
    "What happens when a function calls itself with no base case?":
        "O que acontece quando uma função se chama a si própria sem caso base?",
    "The program runs out of memory or time": "O programa fica sem memória ou tempo",
    "It stops after ten calls": "Para depois de dez chamadas",
    "Without a base case the calls never stop, until PHP gives up.":
        "Sem caso base as chamadas nunca param, até o PHP desistir.",
    "The inner call gives 4, and squaring 4 gives 16.":
        "A chamada interior dá 4, e 4 ao quadrado dá 16.",
    "Where do you put the function so a call later in the file works?":
        "Onde pões a função para uma chamada mais à frente no ficheiro funcionar?",
    "Only after the call": "Só depois da chamada",
    "Only inside another function": "Só dentro de outra função",
    "Only in another file": "Só noutro ficheiro",
    "Anywhere at the top level of the file": "Em qualquer ponto do nível de topo do ficheiro",
    "PHP reads top-level declarations before running the file, so the order does not matter.":
        "O PHP lê as declarações de topo antes de correr o ficheiro, por isso a ordem não importa.",
    "What does a void function mean?": "O que significa uma função void?",
    "It returns nothing useful": "Não devolve nada útil",
    "It takes no parameters": "Não recebe parâmetros",
    "It cannot be called": "Não pode ser chamada",
    "The function does its work but gives no value back to the caller.":
        "A função faz o seu trabalho mas não devolve valor a quem chama.",
    "The function multiplies the two parameters, so 3 times 4 is 12.":
        "A função multiplica os dois parâmetros, por isso 3 vezes 4 é 12.",

    # ---- nivel 8: mapas e conjuntos ----
    "What is a PHP array with named keys called?":
        "Como se chama um array de PHP com chaves nomeadas?",
    "An associative array maps names or numbers to values, as in ['a' => 1].":
        "Um array associativo liga nomes ou números a valores, como em ['a' => 1].",
    "How do you read the value under the key name in $m = ['name' => 'Ada']?":
        "Como lês o valor da chave name em $m = ['name' => 'Ada']?",
    "Square brackets with the key read the stored value.":
        "Parênteses retos com a chave leem o valor guardado.",
    "How do you add a key to an array?": "Como acrescentas uma chave a um array?",
    "Assigning under a key stores the value or replaces the old one.":
        "Atribuir sob uma chave guarda o valor ou substitui o antigo.",
    "Which function tests whether a key exists, even when its value is null?":
        "Que função testa se uma chave existe, mesmo quando o valor é null?",
    "array_key_exists looks at the key alone, so a null value still counts as present.":
        "O array_key_exists olha só para a chave, por isso um valor null continua a contar como presente.",
    "What does isset($m['age']) test?": "O que testa isset($m['age'])?",
    "That the key exists and its value is not null":
        "Que a chave existe e o valor não é null",
    "That the key exists at all": "Que a chave existe de todo",
    "That the value is a number": "Que o valor é um número",
    "That the array is empty": "Que o array está vazio",
    "isset is false for a missing key and also for a key that holds null.":
        "O isset é falso para uma chave em falta e também para uma chave com null.",
    "What does $m['x'] ?? 0 give when the key is missing?":
        "O que dá $m['x'] ?? 0 quando a chave falta?",
    "The ?? operator gives the right side when the left is missing or null.":
        "O operador ?? dá o lado direito quando o esquerdo falta ou é null.",
    "Which function lists the keys of an array?":
        "Que função lista as chaves de um array?",
    "array_keys returns the keys in a new array.":
        "O array_keys devolve as chaves num array novo.",
    "Which function lists the values of an array?":
        "Que função lista os valores de um array?",
    "array_values returns the values in a new array, without the keys.":
        "O array_values devolve os valores num array novo, sem as chaves.",
    "What does count(['a' => 1, 'b' => 2]) give?":
        "O que dá count(['a' => 1, 'b' => 2])?",
    "The array holds two key-value pairs, so count gives 2.":
        "O array tem dois pares chave-valor, por isso o count dá 2.",
    "Which function removes duplicate values from an array?":
        "Que função remove valores repetidos de um array?",
    "array_unique keeps the first occurrence of each value and drops the rest.":
        "O array_unique guarda a primeira ocorrência de cada valor e deita fora as outras.",
    "What does array_unique([1, 2, 2, 3]) give?":
        "O que dá array_unique([1, 2, 2, 3])?",
    "The repeated 2 is dropped, leaving 1, 2 and 3.":
        "O 2 repetido é descartado, ficando 1, 2 e 3.",
    "Which function counts how many times each value appears?":
        "Que função conta quantas vezes cada valor aparece?",
    "array_count_values returns a map from each value to its number of occurrences.":
        "O array_count_values devolve um mapa de cada valor para o seu número de ocorrências.",
    "What does array_count_values(['a', 'b', 'a']) give?":
        "O que dá array_count_values(['a', 'b', 'a'])?",
    "The value a appears twice and b once, and the map shows those counts.":
        "O valor a aparece duas vezes e o b uma, e o mapa mostra essas contagens.",
    "Which function tells whether a value is in an array?":
        "Que função diz se um valor está num array?",
    "in_array walks the values and returns true when it finds the one asked for.":
        "O in_array percorre os valores e devolve true quando encontra o pedido.",
    "The value 2 appears in the array, so the test is true.":
        "O valor 2 aparece no array, por isso o teste é verdadeiro.",
    "How do you walk a map and see both key and value?":
        "Como percorres um mapa e vês a chave e o valor?",
    "The arrow form gives the key and the value on every pass.":
        "A forma com seta dá a chave e o valor em cada passagem.",
    "The key b holds 2, so echo prints 2.":
        "A chave b tem 2, por isso o echo imprime 2.",
    "Assigning under an existing key replaces the old value.":
        "Atribuir sob uma chave existente substitui o valor antigo.",
    "Each line adds one to the stored count, so the result is 2.":
        "Cada linha soma um à contagem guardada, por isso o resultado é 2.",
    "The map gets one entry per value, so it holds three keys.":
        "O mapa fica com uma entrada por valor, por isso tem três chaves.",
    "The duplicate 2 is dropped, leaving two distinct values.":
        "O 2 repetido é descartado, ficando dois valores distintos.",
    "Why use the keys of an array to remember seen values?":
        "Porque usar as chaves de um array para lembrar valores vistos?",
    "The values become sorted": "Os valores ficam ordenados",
    "A key exists only once, so the lookup answers have I seen this":
        "Uma chave existe só uma vez, por isso a procura responde já vi isto",
    "The array stays empty": "O array fica vazio",
    "The keys are printed": "As chaves são impressas",
    "A key can be present only once, which is exactly what remembering seen values needs.":
        "Uma chave só pode estar presente uma vez, que é exatamente o que lembrar valores vistos precisa.",
    "array_keys gives a and b, and implode joins them with a comma.":
        "O array_keys dá a e b, e o implode junta-os com uma vírgula.",
    "The key is missing, so the ?? operator gives the fallback text.":
        "A chave falta, por isso o operador ?? dá o texto alternativo.",
    "The key exists and holds 0, which is not null, so isset is true.":
        "A chave existe e tem 0, que não é null, por isso o isset é verdadeiro.",
    "isset is false when the value is null, even though the key exists.":
        "O isset é falso quando o valor é null, mesmo que a chave exista.",
    "Which test finds a key that exists but holds null?":
        "Que teste encontra uma chave que existe mas tem null?",
    "Only array_key_exists looks at the key alone, so a null value is still found.":
        "Só o array_key_exists olha para a chave sozinha, por isso um valor null ainda é encontrado.",
    "What does empty($m['x']) tell you?":
        "O que te diz empty($m['x'])?",
    "That the key exists": "Que a chave existe",
    "That the array has one item": "Que o array tem um item",
    "That the value is null only": "Que o valor é só null",
    "That the key is missing or holds a falsy value":
        "Que a chave falta ou tem um valor falso",
    "empty is true for a missing key and for values like 0, an empty text and null.":
        "O empty é verdadeiro para uma chave em falta e para valores como 0, texto vazio e null.",
    "How do you count the occurrences of a value you read in a loop?":
        "Como contas as ocorrências de um valor que lês num ciclo?",
    "The ?? form starts a missing count at zero and adds one on every sighting.":
        "A forma com ?? começa uma contagem em falta em zero e soma um em cada avistamento.",
    "The value 5 appears twice, so the map gives 2.":
        "O valor 5 aparece duas vezes, por isso o mapa dá 2.",
}
