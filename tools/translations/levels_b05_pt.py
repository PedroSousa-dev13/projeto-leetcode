"""Traducoes do nivel 5 (texto/strings) nos cinco ficheiros de lingua.

Uma entrada por frase inglesa; o codigo fica igual. As escolhas que sao apenas
codigo ou saida de programa ("'HELLO'", "true", "Option<char>") ficam como estao,
porque traduzi-las mudaria o que o exercicio ensina.

As frases que se repetem em varias linguagens estao na secao COMUM, uma so vez.
"""

STRINGS = {
    # ---- nivel 5: meta (igual nas cinco linguagens) ----
    "Strings": "Texto",
    "Work with text: length, case and characters.":
        "Trabalha com texto: comprimento, maiúsculas e caracteres.",
    "Text Length": "Comprimento do Texto",
    "Read one word and print how many characters it has.":
        "Lê uma palavra e imprime quantos caracteres tem.",
    "Every language has a way to ask a string for its length.":
        "Cada linguagem tem uma forma de pedir o comprimento de uma string.",
    "Shout It": "Grita-a",
    "Read one word and print it in UPPER CASE.":
        "Lê uma palavra e imprime-a em MAIÚSCULAS.",
    "There is a built-in way to change case in every language.":
        "Há uma forma pronta de mudar as maiúsculas em cada linguagem.",
    "First Letter": "Primeira Letra",
    "Read one word and print only its first character.":
        "Lê uma palavra e imprime só o primeiro caractere.",
    "Positions in a string start at zero.":
        "As posições numa string começam em zero.",
    "Index 0 is the first character.":
        "A posição 0 é o primeiro caractere.",

    # ---- COMUM: frases repetidas nas varias linguagens ----
    "The last character sits at index length-1 (or index -1).":
        "O último caractere fica na posição comprimento-1 (ou na posição -1).",
    "Strings are zero-indexed: the first character sits at position 0.":
        "As strings começam na posição zero: o primeiro caractere fica na posição 0.",
    "Concatenation joins the two texts without any separator.":
        "A concatenação junta os dois textos sem qualquer separador.",
    "A single start index means the substring runs from that index to the end of the text: 'ello'.":
        "Um único índice de início significa que a substring vai desse índice até ao fim do texto: 'ello'.",
    "A single start index means the substring runs from that index to the end of the text: 'orld'.":
        "Um único índice de início significa que a substring vai desse índice até ao fim do texto: 'orld'.",
    "Substring(a, b) takes the characters from index a with length b.":
        "A Substring(a, b) tira os caracteres a partir da posição a, com comprimento b.",
    "replace swaps every occurrence of the first argument with the second, leaving the rest of the text untouched.":
        "O replace troca todas as ocorrências do primeiro argumento pelo segundo e deixa o resto do texto intacto.",
    "What is the last character of \"hello\"?":
        "Qual é o último caractere de \"hello\"?",
    "What is \"hello\"[4]?":
        "Quanto é \"hello\"[4]?",
    "Strings are zero-indexed, so index 4 of \"hello\" is its character number 5 ('o').":
        "As strings começam em zero, por isso a posição 4 de \"hello\" é o caractere número 5 ('o').",
    "What is \"python\"[0]?":
        "Quanto é \"python\"[0]?",
    "Strings are zero-indexed, so index 0 of \"python\" is its character number 1 (p).":
        "As strings começam em zero, por isso a posição 0 de \"python\" é o caractere número 1 (p).",
    "What is \"Cpp\"[1]?":
        "Quanto é \"Cpp\"[1]?",
    "Strings are zero-indexed, so index 1 of \"Cpp\" is its character number 2 (p).":
        "As strings começam em zero, por isso a posição 1 de \"Cpp\" é o caractere número 2 (p).",
    "What happens with \"abc\"[3]?":
        "O que acontece com \"abc\"[3]?",
    "What does \"cat\" + \"dog\" evaluate to?":
        "O que dá \"cat\" + \"dog\"?",
    "What does \" hi \".Trim() return?":
        "O que devolve \" hi \".Trim()?",
    "What does \" hi \".trim() return?":
        "O que devolve \" hi \".trim()?",
    "Trim removes the whitespace from both ends and returns what is left: 'hi'.":
        "O Trim retira os espaços das duas pontas e devolve o que fica: 'hi'.",
    "Split cuts at every separator, and Length counts the pieces.":
        "O split corta em cada separador e o Length conta as partes.",
    "What does \"hello\".replace(\"l\", \"L\") return?":
        "O que devolve \"hello\".replace(\"l\", \"L\")?",
    "It returns 'c'": "Devolve 'c'",
    "split cuts the text at every separator and returns the pieces.":
        "O split corta o texto em cada separador e devolve as partes.",
    "Replace swaps every occurrence of the first argument with the second, leaving the rest of the text untouched.":
        "O Replace troca todas as ocorrências do primeiro argumento pelo segundo e deixa o resto do texto intacto.",
    "What does \"Hello\" == \"hello\" return?":
        "O que devolve \"Hello\" == \"hello\"?",
    "An error": "Um erro",
    "An empty string": "Uma string vazia",
    "No, they are immutable": "Não, são imutáveis",
    "It returns an empty string": "Devolve uma string vazia",
    "What is \"hello\".Substring(1)?":
        "Quanto é \"hello\".Substring(1)?",
    "What is \"world\".Substring(1)?":
        "Quanto é \"world\".Substring(1)?",
    "What is \"hello\".substring(1)?":
        "Quanto é \"hello\".substring(1)?",
    "What is \"world\".substring(1)?":
        "Quanto é \"world\".substring(1)?",

    # ---- C++ ----
    "What is \"java\"[3]?":
        "Quanto é \"java\"[3]?",
    "Strings are zero-indexed, so index 3 of \"java\" is its character number 4 (a).":
        "As strings começam em zero, por isso a posição 3 de \"java\" é o caractere número 4 (a).",
    "What is the size of std::string(\"python\")?":
        "Qual é o size de std::string(\"python\")?",
    "size() counts the characters in the string.":
        "O size() conta os caracteres da string.",
    "What is the size of std::string(\"code\")?":
        "Qual é o size de std::string(\"code\")?",
    "What is the size of std::string(\"hello\")?":
        "Qual é o size de std::string(\"hello\")?",
    "How do you print a std::string in upper case?":
        "Como imprimes uma std::string em maiúsculas?",
    "Loop with toupper and print the result":
        "Percorre com toupper e imprime o resultado",
    "C++ strings have no upper() method: loop the characters and apply toupper.":
        "As strings C++ não têm método upper(): percorre os caracteres e aplica toupper.",
    "What does std::string a = \"cat\" + \"dog\"; give?":
        "O que dá std::string a = \"cat\" + \"dog\";?",
    "a is \"catdog\"": "a fica \"catdog\"",
    "The two literals are joined with +, so a holds catdog.":
        "Os dois literais juntam-se com +, por isso a fica catdog.",
    "Are std::string objects mutable?":
        "Os objetos std::string são mutáveis?",
    "Yes, they can be modified": "Sim, podem ser modificados",
    "Yes - std::string gives you methods like += and replace to modify it in place.":
        "Sim — a std::string dá-te métodos como += e replace para a alterares no próprio sítio.",
    "What is \"python\".substr(1, 4)?":
        "Quanto é \"python\".substr(1, 4)?",
    "substr(pos, len) takes len characters starting at index pos.":
        "O substr(pos, len) tira len caracteres a começar na posição pos.",
    "What is \"abcdef\".substr(2, 4)?":
        "Quanto é \"abcdef\".substr(2, 4)?",
    "Which std::string method removes the last character?":
        "Que método da std::string remove o último caractere?",
    "pop_back() removes the last character (C++11+); erase(size() - 1) also works.":
        "O pop_back() remove o último caractere (C++11+); erase(size() - 1) também serve.",
    "What does std::cin >> s do when the input is \"hello world\"?":
        "O que faz std::cin >> s quando a entrada é \"hello world\"?",
    "Reads the whole line": "Lê a linha inteira",
    "Reads only \"hello\"": "Lê só \"hello\"",
    "Reads nothing": "Não lê nada da entrada",
    "What is the index of the first character of a C++ string?":
        "Qual é a posição do primeiro caractere de uma string C++?",
    "Undefined behaviour": "Comportamento indefinido",
    "Index 3 is past the end of \"abc\"; reading it is undefined behaviour, not an empty string.":
        "A posição 3 fica depois do fim de \"abc\"; lê-la é comportamento indefinido, não uma string vazia.",
    "How do you loop over std::string s printing each character?":
        "Como percorres uma std::string s e imprimes cada caractere?",
    "Trim the spaces at both ends": "Retira os espaços das duas pontas",
    "A range-based for prints each character of s in turn.":
        "Um for por intervalo imprime cada caractere de s, um a um.",
    "What does \"hello\".find(\"l\") return?":
        "O que devolve \"hello\".find(\"l\")?",
    "find returns the zero-based position of the first match, or npos when absent.":
        "O find devolve a posição, a começar em zero, da primeira ocorrência, ou npos quando não existe.",
    "What does \"a,b,c\".find(\",\") return?":
        "O que devolve \"a,b,c\".find(\",\")?",
    "What does \"hello\" + 5 do?":
        "O que faz \"hello\" + 5?",
    "It appends 5": "Acrescenta 5",
    "It returns \"hello5\"": "Devolve \"hello5\"",
    "Which converts a character to upper case?":
        "Qual converte um caractere em maiúscula?",
    "What is \"hello\".substr(1)?":
        "Quanto é \"hello\".substr(1)?",
    "What is \"world\".substr(1)?":
        "Quanto é \"world\".substr(1)?",
    "What does std::string(\"hello\") + \"!\" give?":
        "O que dá std::string(\"hello\") + \"!\"?",
    "The two strings are joined end to end: 'hello!'.":
        "As duas strings juntam-se ponta a ponta: 'hello!'.",
    "What does \"Hello\" == \"hello\" evaluate to?":
        "Quanto dá \"Hello\" == \"hello\"?",
    "\"Hello\" and \"hello\" differ in case, so the comparison is false.":
        "\"Hello\" e \"hello\" diferem nas maiúsculas, por isso a comparação é falsa.",
    "What does \"hello\"[4] give?":
        "Quanto é \"hello\"[4]?",
    "What does \"hello\".substr(5) give?":
        "O que dá \"hello\".substr(5)?",
    "substr(5) starts at index 5, past the last character, so the result is empty.":
        "O substr(5) começa na posição 5, depois do último caractere, por isso o resultado fica vazio.",
    "What is \"hello\".size()?":
        "Quanto é \"hello\".size()?",
    "It counts the characters in \"hello\", which has 5 characters.":
        "Conta os caracteres de \"hello\", que tem 5 caracteres.",
    "What does \" hello \" need to become \"hello\"?":
        "O que tem \" hello \" de perder para ficar \"hello\"?",
    "std::string has no trim: the spaces have to be stripped from both ends by hand.":
        "A std::string não tem trim: os espaços têm de ser retirados das duas pontas à mão.",
    "What does \"hello\".find(\"z\") return?":
        "O que devolve \"hello\".find(\"z\")?",

    # ---- Java ----
    "What is \"Cpp\".charAt(1)?":
        "Quanto é \"Cpp\".charAt(1)?",
    "What is \"java\".charAt(3)?":
        "Quanto é \"java\".charAt(3)?",
    "What is \"python\".charAt(0)?":
        "Quanto é \"python\".charAt(0)?",
    "What is \"python\".length()?":
        "Quanto é \"python\".length()?",
    "What is \"code\".length()?":
        "Quanto é \"code\".length()?",
    "What is \"hello\".length()?":
        "Quanto é \"hello\".length()?",
    "Using charAt, what is the last character of \"hello\"?":
        "Usando o charAt, qual é o último caractere de \"hello\"?",
    "What does \"hello\".toUpperCase() return?":
        "O que devolve \"hello\".toUpperCase()?",
    "toUpperCase() returns a new string with every letter in upper case; the original is unchanged (strings are immutable).":
        "O toUpperCase() devolve uma string nova com todas as letras em maiúsculas; a original não muda (as strings são imutáveis).",
    "Are Java strings mutable?":
        "As strings de Java são mutáveis?",
    "Yes, with charAt": "Sim, com charAt",
    "No - a String is immutable: methods like substring return a new string.":
        "Não — uma String é imutável: métodos como o substring devolvem uma string nova.",
    "What is \"python\".substring(1, 4)?":
        "Quanto é \"python\".substring(1, 4)?",
    "What is \"abcdef\".substring(2, 4)?":
        "Quanto é \"abcdef\".substring(2, 4)?",
    "How many pieces does \"a,b,c\".split(\",\") return?":
        "Em quantas partes divide \"a,b,c\".split(\",\")?",
    "How many pieces does \"a b c\".split(\" \") return?":
        "Em quantas partes divide \"a b c\".split(\" \")?",
    "What is the index of the first character of a Java string?":
        "Qual é a posição do primeiro caractere de uma string Java?",
    "What does \"abc\".indexOf(\"b\") return?":
        "O que devolve \"abc\".indexOf(\"b\")?",
    "What happens with \"abc\".charAt(3)?":
        "O que acontece com \"abc\".charAt(3)?",
    "Repeated concatenation with +": "Concatenação repetida com +",
    "How do you build a string piece by piece efficiently?":
        "Como constróis uma string peça a peça com eficiência?",
    "StringBuffer is the only way": "O StringBuffer é a única forma",
    "What does \"hello\" + 5 + 1 evaluate to?":
        "O que dá \"hello\" + 5 + 1?",
    "The left operand is a string, so both numbers are appended: hello51.":
        "O operando da esquerda é texto, por isso os dois números são acrescentados: hello51.",
    "What does \"hello\".concat(\"!\") return?":
        "O que devolve \"hello\".concat(\"!\")?",
    "concat returns a new string with the argument appended: 'hello!'.":
        "O concat devolve uma string nova com o argumento acrescentado: 'hello!'.",
    "What does \"a,b,c\".split(\",\").length return?":
        "O que devolve \"a,b,c\".split(\",\").length?",
    "What does \"Hello\".equals(\"hello\") return?":
        "O que devolve \"Hello\".equals(\"hello\")?",
    "equals compares the contents of the two strings and returns the result.":
        "O equals compara o conteúdo das duas strings e devolve o resultado.",
    "What does \"Hello\".equalsIgnoreCase(\"hello\") return?":
        "O que devolve \"Hello\".equalsIgnoreCase(\"hello\")?",
    "It compares ignoring letter case, so different capitalisation still matches.":
        "Compara sem olhar às maiúsculas, por isso letras com capitalização diferente continuam iguais.",
    "What is \"hello\".charAt(4)?":
        "Quanto é \"hello\".charAt(4)?",
    "What happens with \"hello\".substring(5)?":
        "O que acontece com \"hello\".substring(5)?",
    "It returns 'hello'": "Devolve 'hello'",
    "How do you build text efficiently in a loop?":
        "Como constróis texto com eficiência dentro de um ciclo?",
    "String with + every time": "String com + de cada vez",
    "StringBuilder appends without copying the whole text each time.":
        "O StringBuilder acrescenta sem copiar o texto todo de cada vez.",

    # ---- C# ----
    "What is \"python\".Length?":
        "Quanto é \"python\".Length?",
    "It counts the characters in \"python\", which has 6 characters.":
        "Conta os caracteres de \"python\", que tem 6 caracteres.",
    "What is \"code\".Length?":
        "Quanto é \"code\".Length?",
    "It counts the characters in \"code\", which has 4 characters.":
        "Conta os caracteres de \"code\", que tem 4 caracteres.",
    "What is \"hello\".Length?":
        "Quanto é \"hello\".Length?",
    "What does \"hello\".ToUpper() return?":
        "O que devolve \"hello\".ToUpper()?",
    "ToUpper() returns a copy with every letter in upper case; the original string is unchanged.":
        "O ToUpper() devolve uma cópia com todas as letras em maiúsculas; a string original não muda.",
    "Are strings mutable in C#?":
        "As strings são mutáveis em C#?",
    "Yes, with brackets": "Sim, com índices",
    "No - a string is immutable; methods return new strings instead of changing the original.":
        "Não — uma string é imutável; os métodos devolvem strings novas em vez de alterar a original.",
    "What is \"python\".Substring(1, 4)?":
        "Quanto é \"python\".Substring(1, 4)?",
    "What is \"abcdef\".Substring(2, 4)?":
        "Quanto é \"abcdef\".Substring(2, 4)?",
    "How many pieces does \"a,b,c\".Split(\",\") return?":
        "Em quantas partes divide \"a,b,c\".Split(\",\")?",
    "How many pieces does \"a b c\".Split(\" \") return?":
        "Em quantas partes divide \"a b c\".Split(\" \")?",
    "What does \"abc\".IndexOf(\"b\") return?":
        "O que devolve \"abc\".IndexOf(\"b\")?",
    "IndexOf returns the zero-based position where the text first appears, or -1.":
        "O IndexOf devolve a posição, a começar em zero, onde o texto aparece pela primeira vez, ou -1.",
    "What is the index of the first character of a C# string?":
        "Qual é a posição do primeiro caractere de uma string C#?",
    "How do you build text piece by piece efficiently?":
        "Como constróis texto peça a peça com eficiência?",
    "Repeated + concatenation": "Concatenação com + repetida",
    "StringBuilder appends the pieces without rebuilding the whole text each time.":
        "O StringBuilder acrescenta as peças sem reconstruir o texto todo de cada vez.",
    "What does $\"Hello, {name}\" produce when name is \"Ada\"?":
        "O que produz $\"Hello, {name}\" quando name é \"Ada\"?",
    "The $ marks the string as interpolated: every {expression} is replaced by its value, so {name} becomes Ada. It is the same replacement string.Format would do, written inline.":
        "O $ marca a string como interpolada: cada {expressão} é substituída pelo seu valor, por isso {name} fica Ada. É a mesma substituição que o string.Format faria, escrita no próprio sítio.",
    "What does \"hello\" + \"!\" evaluate to?":
        "O que dá \"hello\" + \"!\"?",
    "What does \"a,b,c\".Split(\",\").Length return?":
        "O que devolve \"a,b,c\".Split(\",\").Length?",
    "== compares the two strings for equality and gives true.":
        "O == compara as duas strings e dá true.",
    "What does \"hello\".Replace(\"l\", \"L\") return?":
        "O que devolve \"hello\".Replace(\"l\", \"L\")?",
    "What does \"hello\".IndexOf(\"z\") return?":
        "O que devolve \"hello\".IndexOf(\"z\")?",
    "What does \" hello \".Trim() give?":
        "O que dá \" hello \".Trim()?",
    "Trim removes the whitespace from both ends and returns what is left: 'hello'.":
        "O Trim retira os espaços das duas pontas e devolve o que fica: 'hello'.",
    "What does \"hello\".Substring(5) return?":
        "O que devolve \"hello\".Substring(5)?",
    "Substring(5) starts at index 5, past the last character, so the result is an empty string.":
        "A Substring(5) começa na posição 5, depois do último caractere, por isso o resultado é uma string vazia.",
    # ---- Python ----
    "What is \"Cpp\"[0]?":
        "Quanto é \"Cpp\"[0]?",
    "Strings are zero-indexed, so index 0 of \"Cpp\" is its character number 1 (C).":
        "As strings começam em zero, por isso a posição 0 de \"Cpp\" é o caractere número 1 (C).",
    "What is \"java\"[1]?":
        "Quanto é \"java\"[1]?",
    "Strings are zero-indexed, so index 1 of \"java\" is its character number 2 (a).":
        "As strings começam em zero, por isso a posição 1 de \"java\" é o caractere número 2 (a).",
    "What is \"ruby\"[2]?":
        "Quanto é \"ruby\"[2]?",
    "Strings are zero-indexed, so index 2 of \"ruby\" is its character number 3 (b).":
        "As strings começam em zero, por isso a posição 2 de \"ruby\" é o caractere número 3 (b).",
    "What is the last character of \"python\"?":
        "Qual é o último caractere de \"python\"?",
    "What is the last character of \"code\"?":
        "Qual é o último caractere de \"code\"?",
    "What does \"HELLO\".lower() return?":
        "O que devolve \"HELLO\".lower()?",
    "lower() returns a copy with every letter in lower case.":
        "O lower() devolve uma cópia com todas as letras em minúsculas.",
    "What does \"PYTHON\".lower() return?":
        "O que devolve \"PYTHON\".lower()?",
    "What is \"cat\" + \"dog\"?":
        "Quanto é \"cat\" + \"dog\"?",
    "What is \"sun\" + \"rise\"?":
        "Quanto é \"sun\" + \"rise\"?",
    "Are Python strings mutable?":
        "As strings de Python são mutáveis?",
    "Yes, you can change any character":
        "Sim, podes mudar qualquer caractere",
    "Strings are immutable in Python: you build a new string instead of changing one.":
        "As strings são imutáveis em Python: constróis uma string nova em vez de alterar a existente.",
    "What is \"python\"[1:4]?":
        "Quanto é \"python\"[1:4]?",
    "Slicing [a:b] takes the characters from index a up to (not including) b.":
        "A fatia [a:b] leva os caracteres da posição a até b (sem incluir b).",
    "What is \"abcdef\"[2:4]?":
        "Quanto é \"abcdef\"[2:4]?",
    "What is \"hello\"[0:5]?":
        "Quanto é \"hello\"[0:5]?",
    "What is \"a\" in \"cat\"?":
        "Quanto é \"a\" in \"cat\"?",
    "in tests membership: it is True when the text contains the character.":
        "O in testa pertença: é True quando o texto contém o caractere.",
    "What is \"z\" in \"dog\"?":
        "Quanto é \"z\" in \"dog\"?",
    "What does \"a,b,c\".split(\",\") return?":
        "O que devolve \"a,b,c\".split(\",\")?",
    "split(\",\") cuts the text at every comma and returns the pieces as a list.":
        "O split(\",\") corta o texto em cada vírgula e devolve as partes numa lista.",
    "What does \" hi \".strip() return?":
        "O que devolve \" hi \".strip()?",
    "strip() removes whitespace from both ends and returns the result.":
        "O strip() retira os espaços das duas pontas e devolve o resultado.",
    "What does \"a-b-c\".replace(\"-\", \"_\") return?":
        "O que devolve \"a-b-c\".replace(\"-\", \"_\")?",
    "Every dash is replaced by an underscore, so a-b-c becomes a_b_c.":
        "Cada traço é substituído por um underscore, por isso a-b-c fica a_b_c.",
    "What is \"cat\" * 3?":
        "Quanto é \"cat\" * 3?",
    "Multiplying a string by 3 repeats it three times: catcatcat.":
        "Multiplicar uma string por 3 repete-a três vezes: catcatcat.",
    "What is \"ab\" * 3?":
        "Quanto é \"ab\" * 3?",
    "Multiplying a string by 3 repeats it three times: ababab.":
        "Multiplicar uma string por 3 repete-a três vezes: ababab.",
    "What is \"hello\"[-1]?":
        "Quanto é \"hello\"[-1]?",
    "Strings are zero-indexed, so index -1 of \"hello\" is its character number 5 (o).":
        "As strings começam em zero, por isso a posição -1 de \"hello\" é o caractere número 5 (o).",
    "What is \"hello\"[-2]?":
        "Quanto é \"hello\"[-2]?",
    "Strings are zero-indexed, so index -2 of \"hello\" is its character number 4 (l).":
        "As strings começam em zero, por isso a posição -2 de \"hello\" é o caractere número 4 (l).",
    "What is \"world\"[-1]?":
        "Quanto é \"world\"[-1]?",
    "Strings are zero-indexed, so index -1 of \"world\" is its character number 5 (d).":
        "As strings começam em zero, por isso a posição -1 de \"world\" é o caractere número 5 (d).",
    "What is \"world\"[-2]?":
        "Quanto é \"world\"[-2]?",
    "Strings are zero-indexed, so index -2 of \"world\" is its character number 4 (l).":
        "As strings começam em zero, por isso a posição -2 de \"world\" é o caractere número 4 (l).",
    "How many vowels does \"education\" have?":
        "Quantas vogais tem \"education\"?",
    "Count the vowel letters (a, e, i, o, u) in the text.":
        "Conta as vogais (a, e, i, o, u) do texto.",
    "How many vowels does \"sky\" have?":
        "Quantas vogais tem \"sky\"?",
    "What does \"aaa\".replace(\"a\", \"b\") return?":
        "O que devolve \"aaa\".replace(\"a\", \"b\")?",
    "replace() swaps every occurrence of the first argument with the second, leaving the rest of the text untouched.":
        "O replace() troca todas as ocorrências do primeiro argumento pelo segundo e deixa o resto do texto intacto.",

    # ---- Rust ----
    "Text in Rust: String and &str, UTF-8, length, slicing, splitting and building text.":
        "Texto em Rust: String e &str, UTF-8, comprimento, fatias, divisão e construção de texto.",
    "Read the line and drop the trailing newline.":
        "Lê a linha e retira a mudança de linha final.",
    "chars().count() counts characters, not bytes.":
        "O chars().count() conta caracteres, não bytes.",
    "to_uppercase returns a new String.":
        "O to_uppercase devolve uma String nova.",
    "Keep only the line, without the newline.":
        "Guarda só a linha, sem a mudança de linha.",
    "chars() turns the text into characters.":
        "O chars() transforma o texto em caracteres.",
    "next() gives the first one as an Option.":
        "O next() dá o primeiro como Option.",
    "Which Rust type owns a growable, heap-allocated string?":
        "Que tipo de Rust possui uma string que cresce, guardada no heap?",
    "String owns its bytes on the heap and can grow; &str only borrows text.":
        "A String possui os seus bytes no heap e pode crescer; a &str apenas empresta texto.",
    "What is `&str` in Rust?":
        "O que é `&str` em Rust?",
    "An owned string": "Uma string própria",
    "A borrowed string slice": "Uma fatia de string emprestada",
    "A single character": "Um único caractere",
    "A vector of bytes": "Um vetor de bytes",
    "&str is a borrowed view over UTF-8 text and does not own the bytes.":
        "A &str é uma vista emprestada sobre texto UTF-8 e não possui os bytes.",
    "What does \"hello\".len() return?":
        "O que devolve \"hello\".len()?",
    "The number of words": "O número de palavras",
    "len counts bytes, and the five ASCII letters of hello are five bytes.":
        "O len conta bytes, e as cinco letras ASCII de hello são cinco bytes.",
    "What does \"aé\".len() return?":
        "O que devolve \"aé\".len()?",
    "len counts bytes; é takes two bytes in UTF-8, so the total is three.":
        "O len conta bytes; o é ocupa dois bytes em UTF-8, por isso o total é três.",
    "What does \"aé\".chars().count() return?":
        "O que devolve \"aé\".chars().count()?",
    "chars walks Unicode scalar values, so the two characters count as two.":
        "O chars percorre valores escalares Unicode, por isso os dois caracteres contam como dois.",
    "Can a String be indexed with an integer, as in s[0]?":
        "Uma String pode ser indexada com um inteiro, como em s[0]?",
    "Yes, it returns a char": "Sim, devolve um char",
    "No, Rust has no integer indexing for strings":
        "Não, Rust não tem indexação por inteiro para strings",
    "Only for ASCII text": "Só para texto ASCII",
    "Only with a mutable string": "Só com uma string mutável",
    "Rust refuses integer indexing because a byte is not always a character; use chars or a byte slice.":
        "Rust recusa a indexação por inteiro porque um byte nem sempre é um caractere; usa chars ou uma fatia de bytes.",
    "What does `s.chars().nth(2)` return?":
        "O que devolve `s.chars().nth(2)`?",
    "nth returns Option<char>: None when the string is shorter than the requested position.":
        "O nth devolve Option<char>: None quando a string é mais curta do que a posição pedida.",
    "What does \"Hello\".to_uppercase() return?":
        "O que devolve \"Hello\".to_uppercase()?",
    "to_uppercase returns a new String with the letters converted to upper case.":
        "O to_uppercase devolve uma String nova com as letras em maiúsculas.",
    "What does \"Hi\".to_lowercase() return?":
        "O que devolve \"Hi\".to_lowercase()?",
    "to_lowercase returns a new String with every letter in lower case.":
        "O to_lowercase devolve uma String nova com todas as letras em minúsculas.",
    "What does \"  hi  \".trim() return?":
        "O que devolve \"  hi  \".trim()?",
    "trim removes whitespace from both ends and leaves the text between them.":
        "O trim retira os espaços das duas pontas e deixa o texto do meio.",
    "How many parts does \"a,b,c\".split(',') produce?":
        "Em quantas partes divide \"a,b,c\".split(',')?",
    "split cuts at each comma, producing three pieces: a, b and c.":
        "O split corta em cada vírgula e produz três partes: a, b e c.",
    "How many parts does \"a  b c\".split_whitespace() produce?":
        "Em quantas partes divide \"a  b c\".split_whitespace()?",
    "split_whitespace collapses runs of spaces, so the line has three words.":
        "O split_whitespace junta sequências de espaços, por isso a linha tem três palavras.",
    "What does \"hello\".contains(\"ell\") return?":
        "O que devolve \"hello\".contains(\"ell\")?",
    "contains tests for the substring and returns a bool.":
        "O contains procura a substring e devolve um bool.",
    "What does \"hello\".starts_with(\"he\") return?":
        "O que devolve \"hello\".starts_with(\"he\")?",
    "starts_with checks the prefix and returns true for he.":
        "O starts_with verifica o prefixo e dá true para he.",
    "What does \"hello\".ends_with(\"lo\") return?":
        "O que devolve \"hello\".ends_with(\"lo\")?",
    "ends_with checks the suffix and returns true for lo.":
        "O ends_with verifica o sufixo e dá true para lo.",
    "replace swaps every occurrence, so both l characters become L.":
        "O replace troca todas as ocorrências, por isso os dois l ficam L.",
    "let mut s = String::from(\"a\"); s.push_str(\"b\"); What is s?":
        "let mut s = String::from(\"a\"); s.push_str(\"b\"); Quanto vale s?",
    "push_str appends the borrowed text to the existing String.":
        "O push_str acrescenta o texto emprestado à String existente.",
    "What does s.push('c') add to a String?":
        "O que acrescenta s.push('c') a uma String?",
    "A string": "Uma string",
    "A single char": "Um único char",
    "A byte": "Um byte",
    "A line": "Uma linha",
    "push takes one char; push_str takes a &str.":
        "O push leva um char; o push_str leva uma &str.",
    "What does format!(\"{}-{}\", 1, 2) return?":
        "O que devolve format!(\"{}-{}\", 1, 2)?",
    "format builds a new String and replaces each placeholder with its argument.":
        "O format constrói uma String nova e substitui cada marcador pelo respetivo argumento.",
    "What does \"ha\".repeat(3) return?":
        "O que devolve \"ha\".repeat(3)?",
    "repeat concatenates the same text three times.":
        "O repeat concatena o mesmo texto três vezes.",
    "What does String::from(\"5\").parse::<i32>() return?":
        "O que devolve String::from(\"5\").parse::<i32>()?",
    "parse returns a Result: Ok with the number or Err with the parse failure.":
        "O parse devolve um Result: Ok com o número ou Err com a falha de leitura.",
    "What happens with \"abc\" + \"def\"?":
        "O que acontece com \"abc\" + \"def\"?",
    "It returns \"abcdef\"": "Devolve \"abcdef\"",
    "It does not compile: &str + &str is not implemented":
        "Não compila: &str + &str não está implementado",
    "It panics": "Entra em pânico",
    "It returns \"abc\"": "Devolve \"abc\"",
    "The + operator is implemented for String + &str, not for two borrowed slices.":
        "O operador + está implementado para String + &str, não para duas fatias emprestadas.",
    "let s = String::from(\"hi\"); let t = s + \"!\"; What happens to s?":
        "let s = String::from(\"hi\"); let t = s + \"!\"; O que acontece a s?",
    "s is still usable": "s continua utilizável",
    "s becomes empty": "s fica vazia",
    "s is moved and cannot be used again":
        "s é movida e já não pode ser usada",
    "s is copied": "s é copiada",
    "Adding a &str to a String consumes the String, so s is moved into the result.":
        "Acrescentar uma &str a uma String consome a String, por isso s passa para o resultado.",
    "What does s.as_str() do?":
        "O que faz s.as_str()?",
    "Moves the string": "Move a string",
    "Clones the string": "Clona a string",
    "Converts to bytes": "Converte em bytes",
    "Borrows the string as &str": "Empresta a string como &str",
    "as_str borrows the String as a &str without copying or moving it.":
        "O as_str empresta a String como &str sem a copiar nem mover.",
    "What is the byte length of \"héllo\"?":
        "Qual é o comprimento em bytes de \"héllo\"?",
    "The four ASCII letters take four bytes and é takes two, for six in total.":
        "As quatro letras ASCII ocupam quatro bytes e o é ocupa dois, seis no total.",
    "Why can `&s[0..1]` panic?":
        "Porque pode `&s[0..1]` entrar em pânico?",
    "Because strings are immutable": "Porque as strings são imutáveis",
    "Because the slice may cut a UTF-8 character":
        "Porque a fatia pode cortar um caractere UTF-8",
    "Because 1 is not a valid index": "Porque 1 não é um índice válido",
    "Because s must be mut": "Porque s tem de ser mut",
    "Slicing works on byte offsets, so a range that ends inside a multi-byte character panics.":
        "As fatias funcionam por deslocamento de bytes, por isso um intervalo que acaba dentro de um caractere multibyte entra em pânico.",
    "What does s.find(\"ll\") return?":
        "O que devolve s.find(\"ll\")?",
    "find returns Some(byte index) or None when the text is absent.":
        "O find devolve Some(índice em bytes) ou None quando o texto não existe.",
    "What does String::new() create?":
        "O que cria String::new()?",
    "A string with one space": "Uma string com um espaço",
    "A null string": "Uma string nula",
    "A string with \"new\"": "Uma string com \"new\"",
    "String::new creates an empty, growable String.":
        "O String::new cria uma String vazia que pode crescer.",
    "Which method appends another string to a String?":
        "Que método acrescenta outra string a uma String?",
    "push_str appends a &str; push appends a single char.":
        "O push_str acrescenta uma &str; o push acrescenta um único char.",
    "Where does a string literal like \"hi\" live?":
        "Onde vive um literal de texto como \"hi\"?",
    "On the heap": "No heap",
    "In the binary, as a &'static str": "No binário, como &'static str",
    "In a Vec": "Num Vec",
    "On the stack as a String": "Na stack como String",
    "Literals are baked into the program as static borrowed text.":
        "Os literais ficam gravados no programa como texto estático emprestado.",
}

# --- FIM (nao remover) ---
