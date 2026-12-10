"""Traducoes do nivel 1 no track de PHP (acrescentado depois dos outros cinco)."""

STRINGS = {
    "Print the texts Hello! and How are you? on two lines, in that order.":
        "Imprime os textos Hello! e How are you? em duas linhas, por essa ordem.",
    "One echo per line.": "Um echo por linha.",
    "Read one line and print it twice, each time on its own line.":
        "Lê uma linha e imprime-a duas vezes, cada vez na sua própria linha.",
    "Read the line once, then use it twice.":
        "Lê a linha uma vez e usa-a duas vezes.",

    "Which PHP construct writes text to the screen?":
        "Que construção de PHP escreve texto no ecrã?",
    "echo writes its arguments to standard output; it is a language construct, not a function.":
        "O echo escreve os seus argumentos na saída padrão; é uma construção da linguagem, não uma função.",
    "What does echo add after the text on its own?":
        "O que acrescenta o echo depois do texto, por si só?",
    "A newline": "Uma mudança de linha",
    "echo writes exactly what it is given, so a line break has to be part of the text.":
        "O echo escreve exatamente o que recebe, por isso a mudança de linha tem de fazer parte do texto.",
    "Which character starts a PHP variable name?":
        "Que caractere inicia o nome de uma variável em PHP?",
    "Every variable starts with a dollar sign, as in $count or $name.":
        "Cada variável começa com um cifrão, como em $count ou $name.",
    "Which operator joins two strings in PHP?":
        "Que operador junta duas strings em PHP?",
    "The plus sign": "O sinal de mais",
    "The ampersand": "O ampersand",
    "The double colon": "Os dois pontos duplos",
    "The dot": "O ponto",
    "The dot joins the two strings end to end, as in \"Hello, \" . $name.":
        "O ponto junta as duas strings de ponta a ponta, como em \"Hello, \" . $name.",
    "Are PHP variable names case-sensitive?":
        "Os nomes de variáveis em PHP distinguem maiúsculas de minúsculas?",
    "Yes, $name and $Name are different": "Sim, $name e $Name são diferentes",
    "No, both name the same variable": "Não, os dois nomeiam a mesma variável",
    "Only inside functions": "Só dentro de funções",
    "Only in double quotes": "Só entre aspas duplas",
    "PHP treats $name and $Name as different variables, so the spelling has to match.":
        "O PHP trata $name e $Name como variáveis diferentes, por isso a grafia tem de coincidir.",
    "The dot joins the three pieces, so the output is Hello, Anna! with no line break.":
        "O ponto junta as três peças, por isso a saída é Hello, Anna! sem mudança de linha.",
    "The dot joins the three pieces, so the output is Hello, Bruno! with no line break.":
        "O ponto junta as três peças, por isso a saída é Hello, Bruno! sem mudança de linha.",
    "The dot joins the three pieces, so the output is Hello, Carla! with no line break.":
        "O ponto junta as três peças, por isso a saída é Hello, Carla! sem mudança de linha.",
    "The dot joins the three pieces, so the output is Hello, Diego! with no line break.":
        "O ponto junta as três peças, por isso a saída é Hello, Diego! sem mudança de linha.",
    "Double quotes interpolate variables, so $name is replaced by Anna.":
        "As aspas duplas interpolam variáveis, por isso $name é substituído por Anna.",
    "Single quotes do not interpolate, so the text goes out exactly as written.":
        "As aspas simples não interpolam, por isso o texto sai exatamente como foi escrito.",
    "Which quotes interpolate variables in PHP?":
        "Que aspas interpolam variáveis em PHP?",
    "Single quotes": "Aspas simples",
    "Backticks": "Acentos graves",
    "Angle brackets": "Parênteses angulares",
    "Double quotes": "Aspas duplas",
    "Only double quotes (and heredoc) replace a variable with its value.":
        "Só as aspas duplas (e o heredoc) substituem uma variável pelo seu valor.",
    "What does \\n mean inside a double-quoted string?":
        "O que significa \\n dentro de uma string entre aspas duplas?",
    "A literal backslash and an n": "Uma barra invertida e um n literais",
    "\\n is the escape sequence for a new line, so the text continues on the next line.":
        "\\n é a sequência de escape para uma nova linha, por isso o texto continua na linha seguinte.",
    "Which function reads one line from standard input in a PHP CLI script?":
        "Que função lê uma linha da entrada padrão num script PHP de linha de comandos?",
    "fgets(STDIN) reads one line, newline included, and returns false at the end of the input.":
        "O fgets(STDIN) lê uma linha, incluindo a mudança de linha, e devolve false no fim da entrada.",
    "What does trim() remove from a line read with fgets?":
        "O que remove o trim() a uma linha lida com fgets?",
    "Every space in the line": "Todos os espaços da linha",
    "The last character only": "Só o último caractere",
    "The whitespace at both ends": "Os espaços em branco dos dois extremos",
    "The digits": "Os dígitos",
    "trim() strips spaces, tabs and the trailing newline from both ends of the text.":
        "O trim() retira espaços, tabulações e a mudança de linha final dos dois extremos do texto.",
    "What does fgets return when there is no more input?":
        "O que devolve o fgets quando não há mais entrada?",
    "fgets returns false at the end of the input, which is why the read is often compared with false.":
        "O fgets devolve false no fim da entrada, e é por isso que a leitura é muitas vezes comparada com false.",
    "Which tag opens a PHP block in a .php file?":
        "Que etiqueta abre um bloco PHP num ficheiro .php?",
    "<?php": "<?php",
    "<script php>": "<script php>",
    "<php>": "<php>",
    "<?phpBlock": "<?phpBlock",
    "A PHP block starts with <?php and runs to the closing tag or to the end of the file.":
        "Um bloco PHP começa com <?php e vai até à etiqueta de fecho ou ao fim do ficheiro.",
    "Must a file that contains only PHP code end with the ?> tag?":
        "Um ficheiro que só tem código PHP tem de terminar com a etiqueta ?>?",
    "No, it can be left out": "Não, pode ser omitida",
    "Only when it prints text": "Só quando imprime texto",
    "The closing tag is optional, and leaving it out avoids printing stray whitespace after the code.":
        "A etiqueta de fecho é opcional, e omiti-la evita imprimir espaços em branco a mais depois do código.",
    "Which pair marks a block comment in PHP?":
        "Que par marca um comentário de bloco em PHP?",
    "<!-- and -->": "<!-- e -->",
    "{- and -}": "{- e -}",
    "/* and */": "/* e */",
    "(# and #)": "(# e #)",
    "A block comment starts with /* and ends with */, possibly across several lines.":
        "Um comentário de bloco começa com /* e acaba com */, podendo ocupar várias linhas.",
    "Which of these starts a single-line comment in PHP?":
        "Qual destes inicia um comentário de uma linha em PHP?",
    "Two slashes start a comment that runs to the end of the line.":
        "Duas barras iniciam um comentário que vai até ao fim da linha.",
    "Does a simple PHP statement need a semicolon at the end?":
        "Uma instrução simples de PHP precisa de ponto e vírgula no fim?",
    "Only with echo": "Só com o echo",
    "Every simple statement ends with a semicolon; the closing tag is what can be left out.":
        "Cada instrução simples termina com ponto e vírgula; o que pode ser omitido é a etiqueta de fecho.",
    "echo does not add a line break, so the second call continues on the same line.":
        "O echo não acrescenta mudança de linha, por isso a segunda chamada continua na mesma linha.",
    "The \\n inside the string ends the first line, so two starts on the next line.":
        "O \\n dentro da string termina a primeira linha, por isso o two começa na linha seguinte.",
    "What does echo do with several arguments separated by commas?":
        "O que faz o echo com vários argumentos separados por vírgulas?",
    "Prints only the first": "Imprime só o primeiro",
    "Adds a space between them": "Acrescenta um espaço entre eles",
    "Adds a newline between them": "Acrescenta uma mudança de linha entre eles",
    "Prints them one after another": "Imprime-os um a seguir ao outro",
    "echo \"a\", \"b\" prints ab: the arguments are written in order with no separator.":
        "echo \"a\", \"b\" imprime ab: os argumentos são escritos por ordem, sem separador.",
    "What does $word . \"\\n\" build when $word holds hi?":
        "O que constrói $word . \"\\n\" quando $word tem hi?",
    "hi followed by a newline": "hi seguido de uma mudança de linha",
    "hi and a literal backslash-n": "hi e uma barra invertida com n literais",
    "The word twice": "A palavra duas vezes",
    "The dot joins the word and the escape sequence, so hi goes out with a line break after it.":
        "O ponto junta a palavra e a sequência de escape, por isso o hi sai com uma mudança de linha a seguir.",
    "Which of these is a valid PHP variable name?":
        "Qual destes é um nome de variável válido em PHP?",
    "A variable starts with $ and goes on with a letter or underscore, then letters, digits or underscores.":
        "Uma variável começa com $ e continua com uma letra ou underscore, depois letras, dígitos ou underscores.",
    "The braces delimit the variable name inside the string, so the output is Hi, Ada!.":
        "As chavetas delimitam o nome da variável dentro da string, por isso a saída é Hi, Ada!.",
    "What does PHP_EOL contain?": "O que contém o PHP_EOL?",
    "The word EOL": "A palavra EOL",
    "A carriage return only": "Só um retorno de carro",
    "The newline of the current system": "A mudança de linha do sistema atual",
    "PHP_EOL is the platform newline, so the same script writes the right line break on every system.":
        "O PHP_EOL é a mudança de linha da plataforma, por isso o mesmo script escreve a mudança certa em todos os sistemas.",
    "How many lines does this program write?":
        "Quantas linhas escreve este programa?",
    "The \\n splits the text, so a and b land on separate lines.":
        "O \\n divide o texto, por isso o a e o b ficam em linhas separadas.",
    "Which construct prints one value and returns 1?":
        "Que construção imprime um valor e devolve 1?",
    "print writes the value and returns 1, so it can be used inside an expression.":
        "O print escreve o valor e devolve 1, por isso pode ser usado dentro de uma expressão.",
}
