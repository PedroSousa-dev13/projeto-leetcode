"""Gera Content/lessons/lessons.json (ingles) a partir de lessons.pt.json (portugues).

    python tools/build-english-lessons.py

O portugues e a fonte escrita a mao (lessons.pt.json). Este script aplica a tabela
PROSE (frase a frase) e a tabela PHRASES (fragmentos dentro de codigo e saidas) e
recusa-se a escrever se ficar texto portugues por traduzir.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "CodeQuest" / "Content" / "lessons"
PT_OUT = FOLDER / "lessons.pt.json"    # portugues (fonte escrita a mao)
EN_OUT = FOLDER / "lessons.json"       # ingles (gerado por este script)
# A fonte e o ficheiro portugues. Na primeira vez ainda nao existe: usa-se o
# lessons.json antigo, que estava escrito em portugues.
SOURCE = PT_OUT if PT_OUT.exists() else EN_OUT

PROSE = {
    # ---- licao 1 ----
    "O teu primeiro programa: escrever texto no ecrã e ler o que o utilizador escreve.":
        "Your first program: write text to the screen and read what the user types.",
    "Um programa é uma lista de instruções que o computador executa por ordem. A primeira coisa que se aprende é fazê-lo escrever texto no ecrã e, logo a seguir, ler o que o utilizador escreve.":
        "A program is a list of instructions that the computer runs in order. The first thing you learn is to make it write text to the screen and then read what the user types.",
    "Toda a interação com o utilizador passa por aqui: mostrar resultados, pedir dados e confirmar ações. É também o primeiro sítio onde vês se o programa está a fazer o que pensas - imprimir valores é a técnica de depuração mais antiga e mais usada.":
        "Every interaction with the user goes through here: showing results, asking for data and confirming actions. It is also the first place where you see whether the program does what you think - printing values is the oldest and most used debugging technique.",
    "Ferramentas de linha de comandos": "Command-line tools",
    "Programas que mostram relatórios, avisos e pedem confirmação antes de continuar.":
        "Programs that show reports and warnings, and ask for confirmation before they continue.",
    "Depuração rápida": "Quick debugging",
    "Imprimir uma variável a meio do código para perceber o valor real que lá está - sem depurador.":
        "Print a variable in the middle of the code to see the real value it holds - without a debugger.",
    "Saída de dados processados": "Output of processed data",
    "Transformar resultados (somas, contagens, texto alterado) em algo legível para quem usa o programa.":
        "Turn results (sums, counts, changed text) into something readable for the person using the program.",
    "Escrever uma linha": "Write one line",
    "A instrução de saída recebe um texto (uma string, entre aspas) e mostra-o no ecrã. Repara que cada linguagem tem a sua forma: em Python é uma função, em C# e Java um método, em C++ um operador de stream.":
        "The output statement takes text (a string, in quotes) and shows it on the screen. Each language has its own form: in Python it is a function, in C# and Java a method, in C++ a stream operator.",
    "Ler e responder": "Read and answer",
    "Para responder ao utilizador, o programa lê uma linha do teclado (input), guarda-a numa variável e junta-a a outro texto. Em Python há f-strings e em C# interpolação ($\"...\"); em Java e C++ concatenas com + ou <<.":
        "To answer the user, the program reads a line from the keyboard (input), stores it in a variable and joins it to other text. Python has f-strings and C# has interpolation ($\"...\"); in Java and C++ you join with + or <<.",
    "Aprofundar: entrada, processamento, saída": "Going deeper: input, processing, output",
    "Qualquer programa, por mais complicado que seja, encaixa neste ciclo: recebe dados (input), transforma-os (processamento) e mostra o resultado (output). Este módulo cobre as duas pontas. Antes de resolveres um exercício, identifica sempre as três partes: o que me chega, o que tenho de fazer, o que tenho de imprimir. Nos módulos seguintes o processamento cresce (ciclos, listas, funções), mas a estrutura mantém-se. Uma dica prática: imprime valores intermédios quando o resultado estiver errado - ver o que realmente está na variável poupa horas a adivinhar.":
        "Every program, however complicated, fits this cycle: it takes data (input), changes it (processing) and shows the result (output). This module covers both ends. Before you solve an exercise, always name the three parts: what arrives, what I must do, what I must print. In the next modules the processing grows (loops, lists, functions), but the structure stays. A practical tip: print intermediate values when the result is wrong - seeing what the variable really holds saves hours of guessing.",
    "Esquecer as aspas no texto: print(Olá)": "Forgetting the quotes around text: print(Hello)",
    "Sem aspas, Olá é interpretado como o nome de uma variável - que não existe.":
        "Without quotes, Hello is read as the name of a variable - one that does not exist.",
    "Põe o texto entre aspas: print(\"Olá\").": "Put the text in quotes: print(\"Hello\").",
    "Imprimir a etiqueta em vez do valor: print(\"sum\")":
        "Printing the label instead of the value: print(\"sum\")",
    "Aspas em volta de um nome imprimem o texto, não o conteúdo da variável.":
        "Quotes around a name print the text, not the contents of the variable.",
    "Remove as aspas quando queres o valor: print(sum).":
        "Remove the quotes when you want the value: print(sum).",
    "Apresentação": "Introduction",
    "Lê o nome e a idade do utilizador (uma linha cada) e imprime: Olá, <nome>! Tens <idade> anos.":
        "Read the user's name and age (one per line) and print: Hello, <name>! You are <age> years old.",
    "Lê com input() duas vezes e junta tudo numa f-string (ou com + em Java/C++).":
        "Read with input() twice and join everything in an f-string (or with + in Java/C++).",
    "entrada: Ada / 36\nOlá, Ada! Tens 36 anos.":
        "input: Ada / 36\nHello, Ada! You are 36 years old.",
    "As instruções correm de cima para baixo, uma de cada vez.":
        "Instructions run from top to bottom, one at a time.",
    "Texto vai entre aspas - é isso que o distingue de nomes de variáveis.":
        "Text goes in quotes - that is what tells it apart from variable names.",
    "Cada linguagem tem a sua instrução de saída, mas o resultado é o mesmo.":
        "Each language has its own output statement, but the result is the same.",

    # ---- licao 2 ----
    "Inteiros, decimais e as regras das contas - incluindo a divisão que corta casas.":
        "Whole numbers, decimals and the rules of arithmetic - including the division that drops places.",
    "Os números dividem-se sobretudo em inteiros (int) e decimais (float/double). A diferença determina o resultado das contas - e uma divisão entre inteiros não dá casas decimais.":
        "Numbers are mostly whole numbers (int) and decimals (float/double). The difference decides the result of the arithmetic - and a division between whole numbers gives no decimal places.",
    "Quase tudo o que vês num ecrã é um número tratado: preços, médias, coordenadas, contadores. E metade dos bugs esquisitos vem de tipos - um int onde devia estar um double, ou uma divisão que devia ser decimal e foi inteira.":
        "Almost everything you see on a screen is a processed number: prices, averages, coordinates, counters. And half of the odd bugs come from types - an int where a double belongs, or a division that should have decimals and ran on whole numbers.",
    "Cálculos do dia a dia": "Everyday calculations",
    "Totais de compras, médias de notas, conversões de unidades e IVA.":
        "Shopping totals, grade averages, unit conversions and VAT.",
    "Métricas de jogos e apps": "Game and app metrics",
    "XP, percentagens de progresso, pontuações e contadores de streak.":
        "XP, progress percentages, scores and streak counters.",
    "Ciência e engenharia": "Science and engineering",
    "Áreas, velocidades e probabilidades - onde a precisão decimal conta.":
        "Areas, speeds and probabilities - where decimal precision matters.",
    "Operadores e divisão inteira": "Operators and whole-number division",
    "Somar, subtrair e multiplicar funcionam como na matemática. Já a divisão depende do tipo: 7 / 2 dá 3 entre inteiros e 3.5 entre decimais. O resto obtém-se com %.":
        "Adding, subtracting and multiplying work as in maths. Division depends on the type: 7 / 2 gives 3 between whole numbers and 3.5 between decimals. The remainder comes from %.",
    "Ler números do teclado": "Read numbers from the keyboard",
    "O que chega do teclado é sempre texto. Antes de fazer contas tens de converter: int(), int.Parse, Integer.parseInt ou std::cin para um int.":
        "What arrives from the keyboard is always text. Before doing arithmetic you must convert: int(), int.Parse, Integer.parseInt or std::cin into an int.",
    "Aprofundar: inteiros vs decimais na prática":
        "Going deeper: whole numbers vs decimals in practice",
    "A regra prática: usa int quando estás a contar coisas (jogadores, itens, linhas) e double quando estás a medir (médias, percentagens, distâncias). Em C# e Java há ainda decimal/BigDecimal para dinheiro, porque double não representa 0.10 com exatidão. Em Python, / devolve sempre float e // força a divisão inteira. Cuidado ao comparar floats: 0.1 + 0.2 != 0.3 - compara com uma tolerância (abs(a - b) < 0.0001) em vez de ==.":
        "The practical rule: use int when you count things (players, items, lines) and double when you measure (averages, percentages, distances). C# and Java also have decimal/BigDecimal for money, because double does not represent 0.10 exactly. In Python, / always returns a float and // forces whole-number division. Be careful when comparing floats: 0.1 + 0.2 != 0.3 - compare with a tolerance (abs(a - b) < 0.0001) instead of ==.",
    "Dividir dois int à espera de decimais: 7 / 2 → 3":
        "Dividing two ints and expecting decimals: 7 / 2 → 3",
    "Quando ambos são inteiros, a divisão é inteira e corta as casas decimais.":
        "When both are whole numbers the division is whole and drops the decimal places.",
    "Converte primeiro: (double) a / b, 7 / 2.0 em Python ou a / (double) b em C++.":
        "Convert first: (double) a / b, 7 / 2.0 in Python or a / (double) b in C++.",
    "Ler o número como texto e tentar somar":
        "Reading the number as text and trying to add it",
    "\"5\" + \"3\" junta o texto (53) em vez de somar.":
        "\"5\" + \"3\" joins the text (53) instead of adding.",
    "Converte antes: int(input()), int.Parse, Integer.parseInt ou cin >> n.":
        "Convert first: int(input()), int.Parse, Integer.parseInt or cin >> n.",
    "Média de três notas": "Average of three grades",
    "Lê três notas inteiras e imprime a média com uma casa decimal.":
        "Read three whole grades and print the average with one decimal place.",
    "Soma e divide por 3.0 para obteres um resultado decimal.":
        "Add them and divide by 3.0 to get a decimal result.",
    "entrada: 10 15 17\n14.0": "input: 10 15 17\n14.0",
    "int guarda inteiros; double/float guarda decimais.":
        "int stores whole numbers; double/float stores decimals.",
    "Divisão entre inteiros trunca as casas decimais.":
        "Division between whole numbers truncates the decimal places.",
    "Converte o texto para número antes de calcular.":
        "Convert the text to a number before you calculate.",

    # ---- licao 3 ----
    "if, else e else if: escolher que caminho o programa segue.":
        "if, else and else if: choosing which path the program takes.",
    "Um programa decide com condições: compara valores e escolhe que bloco executar. A estrutura base é if / else if / else.":
        "A program decides with conditions: it compares values and chooses which block to run. The base structure is if / else if / else.",
    "Um programa que corre sempre as mesmas instruções não serve para nada real. As decisões são o que permite reagir a dados diferentes - validar, escolher, classificar e evitar erros antes de acontecerem.":
        "A program that always runs the same instructions is of no real use. Decisions are what let you react to different data - validate, choose, classify and stop errors before they happen.",
    "Validação de dados": "Data validation",
    "Rejeitar idades negativas, emails sem @ ou notas acima de 20.":
        "Reject negative ages, emails without @ or grades above 20.",
    "Regras de negócio": "Business rules",
    "Descontos por cliente, portes grátis acima de um valor, aprovação de créditos.":
        "Discounts per customer, free shipping above an amount, credit approval.",
    "Jogos": "Games",
    "Vida do jogador, colisões, se um nível está desbloqueado.":
        "Player health, collisions, whether a level is unlocked.",
    "As comparações produzem verdadeiro ou falso: ==, !=, <, >, <=, >=. O bloco do if só corre quando a condição é verdadeira; caso contrário segue-se o else.":
        "Comparisons produce true or false: ==, !=, <, >, <=, >=. The if block runs only when the condition is true; otherwise the else runs.",
    "Várias decisões encadeadas": "Several chained decisions",
    "Com else if (elif em Python) encadeias casos. A primeira condição verdadeira ganha e as seguintes são ignoradas - por isso a ordem importa. Cuidado com = (atribuição) vs == (comparação).":
        "With else if (elif in Python) you chain cases. The first true condition wins and the next ones are ignored - so order matters. Watch out for = (assignment) vs == (comparison).",
    "Aprofundar: condições compostas e curto-circuito":
        "Going deeper: combined conditions and short-circuit",
    "Combina condições com E (and/&&), OU (or/||) e NÃO (not/!). Repara na avaliação de curto-circuito: em a > 0 && 10 / a > 2, a segunda parte nem corre quando a é 0 - é isso que evita a divisão por zero. Lê as condições como frases em português antes de as escreveres: \"se o utilizador está autenticado e é admin\". Se precisares de mais de três condições encadeadas, normalmente esconde-se aí uma regra que merece um nome (uma função) ou uma tabela.":
        "Combine conditions with AND (and/&&), OR (or/||) and NOT (not/!). Note the short-circuit: in a > 0 && 10 / a > 2 the second part does not even run when a is 0 - that is what avoids the division by zero. Read the conditions as sentences before you write them: \"if the user is signed in and is an admin\". If you need more than three chained conditions, a rule that deserves a name (a function) or a table is usually hidden there.",
    "if (x = 5) em vez de x == 5": "if (x = 5) instead of x == 5",
    "= atribui e devolve o valor atribuído - em C# é erro de compilação, em C/C++ é sempre verdadeiro (5 é diferente de 0).":
        "= assigns and returns the assigned value - in C# it is a compile error, in C/C++ it is always true (5 is not 0).",
    "Usa == para comparar.": "Use == to compare.",
    "elif mal ordenado: testar >= 75 antes de >= 90":
        "elif in the wrong order: testing >= 75 before >= 90",
    "A primeira condição verdadeira ganha - um 95 cairia no caso do 75.":
        "The first true condition wins - a 95 would fall into the 75 case.",
    "Ordena os casos do mais restrito para o mais geral.":
        "Order the cases from the strictest to the most general.",
    "Classificar um triângulo": "Classify a triangle",
    "Lê três comprimentos inteiros e imprime equilátero, isósceles, escaleno ou inválido (se algum lado for 0 ou a soma dos dois menores não passar o maior).":
        "Read three whole lengths and print equilateral, isosceles, scalene or invalid (if any side is 0 or the two shortest do not add up to more than the longest).",
    "Valida primeiro; só depois compara os lados.":
        "Validate first; only then compare the sides.",
    "entrada: 3 3 5\nisósceles": "input: 3 3 5\nisosceles",
    "== compara; = atribui.": "== compares; = assigns.",
    "A ordem dos casos importa: o primeiro verdadeiro vence.":
        "The order of the cases matters: the first true one wins.",
    "E/OU combinam condições: and/or em Python, &&/|| em C#, Java e C++.":
        "AND/OR combine conditions: and/or in Python, &&/|| in C#, Java and C++.",

    # ---- licao 4 ----
    "for e while: repetir trabalho sem copiar código.":
        "for and while: repeat work without copying code.",
    "Ciclos repetem trabalho. Usa for quando sabes quantas vezes queres repetir e while enquanto uma condição se mantiver verdadeira.":
        "Loops repeat work. Use for when you know how many times to repeat, and while while a condition stays true.",
    "Tudo o que é \"para cada\" em computação é um ciclo: cada linha de ficheiro, cada produto do carrinho, cada inimigo do jogo. Sem ciclos, um programa só lida com um número fixo de dados - com ciclos, lida com 10 ou com 10 milhões.":
        "Everything that is \"for each\" in computing is a loop: each line of a file, each item in a cart, each enemy in a game. Without loops a program only handles a fixed amount of data - with loops it handles 10 or 10 million.",
    "Processar coleções de dados": "Process collections of data",
    "Ler todas as linhas de um ficheiro ou todos os números de uma entrada.":
        "Read every line of a file or every number of an input.",
    "Repetir até estabilizar": "Repeat until steady",
    "Calcular o máximo divisor comum, validar uma password até estar correta.":
        "Compute the greatest common divisor, check a password until it is right.",
    "Gerar padrões": "Generate patterns",
    "Tabelas de multiplicar, triângulos de asteriscos, paginação.":
        "Multiplication tables, triangles of stars, paging.",
    "for: repetir n vezes": "for: repeat n times",
    "O for percorre uma sequência. Em Python range(n) gera 0..n-1; em C#, Java e C++ o for clássico tem início, condição e incremento.":
        "The for walks a sequence. In Python range(n) gives 0..n-1; in C#, Java and C++ the classic for has a start, a condition and an increment.",
    "Acumular dentro do ciclo": "Accumulate inside the loop",
    "Um padrão comum é começar com uma variável acumuladora e atualizá-la a cada volta. O mesmo ciclo serve para contar, somar ou juntar texto.":
        "A common pattern is to start with an accumulator variable and update it on each turn. The same loop counts, adds or joins text.",
    "Aprofundar: escolher o ciclo certo": "Going deeper: choosing the right loop",
    "Usa for quando o número de voltas é conhecido (percorrer n itens) e while quando depende de uma condição (\"enquanto o utilizador não acertar\"). Dentro do ciclo podes interromper (break) ou saltar uma volta (continue) - mas cada break a mais torna o fluxo mais difícil de seguir. O erro clássico é esquecer a atualização da variável de controlo: while i < n: print(i) sem i += 1 corre para sempre. Em ciclos aninhados, usa contadores diferentes (i, j, k) e tem presente o custo: se ambos percorrem a mesma coleção, o total é O(n²).":
        "Use for when the number of turns is known (walking n items) and while when it depends on a condition (\"while the user has not guessed\"). Inside the loop you can stop it (break) or skip one turn (continue) - but each extra break makes the flow harder to follow. The classic error is to forget the update of the control variable: while i < n: print(i) without i += 1 runs forever. In nested loops use different counters (i, j, k) and keep the cost in mind: if both walk the same collection the total is O(n²).",
    "Ciclo infinito: esquecer o incremento": "Infinite loop: forgetting the increment",
    "A condição nunca fica falsa e o programa bloqueia (no exercício dá timeout).":
        "The condition never turns false and the program hangs (the exercise times out).",
    "Garante que algo muda em cada volta: i += 1 / i++.":
        "Make sure something changes on each turn: i += 1 / i++.",
    "Reinicializar o acumulador dentro do ciclo":
        "Resetting the accumulator inside the loop",
    "total = 0 em cada volta apaga o trabalho anterior - fica só o último valor.":
        "total = 0 on each turn wipes the earlier work - only the last value stays.",
    "Inicializa antes do ciclo e atualiza dentro.":
        "Initialise before the loop and update inside it.",
    "Contar dígitos": "Count digits",
    "Lê um número inteiro positivo e imprime quantos dígitos tem, sem o converter para texto.":
        "Read a positive whole number and print how many digits it has, without turning it into text.",
    "Repete enquanto n > 0, dividindo n por 10 e contando as voltas.":
        "Repeat while n > 0, dividing n by 10 and counting the turns.",
    "entrada: 94213\n5": "input: 94213\n5",
    "for para repetições contadas; while para repetir até algo mudar.":
        "for for counted repeats; while to repeat until something changes.",
    "Inicializa os acumuladores antes do ciclo.":
        "Initialise the accumulators before the loop.",
    "Um ciclo infinito acontece quando a condição nunca fica falsa.":
        "An infinite loop happens when the condition never turns false.",

    # ---- licao 5 ----
    "Texto como sequência: comprimento, índices, maiúsculas e divisão.":
        "Text as a sequence: length, indexes, upper case and splitting.",
    "Uma string é uma sequência de caracteres. Tens o comprimento, o acesso a cada letra, a conversão de maiúsculas e a divisão de texto em partes.":
        "A string is a sequence of characters. You have the length, access to each letter, conversion to upper case and splitting text into parts.",
    "Texto é o formato universal de comunicação: quase tudo o que entra (nomes, comandos, JSON, CSV) e sai de um programa é string. Dominar a manipulação de texto é dominar metade dos programas reais.":
        "Text is the universal format of communication: almost everything that enters (names, commands, JSON, CSV) and leaves a program is a string. Mastering text handling is mastering half of real programs.",
    "Validação de formulários": "Form validation",
    "Emails, códigos postais, palavras-passe - comprimento e caracteres certos.":
        "Emails, postal codes, passwords - the right length and characters.",
    "Processamento de texto": "Text processing",
    "Contar palavras, normalizar dados de CSV, pesquisar dentro de notas.":
        "Count words, clean up CSV data, search inside notes.",
    "Parsing de comandos": "Command parsing",
    "Dividir uma linha como 'add 3 5' no comando e nos argumentos.":
        "Split a line like 'add 3 5' into the command and the arguments.",
    "Comprimento e índices": "Length and indexes",
    "As posições começam em 0. len/length devolve o número de caracteres; aceder a um índice fora dos limites é um erro.":
        "Positions start at 0. len/length returns the number of characters; reading an index out of range is an error.",
    "Transformar texto": "Change text",
    "As bibliotecas de strings dão métodos prontos: converter em maiúsculas, procurar, dividir por espaços. Em Python split() devolve uma lista; em C# é string.Split(' ').":
        "String libraries give ready methods: convert to upper case, search, split on spaces. In Python split() returns a list; in C# it is string.Split(' ').",
    "Aprofundar: índices negativos e substrings":
        "Going deeper: negative indexes and substrings",
    "Em Python podes indexar do fim: palavra[-1] é a última letra. Noutras linguagens usa length - 1. Para extrair um pedaço há slices: palavra[0..3] em C#, substring(0, 3) em Java, substr(0, 3) em C++ e palavra[0:3] em Python. Em Java, == compara referências e não conteúdo - usa sempre equals() para comparar strings; em C++ usa std::string (com ==) em vez de char*. Validar o índice antes de o usar evita o IndexOutOfRangeException.":
        "In Python you can index from the end: word[-1] is the last letter. In other languages use length - 1. To take a piece there are slices: word[0..3] in C#, substring(0, 3) in Java, substr(0, 3) in C++ and word[0:3] in Python. In Java, == compares references, not contents - always use equals() to compare strings; in C++ use std::string (with ==) instead of char*. Checking the index before you use it avoids IndexOutOfRangeException.",
    "Aceder a word[word.Length] (usar o comprimento como índice)":
        "Reading word[word.Length] (using the length as an index)",
    "O último índice válido é length - 1 - estás a pedir um caractere a mais.":
        "The last valid index is length - 1 - you are asking for one character too many.",
    "Usa length - 1 (ou o índice negativo em Python).":
        "Use length - 1 (or the negative index in Python).",
    "Comparar strings com == em Java": "Comparing strings with == in Java",
    "Compara referências, não o conteúdo - pode falhar mesmo com texto igual.":
        "It compares references, not contents - it can fail even with the same text.",
    "Usa equals() (ou equalsIgnoreCase quando não distingue maiúsculas).":
        "Use equals() (or equalsIgnoreCase when case does not matter).",
    "Contar palavras de uma frase": "Count the words in a sentence",
    "Lê uma linha e imprime quantas palavras tem (separadas por um ou mais espaços).":
        "Read a line and print how many words it has (separated by one or more spaces).",
    "Divide por espaços e conta apenas as partes não vazias.":
        "Split on spaces and count only the parts that are not empty.",
    "entrada:  Olá  mundo do   código\n4": "input:  Hello  big   world\n4",
    "Os índices começam em 0 e vão até length - 1.":
        "Indexes start at 0 and go up to length - 1.",
    "Em muitas linguagens as strings são imutáveis: transformar devolve uma nova.":
        "In many languages strings are immutable: changing one returns a new one.",
    "split separa texto em partes; junta-se com join ou concatenação.":
        "split breaks text into parts; join or concatenation puts it back.",

    # ---- licao 6 ----
    "Guardar muitos valores numa variável e percorrê-los.":
        "Store many values in one variable and walk them.",
    "Listas e arrays guardam vários valores numa só variável, acedidos por índice. Listas podem crescer; arrays clássicos têm tamanho fixo.":
        "Lists and arrays store several values in one variable, read by index. Lists can grow; classic arrays have a fixed size.",
    "Uma variável guarda um valor; uma lista guarda um conjunto. Quase todos os algoritmos interessantes (somar, ordenar, procurar, agrupar) começam por uma coleção - é com listas que os programas escalam.":
        "A variable holds one value; a list holds a set. Almost every interesting algorithm (add, sort, search, group) starts with a collection - lists are how programs scale.",
    "Guardar leituras de entrada": "Store input readings",
    "Ler todos os números antes de os processar (ex.: ordenar).":
        "Read every number before you process it (for example to sort).",
    "Histórico e filas": "History and queues",
    "Últimas ações do utilizador, fila de tarefas, itens de um carrinho.":
        "The user's last actions, a task queue, the items in a cart.",
    "Agrupar resultados": "Group results",
    "Vários problemas de um nível, várias notas de um módulo.":
        "Several problems in a level, several grades in a module.",
    "Criar, adicionar e percorrer": "Create, add and walk",
    "Em Python e C# usas listas dinâmicas (list, List<T>), em Java ArrayList e em C++ std::vector. Todas crescem com append/Add/push_back.":
        "In Python and C# you use dynamic lists (list, List<T>), in Java ArrayList and in C++ std::vector. All of them grow with append/Add/push_back.",
    "Somar e encontrar o maior": "Add and find the largest",
    "Percorrer a lista com um acumulador resolve somas, contagens e máximos. Em Python há sum() e max() prontos; em C# LINQ dá Sum()/Max(); em Java e C++ é um ciclo curto.":
        "Walking the list with an accumulator solves sums, counts and maximums. Python has sum() and max() ready; in C# LINQ gives Sum()/Max(); in Java and C++ it is a short loop.",
    "Aprofundar: tamanho fixo vs dinâmico": "Going deeper: fixed vs dynamic size",
    "Em C#, Java e C++ há duas famílias: o array clássico (tamanho fixo, acesso rápido) e as listas dinâmicas (List<T>, ArrayList, std::vector). Usa o array quando sabes o tamanho à partida e raramente o alteras; usa a lista quando cresce com o input. Em Python só há list (e tuple, imutável). Atenção ao custo: remover do meio obriga a deslocar os seguintes (O(n)); procurar um valor percorre a lista toda (O(n)) - se o fizeres dentro de outro ciclo, ficas com O(n²).":
        "In C#, Java and C++ there are two families: the classic array (fixed size, fast access) and dynamic lists (List<T>, ArrayList, std::vector). Use the array when you know the size in advance and rarely change it; use the list when it grows with the input. Python only has list (and tuple, immutable). Watch the cost: removing from the middle shifts the rest (O(n)); searching for a value walks the whole list (O(n)) - do that inside another loop and you get O(n²).",
    "Lista vazia e depois nums[0] para o primeiro elemento":
        "An empty list and then nums[0] for the first element",
    "Não há índice 0 numa lista vazia - dá erro.":
        "There is no index 0 in an empty list - it raises an error.",
    "Verifica que a lista tem elementos antes de aceder.":
        "Check that the list has elements before you read it.",
    "Modificar a lista enquanto a percorres": "Changing the list while you walk it",
    "Remover itens durante o ciclo salta elementos ou lança exceção.":
        "Removing items during the loop skips elements or throws.",
    "Percorre uma cópia ou constrói uma nova lista com os que ficam.":
        "Walk a copy or build a new list with the items that stay.",
    "Segundo maior": "Second largest",
    "Lê uma linha de inteiros e imprime o segundo maior valor distinto (ou 'none').":
        "Read a line of whole numbers and print the second largest distinct value (or 'none').",
    "Ordena e procura o primeiro valor diferente do máximo - ou faz uma passagem guardando os dois maiores.":
        "Sort and look for the first value different from the maximum - or make one pass keeping the two largest.",
    "entrada: 4 9 2 9 1\n4": "input: 4 9 2 9 1\n4",
    "Índices válidos: 0 a n-1. Aceder a n dá erro (out of range).":
        "Valid indexes: 0 to n-1. Reading index n raises an error (out of range).",
    "List/vector cresce; array clássico tem tamanho fixo.":
        "A list/vector grows; a classic array has a fixed size.",
    "Usa for-each quando não precisas do índice.":
        "Use for-each when you do not need the index.",

    # ---- licao 7 ----
    "Dar nome a blocos de código, receber parâmetros e devolver resultados.":
        "Give names to blocks of code, take parameters and return results.",
    "Funções dão nome a um bloco de código, recebem parâmetros e devolvem um resultado. Ajudam a não repetir código e a testar por partes.":
        "Functions give a name to a block of code, take parameters and return a result. They help you avoid repeated code and test in parts.",
    "Funções permitem dar nome a uma ideia. Um programa com funções lê-se como um texto (\"valida input, calcula, imprime\") em vez de ser uma parede de linhas - e cada peça pode ser testada isoladamente.":
        "Functions let you put a name on an idea. A program with functions reads like a text (\"check input, compute, print\") instead of a wall of lines - and each piece can be tested on its own.",
    "Evitar repetição": "Avoid repetition",
    "A mesma validação usada em vários sítios do programa.":
        "The same check used in several places of the program.",
    "Testar por partes": "Test in parts",
    "Testar area(3, 4) == 12 sem abrir a app toda.":
        "Test area(3, 4) == 12 without opening the whole app.",
    "Organizar o código": "Organise the code",
    "Cada ecrã ou serviço com as suas funções pequenas e focadas.":
        "Each screen or service with its own small, focused functions.",
    "Definir e chamar": "Define and call",
    "O return termina a função e entrega o valor a quem a chamou. Sem return (ou return vazio) a função devolve nada/void.":
        "return ends the function and hands the value to the caller. Without return (or with an empty return) the function gives back nothing/void.",
    "Âmbito (scope)": "Scope",
    "Variáveis criadas dentro da função só existem lá dentro. Para mudar algo de fora, passa por parâmetro e devolve o novo valor - evita depender de variáveis globais.":
        "Variables created inside the function only exist there. To change something outside, pass it as a parameter and return the new value - avoid depending on global variables.",
    "Aprofundar: bom design de funções": "Going deeper: good function design",
    "Uma função deve fazer uma coisa e o nome deve dizê-la: calculate_average, não doStuff. Parâmetros são entradas; o valor devolvido é a saída - evita funções que mudam variáveis globais como efeito secundário. Se uma função tem mais de 20 linhas ou precisa de um comentário para se perceber, provavelmente esconde duas funções. C# permite ainda funções locais e expressões (=>), Java métodos estáticos, C++ funções livres e lambdas, Python def e lambda.":
        "A function should do one thing and its name should say it: calculate_average, not doStuff. Parameters are the input; the returned value is the output - avoid functions that change global variables as a side effect. If a function has more than 20 lines or needs a comment to be understood, it probably hides two functions. C# also has local functions and expressions (=>), Java has static methods, C++ has free functions and lambdas, Python has def and lambda.",
    "Esquecer o return": "Forgetting the return",
    "A função devolve None/nada e o cálculo perde-se.":
        "The function returns None/nothing and the calculation is lost.",
    "Devolve explicitamente o resultado em todos os caminhos.":
        "Return the result explicitly on every path.",
    "Reutilizar o nome de um parâmetro como variável global":
        "Reusing a parameter name as a global variable",
    "O parâmetro esconde a variável de fora e a confusão gera bugs subtis.":
        "The parameter hides the outer variable and the confusion causes subtle bugs.",
    "Dá nomes distintos e passa tudo o que precisas por parâmetro.":
        "Use distinct names and pass everything you need as a parameter.",
    "Função de estatísticas": "Statistics function",
    "Escreve uma função que receba uma lista de inteiros e devolva (mínimo, máximo, média) - sem usar min/max/avg prontos.":
        "Write a function that takes a list of whole numbers and returns (minimum, maximum, average) - without the ready min/max/avg.",
    "Uma passagem pela lista com três acumuladores.":
        "One pass over the list with three accumulators.",
    "entrada: 4 9 2 → (2, 9, 5.0)": "input: 4 9 2 → (2, 9, 5.0)",
    "Uma função deve fazer uma coisa e devolver o resultado.":
        "A function should do one thing and return the result.",
    "Parâmetros são passados por valor - ou por referência, no caso de objetos.":
        "Parameters are passed by value - or by reference, for objects.",
    "Evita variáveis globais: escondem dependências.":
        "Avoid global variables: they hide dependencies.",

    # ---- licao 8 ----
    "Chave → valor para contar, e conjuntos para garantir valores únicos.":
        "Key → value to count, and sets to keep values unique.",
    "Mapas (dicionários) ligam uma chave a um valor; conjuntos guardam valores únicos. São a resposta para contar ocorrências e remover duplicados.":
        "Maps (dictionaries) link a key to a value; sets keep unique values. They are the answer for counting occurrences and removing duplicates.",
    "Procurar dentro de uma lista é O(n); num mapa é praticamente O(1). É esta diferença que transforma um programa lento num instantâneo - e a base de contadores, caches e deduplicação.":
        "Searching inside a list is O(n); in a map it is almost O(1). That difference turns a slow program into an instant one - and it is the base of counters, caches and deduplication.",
    "Contar ocorrências": "Count occurrences",
    "Palavras de um texto, votos, erros por tipo.":
        "Words in a text, votes, errors per type.",
    "Deteção de duplicados": "Finding duplicates",
    "Saber se um id já foi processado sem percorrer tudo.":
        "Know whether an id was already processed without walking everything.",
    "Índices e lookups": "Indexes and lookups",
    "Ligar um id ao objeto correspondente em vez de procurar na lista.":
        "Link an id to the matching object instead of searching the list.",
    "Contar com um mapa": "Count with a map",
    "Chave existente soma; chave nova cria. get/GetValueOrDefault/merge evitam erros de chave em falta.":
        "An existing key adds; a new key creates. get/GetValueOrDefault/merge avoid missing-key errors.",
    "Conjuntos: valores únicos": "Sets: unique values",
    "Um set ignora repetições. É útil para saber se um valor já apareceu ou para contar distintos.":
        "A set ignores repeats. It is useful to know whether a value already appeared or to count distinct ones.",
    "Aprofundar: chaves, igualdade e ordem": "Going deeper: keys, equality and order",
    "Um mapa procura pela chave: em C#, Java e C++ a comparação usa Equals/GetHashCode ou operator<. Strings e inteiros funcionam bem; objetos próprios precisam de igualdade implementada corretamente, senão nunca encontras a chave que inseriste. A ordem também varia: Dictionary/HashMap não garantem ordem, TreeMap/SortedDictionary/std::map ordenam, e Python preserva a ordem de inserção desde a versão 3.7. Usa set quando só precisas de saber \"existe?\" e map quando precisas de associar informação.":
        "A map looks up by key: in C#, Java and C++ the comparison uses Equals/GetHashCode or operator<. Strings and whole numbers work well; your own objects need equality implemented correctly, or you never find the key you inserted. Order also varies: Dictionary/HashMap do not keep order, TreeMap/SortedDictionary/std::map sort, and Python keeps insertion order since version 3.7. Use a set when you only need to know \"does it exist?\" and a map when you need to attach information.",
    "counts[word] += 1 na primeira vez que a palavra aparece":
        "counts[word] += 1 the first time the word appears",
    "A chave ainda não existe - dá KeyError (em C++ cria a chave com 0).":
        "The key does not exist yet - it raises KeyError (in C++ it creates the key with 0).",
    "Usa counts.get(word, 0) + 1, GetValueOrDefault, merge ou verifica ContainsKey.":
        "Use counts.get(word, 0) + 1, GetValueOrDefault, merge or check ContainsKey.",
    "Usar uma lista em vez de set para verificar duplicados":
        "Using a list instead of a set to check for duplicates",
    "Cada contains percorre a lista toda - O(n²) no total.":
        "Each contains walks the whole list - O(n²) overall.",
    "Troca por HashSet/set: O(1) por verificação.":
        "Switch to HashSet/set: O(1) per check.",
    "Palavra mais frequente": "Most frequent word",
    "Lê uma linha de palavras e imprime a que ocorre mais vezes (em caso de empate, a primeira que apareceu).":
        "Read a line of words and print the one that appears most (on a tie, the first that appeared).",
    "Conta num mapa e vai guardando a melhor à medida que contas.":
        "Count in a map and keep the best as you count.",
    "entrada: a b a c b a\na": "input: a b a c b a\na",
    "Mapa = chave → valor; conjunto = só chaves únicas.":
        "Map = key → value; set = only unique keys.",
    "Procurar num mapa/set é rápido (O(1) médio), ao contrário de uma lista.":
        "Searching a map/set is fast (O(1) on average), unlike a list.",
    "Usa set para repetidos e map para contagens.":
        "Use a set for repeats and a map for counts.",

    # ---- licao 9 ----
    "Uma função que se chama a si própria - sempre com um caso base.":
        "A function that calls itself - always with a base case.",
    "Recursão é uma função que se chama a si própria. Precisa sempre de um caso base que pare a cadeia - senão rebenta a pilha (stack overflow).":
        "Recursion is a function that calls itself. It always needs a base case that stops the chain - otherwise the stack overflows.",
    "Há problemas naturalmente definidos em termos de si próprios: árvores, ficheiros dentro de pastas, n! e Fibonacci. A recursão permite escrever a solução exatamente como a defines.":
        "Some problems are naturally defined in terms of themselves: trees, files inside folders, n! and Fibonacci. Recursion lets you write the solution exactly as you define it.",
    "Estruturas hierárquicas": "Hierarchical structures",
    "Percorrer árvores, diretórios ou comentários com respostas.":
        "Walk trees, folders or comments with replies.",
    "Merge sort, pesquisa binária recursiva, torres de Hanói.":
        "Merge sort, recursive binary search, towers of Hanoi.",
    "Definições matemáticas": "Mathematical definitions",
    "Fatorial, combinações, potências.": "Factorial, combinations, powers.",
    "Caso base e caso recursivo": "Base case and recursive case",
    "No fatorial: 0! = 1 é o caso base, n! = n × (n-1)! é o caso recursivo. Cada chamada resolve um problema mais pequeno até chegar à base.":
        "In the factorial: 0! = 1 is the base case, n! = n × (n-1)! is the recursive case. Each call solves a smaller problem until it reaches the base.",
    "Quando não usar": "When not to use it",
    "A recursão ingénua de Fibonacci repete trabalho exponencialmente. Memoizar (guardar resultados) ou usar um ciclo resolve. Um ciclo é muitas vezes mais simples e rápido.":
        "Naive Fibonacci repeats work exponentially. Memoising (storing results) or using a loop fixes it. A loop is often simpler and faster.",
    "Aprofundar: como desenhar uma recursão":
        "Going deeper: how to design a recursion",
    "Faz três perguntas: (1) Qual é o caso mais pequeno que respondo diretamente? - é a base. (2) Se eu tiver a resposta para n-1, como construo a resposta para n? - é o passo recursivo. (3) Cada chamada se aproxima da base? Em Python há um limite de profundidade (~1000 chamadas) - para dados grandes itera. Em C#/Java/C++ uma recursão sem base acaba em StackOverflow, uma exceção (ou crash) difícil de recuperar.":
        "Ask three questions: (1) What is the smallest case I answer directly? - that is the base. (2) If I have the answer for n-1, how do I build the answer for n? - that is the recursive step. (3) Does each call move towards the base? Python has a depth limit (~1000 calls) - for large data, iterate. In C#/Java/C++ a recursion without a base ends in a StackOverflow, an exception (or crash) that is hard to recover from.",
    "Falta o caso base (ou a base nunca é atingida)":
        "The base case is missing (or the base is never reached)",
    "As chamadas empilham para sempre → stack overflow.":
        "Calls pile up forever → stack overflow.",
    "Garante uma condição que para e que cada chamada se aproxima dela.":
        "Guarantee a condition that stops and that each call moves towards it.",
    "Recalcular o mesmo valor várias vezes (fib recursivo)":
        "Recomputing the same value many times (recursive fib)",
    "Cada chamada repete subproblemas - tempo exponencial.":
        "Each call repeats subproblems - exponential time.",
    "Memoiza os resultados ou converte num ciclo.":
        "Memoise the results or turn it into a loop.",
    "Soma dos dígitos (recursiva)": "Sum of digits (recursive)",
    "Escreve uma função recursiva que devolva a soma dos dígitos de um número.":
        "Write a recursive function that returns the sum of the digits of a number.",
    "soma(n) = n % 10 + soma(n / 10); base: n == 0 → 0.":
        "sum(n) = n % 10 + sum(n / 10); base: n == 0 → 0.",
    "entrada: 9342\n18": "input: 9342\n18",
    "Toda a recursão precisa de um caso base.": "Every recursion needs a base case.",
    "Cada chamada cria um novo âmbito na pilha.":
        "Each call creates a new scope on the stack.",
    "Memoização troca memória por velocidade.":
        "Memoisation trades memory for speed.",

    # ---- licao 10 ----
    "Ordenar dados e procurar num deles de forma eficiente.":
        "Sort data and search in it efficiently.",
    "Ordenar e procurar são dos algoritmos mais usados na prática. A biblioteca já traz sort; perceber a pesquisa binária é o que distingue.":
        "Sorting and searching are among the most used algorithms in practice. The library already brings sort; understanding binary search is what sets you apart.",
    "Ordenar é o pré-processamento que resolve metade dos problemas: depois de ordenado, encontrar o máximo, contar duplicados ou pesquisar fica trivial. A pesquisa binária é o exemplo clássico de como o algoritmo certo bate a força bruta.":
        "Sorting is the preprocessing that solves half of the problems: once sorted, finding the maximum, counting duplicates or searching becomes trivial. Binary search is the classic example of how the right algorithm beats brute force.",
    "Rankings e relatórios": "Rankings and reports",
    "Top jogadores, notas ordenadas, extrato por data.":
        "Top players, sorted grades, statement by date.",
    "Deduplicar e agrupar": "Deduplicate and group",
    "Depois de ordenado, os iguais ficam juntos.":
        "Once sorted, equal items stay together.",
    "Pesquisa binária na lista ordenada de sugestões.":
        "Binary search in the sorted list of suggestions.",
    "Ordenar": "Sort",
    "Ordenar põe os elementos em ordem. O sort de cada biblioteca é eficiente (O(n log n)) - depois o acesso por índice fica previsível.":
        "Sorting puts the elements in order. Each library's sort is efficient (O(n log n)) - afterwards, access by index is predictable.",
    "Pesquisa binária": "Binary search",
    "Com a lista ordenada, a pesquisa binária descarta metade a cada passo: compara com o meio e escolhe o lado. O(log n) em vez de O(n).":
        "With the list sorted, binary search throws away half at each step: it compares with the middle and picks a side. O(log n) instead of O(n).",
    "Aprofundar: comparadores e estabilidade":
        "Going deeper: comparators and stability",
    "Ordenar objetos exige dizer o critério: em C# List<T>.Sort((a, b) => a.Score.CompareTo(b.Score)); em Python key=lambda x: x.score; em Java Comparator.comparingInt; em C++ um lambda no std::sort. O sort das bibliotecas é estável em Python e em Java para objetos (o std::sort de C++ não é), ou seja, elementos empatados mantêm a ordem original - em caso de empate podes querer um segundo critério. E não reimplementes o sort: o da biblioteca é otimizado e testado; o teu valor está em saber quando ordenar e o que procurar depois.":
        "Sorting objects requires stating the rule: in C# List<T>.Sort((a, b) => a.Score.CompareTo(b.Score)); in Python key=lambda x: x.score; in Java Comparator.comparingInt; in C++ a lambda in std::sort. Library sorts are stable in Python and in Java for objects (C++ std::sort is not), so tied elements keep their original order - on a tie you may want a second criterion. And do not rewrite sort: the library one is optimised and tested; your value lies in knowing when to sort and what to look for afterwards.",
    "Pesquisa binária numa lista não ordenada":
        "Binary search on an unsorted list",
    "Descartar metade assume que os valores estão em ordem - sem ordem, descartas a resposta.":
        "Throwing away half assumes the values are in order - without order you throw away the answer.",
    "Ordena primeiro (sort é O(n log n); a binária é O(log n)).":
        "Sort first (sort is O(n log n); binary search is O(log n)).",
    "while lo < hi em vez de lo <= hi (ou o mid errado)":
        "while lo < hi instead of lo <= hi (or the wrong mid)",
    "Fica a faltar verificar o último elemento - o clássico off-by-one.":
        "The last element is left unchecked - the classic off-by-one.",
    "Usa lo <= hi com hi = mid - 1 / lo = mid + 1 e testa listas de 0, 1 e 2 elementos.":
        "Use lo <= hi with hi = mid - 1 / lo = mid + 1 and test lists of 0, 1 and 2 elements.",
    "Encontrar o par": "Find the pair",
    "Lê uma linha de inteiros e um alvo; diz se existem dois números distintos que somam o alvo.":
        "Read a line of whole numbers and a target; say whether two distinct numbers add up to the target.",
    "Ordena e usa dois ponteiros (um no início, um no fim) - O(n log n) no total.":
        "Sort and use two pointers (one at the start, one at the end) - O(n log n) overall.",
    "entrada: 2 7 11 15 / 9\nsim (2+7)": "input: 2 7 11 15 / 9\nyes (2+7)",
    "Ordena antes de usar pesquisa binária.":
        "Sort before you use binary search.",
    "Binária é O(log n); linear é O(n).": "Binary is O(log n); linear is O(n).",
    "O sort das bibliotecas é O(n log n) - não precisas de o reimplementar.":
        "Library sort is O(n log n) - you do not need to rewrite it.",

    # ---- licao 11 ----
    "Juntar dados e comportamento: o molde (classe) e as instâncias (objetos).":
        "Join data and behaviour: the mold (class) and the instances (objects).",
    "Uma classe junta dados (campos) e comportamento (métodos). Um objeto é uma instância criada com new - ou chamando a classe, em Python.":
        "A class joins data (fields) and behaviour (methods). An object is an instance created with new - or by calling the class, in Python.",
    "Quando o programa cresce, grupos de variáveis andam sempre juntos (nome + nota, largura + altura). Uma classe junta esses dados com as regras que os mantêm coerentes - e é o bloco com que aplicações grandes são construídas.":
        "As a program grows, groups of variables always travel together (name + grade, width + height). A class joins that data with the rules that keep it consistent - and it is the block that large applications are built from.",
    "Modelar o domínio": "Model the domain",
    "Um Problem tem título, XP e testes; um UserProgress tem XP e streak.":
        "A Problem has a title, XP and tests; a UserProgress has XP and a streak.",
    "Encapsular regras": "Encapsulate rules",
    "Um Counter que só aumenta por increment() impede valores negativos por acidente.":
        "A Counter that only grows through increment() prevents negative values by accident.",
    "Reutilizar com interfaces": "Reuse through interfaces",
    "Todos os serviços seguem a mesma interface (IProgressStore, ICodeRunner).":
        "Every service follows the same interface (IProgressStore, ICodeRunner).",
    "Campos, construtor e métodos": "Fields, constructor and methods",
    "O construtor inicializa o objeto; os métodos leem e mudam os seus campos. this/self distingue o campo do parâmetro.":
        "The constructor sets up the object; methods read and change its fields. this/self tells the field apart from the parameter.",
    "Estado que muda": "Changing state",
    "Objetos guardam estado entre chamadas - um contador, por exemplo. Cada instância tem os seus próprios valores.":
        "Objects keep state between calls - a counter, for example. Each instance has its own values.",
    "Aprofundar: encapsulamento e imutabilidade":
        "Going deeper: encapsulation and immutability",
    "Os campos devem ser private e mudados por métodos que respeitam as regras do objeto - nunca por set de fora. Se um objeto não muda depois de criado, torna os campos readonly/final e usa propriedades só de leitura: é muito mais fácil de raciocinar (nada muda debaixo dos pés). Records em C# e data classes em Python/Java dão igualdade por valor de graça. Herança serve para \"é um\" (um Carro é um Veículo); composição para \"tem um\" (um Carro tem um Motor) - prefere composição quando a relação não for óbvia.":
        "Fields should be private and changed by methods that respect the object's rules - never by an outside set. If an object does not change after it is created, make the fields readonly/final and use read-only properties: it is much easier to reason about (nothing changes under your feet). Records in C# and data classes in Python/Java give value equality for free. Inheritance is for \"is a\" (a Car is a Vehicle); composition for \"has a\" (a Car has an Engine) - prefer composition when the relation is not obvious.",
    "Esquecer this/self e criar uma variável local":
        "Forgetting this/self and creating a local variable",
    "w = w no construtor não guarda nada no objeto.":
        "w = w in the constructor stores nothing in the object.",
    "Expor campos públicos mutáveis": "Exposing mutable public fields",
    "Qualquer parte do programa pode corromper o estado sem passar pelas regras.":
        "Any part of the program can break the state without going through the rules.",
    "Campo privado + propriedade só de leitura ou método que valida.":
        "Private field + read-only property, or a method that validates.",
    "Conta bancária": "Bank account",
    "Cria uma classe Conta com saldo, depositar(valor) e levantar(valor) - levantar recusa se não houver saldo. Testa com três operações.":
        "Create an Account class with a balance, deposit(amount) and withdraw(amount) - withdraw refuses when there is no balance. Test it with three operations.",
    "Guarda o saldo num campo privado e valida dentro de levantar.":
        "Keep the balance in a private field and validate inside withdraw.",
    "depositar 100, levantar 30, levantar 200 → saldo 70, 'saldo insuficiente'":
        "deposit 100, withdraw 30, withdraw 200 → balance 70, 'insufficient funds'",
    "Classe = molde; objeto = instância criada a partir dele.":
        "Class = mold; object = instance created from it.",
    "Encapsula: o estado muda através de métodos, não por fora.":
        "Encapsulate: state changes through methods, not from outside.",
    "Cada instância tem os seus próprios campos.":
        "Each instance has its own fields.",

    # ---- licao 12 ----
    "O que fazer quando algo corre mal: apanhar, tratar e validar.":
        "What to do when something goes wrong: catch, handle and validate.",
    "Erros acontecem: input inválido, divisão por zero, ficheiros que não existem. Uma exceção interrompe o fluxo normal até alguém a tratar.":
        "Errors happen: invalid input, division by zero, files that do not exist. An exception interrupts the normal flow until someone handles it.",
    "Os programas reais recebem dados reais: ficheiros que faltam, redes que caem, utilizadores que escrevem texto onde se esperava um número. Tratar erros é o que separa um brinquedo de um programa em que se confia.":
        "Real programs receive real data: missing files, networks that drop, users who type text where a number was expected. Handling errors is what separates a toy from a program people trust.",
    "Ler input do utilizador": "Read user input",
    "Pedir outra vez até ser um número válido.":
        "Ask again until it is a valid number.",
    "Recursos externos": "External resources",
    "Ficheiros, rede, base de dados - podem falhar a qualquer momento.":
        "Files, network, database - they can fail at any moment.",
    "Saldo insuficiente, item esgotado - casos esperados que devem ser comunicados.":
        "Insufficient balance, item sold out - expected cases that must be reported.",
    "O código arriscado vai dentro de try; o tratamento em catch/except. Se nada a apanhar, o programa termina com a mensagem do erro.":
        "The risky code goes inside try; the handling in catch/except. If nothing catches it, the program ends with the error message.",
    "Validar em vez de rebentar": "Validate instead of crashing",
    "Nem tudo precisa de exceção: valida primeiro quando o erro é esperado. int.TryParse em C#, por exemplo, devolve false em vez de lançar.":
        "Not everything needs an exception: validate first when the error is expected. int.TryParse in C#, for example, returns false instead of throwing.",
    "Aprofundar: tipos de exceção e quando lançar":
        "Going deeper: exception types and when to throw",
    "Cada exceção diz o que falhou: ValueError/FormatException/NumberFormatException para texto inválido, ZeroDivisionError/DivideByZeroException/ArithmeticException para contas impossíveis, FileNotFoundException para ficheiros. Apanha as que sabes tratar - um catch (Exception) às cegas esconde bugs. Lança tu próprio exceções quando uma função recebe algo inválido: throw new ArgumentException(\"idade negativa\"). Mensagens de erro devem dizer o que estava errado e o que se esperava. Em produção, registar o erro (log) é tão importante como o apanhar.":
        "Each exception says what failed: ValueError/FormatException/NumberFormatException for invalid text, ZeroDivisionError/DivideByZeroException/ArithmeticException for impossible arithmetic, FileNotFoundException for files. Catch the ones you know how to handle - a blind catch (Exception) hides bugs. Throw your own exceptions when a function receives something invalid: throw new ArgumentException(\"negative age\"). Error messages should say what was wrong and what was expected. In production, logging the error matters as much as catching it.",
    "try/catch vazio (engolir o erro)": "An empty try/catch (swallowing the error)",
    "O programa continua como se nada fosse - o problema fica escondido e aparece mais longe.":
        "The program goes on as if nothing happened - the problem stays hidden and shows up further away.",
    "Trata, mostra ao utilizador ou registra - nunca ignores em silêncio.":
        "Handle it, show it to the user or log it - never ignore it in silence.",
    "Usar exceções para controlo de fluxo normal":
        "Using exceptions for normal flow control",
    "try/catch em cada volta de um ciclo é lento e confuso de ler.":
        "A try/catch on each turn of a loop is slow and confusing to read.",
    "Valida primeiro (if/parse/try_parse) e reserva exceções para casos excecionais.":
        "Validate first (if/parse/try_parse) and keep exceptions for exceptional cases.",
    "Leitor robusto": "Robust reader",
    "Lê números até o utilizador escrever 'fim' ou uma linha inválida; imprime a soma dos válidos e uma mensagem no fim.":
        "Read numbers until the user types 'end' or an invalid line; print the sum of the valid ones and a message at the end.",
    "Ciclo infinito + try/catch ou validação por linha; guarda o total.":
        "An infinite loop + try/catch or validation per line; keep the total.",
    "entrada: 4 / abc\n4\n(parou em 'abc')":
        "input: 4 / abc\n4\n(stopped at 'abc')",
    "Apanha exceções específicas, não todas às cegas.":
        "Catch specific exceptions, not all of them blindly.",
    "Valida input do utilizador - nunca confies nele.":
        "Validate user input - never trust it.",
    "Lança exceções só para casos excecionais, não para controlo normal.":
        "Throw exceptions only for exceptional cases, not for normal control.",
}

# Fragmentos dentro de codigo e saidas (aplicados por ordem, o mais longo primeiro).
PHRASES = [
    ("entrada:  Olá  mundo do   código", "input:  Hello  big   world"),
    ("(iterativo: O(n) em vez de exponencial)", "(iterative: O(n) instead of exponential)"),
    ("// para n grande, usa um ciclo ou memoização", "// for large n, use a loop or memoisation"),
    ("// só muda a cópia local", "// only changes the local copy"),
    ("// muda só a cópia recebida", "// only changes the received copy"),
    ("// divisão real", "// real division"),
    ("// divisão inteira", "// integer division"),
    ("// 9 caracteres", "// 9 characters"),
    ("// primeira letra", "// first letter"),
    ("// resto", "// remainder"),
    ("Olá, mundo!", "Hello, world!"),
    ("Olá, ", "Hello, "),
    ("divisão por zero", "division by zero"),
    ("números inválidos", "invalid numbers"),
    ("não é um número", "not a number"),
    ("repetido: ", "repeated: "),
    ("entrada: ", "input: "),
    ("(um por linha)", "(one per line)"),
    ("e depois", "then"),
    ("sim (", "yes ("),
    ("isósceles", "isosceles"),
    ('"Par"', '"Even"'),
    ('"Ímpar"', '"Odd"'),
]

PROSE_FIELDS = {"title", "tagline", "intro", "whyItMatters", "text", "mistake",
                "why", "fix", "statement", "hint", "expected"}

PT_MARK = re.compile(r"[ãõçáéíóúâêôàÃÕÇÁÉÍÓÚÂÊÔÀ]|\b(não|uma|para|com|que|dos|das)\b")


def translate(value: str, where: str, problems: list[str]) -> str:
    if value in PROSE:
        return PROSE[value]
    if PT_MARK.search(value):
        problems.append(f"{where}: {value[:80]!r}")
    return value


def main() -> int:
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    first = data["lessons"][0]["tagline"]
    if not PT_MARK.search(first):
        print(f"a fonte {SOURCE.name} nao esta em portugues: {first[:60]!r}")
        return 1
    if SOURCE != PT_OUT:
        PT_OUT.write_text(
            json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    problems: list[str] = []
    for lesson in data["lessons"]:
        level = lesson["levelId"]
        for key in ("title", "tagline", "intro", "whyItMatters"):
            lesson[key] = translate(lesson[key], f"{level}.{key}", problems)
        for i, item in enumerate(lesson.get("useCases", [])):
            item["title"] = translate(item["title"], f"{level}.useCases[{i}].title", problems)
            item["text"] = translate(item["text"], f"{level}.useCases[{i}].text", problems)
        for i, section in enumerate(lesson.get("sections", [])):
            section["title"] = translate(section["title"], f"{level}.sections[{i}].title", problems)
            section["text"] = translate(section["text"], f"{level}.sections[{i}].text", problems)
            for slug, example in section.get("examples", {}).items():
                for field in ("code", "output"):
                    text = example[field]
                    for old, new in PHRASES:
                        text = text.replace(old, new)
                    example[field] = text
        for i, mistake in enumerate(lesson.get("commonMistakes", [])):
            for key in ("mistake", "why", "fix"):
                mistake[key] = translate(mistake[key], f"{level}.commonMistakes[{i}].{key}", problems)
        challenge = lesson.get("challenge")
        if challenge:
            for key in ("title", "statement", "hint", "expected"):
                challenge[key] = translate(challenge[key], f"{level}.challenge.{key}", problems)
        lesson["keyPoints"] = [
            translate(point, f"{level}.keyPoints[{i}]", problems)
            for i, point in enumerate(lesson["keyPoints"])]

    if problems:
        print(f"{len(problems)} texto(s) sem traducao:")
        for line in problems[:20]:
            print("  " + line)
        return 1

    EN_OUT.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"escrito {EN_OUT.relative_to(ROOT)} (ingles)")
    print(f"escrito {PT_OUT.relative_to(ROOT)} (portugues)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
