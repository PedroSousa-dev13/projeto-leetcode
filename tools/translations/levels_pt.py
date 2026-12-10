"""Traducoes de conteudo - niveis das linguagens.

Uma entrada por frase inglesa. Só entra o que é prosa: valores como `std::cout`,
`int x = 5;` ou `42` ficam iguais de proposito. Enunciados com codigo usam a
traducao da primeira linha ("O que imprime isto?") e o codigo fica intacto.
"""

STRINGS = {
    # ---- nivel 1: meta ----
    "First Output": "Primeira Saída",
    "Make the computer talk. Learn to print and to read what the user types.":
        "Faz o computador falar. Aprende a imprimir e a ler o que o utilizador escreve.",
    "Print exactly the text Hello, Coder! on the screen. Nothing more, nothing less.":
        "Imprime exatamente o texto Hello, Coder! no ecrã. Nem mais, nem menos.",
    "Use your language's print/output statement.":
        "Usa a instrução de impressão/saída da tua linguagem.",
    "Text goes inside quotes.": "O texto vai entre aspas.",
    "Personal Echo": "Eco Pessoal",
    "Read one line containing a name from the input and greet that person: print Hello, <name>! (replace <name> with the name that was read).":
        "Lê uma linha com um nome da entrada e cumprimenta essa pessoa: imprime Hello, <name>! (substitui <name> pelo nome lido).",
    "Read a whole line, then build the greeting string.":
        "Lê uma linha inteira e depois constrói a saudação.",
    "Concatenate or interpolate your strings.":
        "Concatena ou interpola as strings.",
    "Two Lines": "Duas Linhas",
    "Repeat After Me": "Repete Depois de Mim",
    "Read one word from the input and print it twice, each on its own line.":
        "Lê uma palavra da entrada e imprime-a duas vezes, cada uma na sua linha.",
    "Read the word once, then use it twice.":
        "Lê a palavra uma vez e usa-a duas vezes.",
    "Make the computer talk: print text, format values and read a line from the terminal.":
        "Faz o computador falar: imprime texto, formata valores e lê uma linha do terminal.",
    "Use the println! macro with a string literal.":
        "Usa a macro println! com um literal de string.",
    "The text must match exactly, including capital letters.":
        "O texto tem de coincidir exatamente, incluindo as maiúsculas.",
    "Read one line containing a name and print Hello, <name>! using that name.":
        "Lê uma linha com um nome e imprime Hello, <name>! com esse nome.",
    "Read stdin into a mutable String with read_line and trim it.":
        "Lê o stdin para uma String mutável com read_line e faz trim.",
    "Use a {} placeholder in println!.":
        "Usa um marcador {} no println!.",
    "Print exactly these two lines: Hello! and then How are you?":
        "Imprime exatamente estas duas linhas: Hello! e depois How are you?",
    "One println! per line.": "Um println! por linha.",
    "Check the question mark and the exclamation marks.":
        "Repara no ponto de interrogação e nos pontos de exclamação.",
    "One print statement per line.": "Uma instrução de impressão por linha.",

    # ---- cabecalhos de enunciados com codigo ----
    "What does this print?": "O que imprime isto?",
    "What does this program print?": "O que imprime este programa?",

    # ---- C++ ----
    "Which object sends data to the console in C++?":
        "Que objeto envia dados para a consola em C++?",
    "Ends the line": "Termina a linha",
    "'a' is a char, \"a\" is a string": "'a' é um char, \"a\" é uma string",
    "std::cout is the output stream: data flows out with <<. std::cin is its opposite and reads data in with >>.":
        "std::cout é o fluxo de saída: os dados saem com <<. std::cin é o oposto e lê dados com >>.",
    "How do you read a whole line into a std::string?":
        "Como lês uma linha inteira para um std::string?",
    "operator >> stops reading at the first space, so std::getline(std::cin, s) is the safe way to read a whole line including spaces.":
        "O operador >> para de ler no primeiro espaço, por isso std::getline(std::cin, s) é a forma segura de ler uma linha inteira com espaços.",
    "Which stream writes to the console in C++?":
        "Que fluxo escreve para a consola em C++?",
    "What does std::endl do?": "O que faz o std::endl?",
    "Reads a line": "Lê uma linha",
    "std::endl writes a new line and flushes the stream.":
        "O std::endl escreve uma nova linha e força a saída do fluxo.",
    "What is the difference between \"a\" and 'a' in C++?":
        "Qual é a diferença entre \"a\" e 'a' em C++?",
    "There is none": "Não há diferença",
    "It does not work on literals": "Não funciona com literais",
    "You are using a name from the standard namespace":
        "Estás a usar um nome do espaço de nomes padrão",
    "'a' is a char literal; \"a\" is a string literal.":
        "'a' é um literal char; \"a\" é um literal de string.",
    "Which character ends a simple statement in C++?":
        "Que caractere termina uma instrução simples em C++?",
    "A simple statement ends with a semicolon.":
        "Uma instrução simples termina com ponto e vírgula.",
    "Which of these starts a single-line comment in C++?":
        "Qual destes inicia um comentário de uma linha em C++?",
    "// starts a single-line comment; the rest of the line is ignored.":
        "// inicia um comentário de uma linha; o resto da linha é ignorado.",
    "Which header do you need for std::cout?":
        "Que cabeçalho precisas para o std::cout?",
    "std::cout lives in <iostream>; <cmath> is maths, <string> is std::string and <vector> the dynamic array.":
        "O std::cout vive em <iostream>; <cmath> é matemática, <string> é o std::string e <vector> o array dinâmico.",
    "What should main return in C++?": "O que deve devolver o main em C++?",
    "main returns an int: 0 usually means the program finished successfully.":
        "O main devolve um int: 0 significa normalmente que o programa terminou com sucesso.",
    "What does std:: mean?": "O que significa std::?",
    "A pointer": "Um ponteiro",
    "std:: qualifies a name from the standard library namespace.":
        "std:: qualifica um nome do espaço de nomes da biblioteca padrão.",
    "Which operator reads input into a variable?":
        "Que operador lê a entrada para uma variável?",
    "std::cin >> x reads from standard input into x; cout writes.":
        "std::cin >> x lê da entrada padrão para x; o cout escreve.",
    "String concatenation joins the texts end to end: Hello, Anna!.":
        "A concatenação de strings junta os textos ponta a ponta: Hello, Anna!.",
    "String concatenation joins the texts end to end: Hello, Bruno!.":
        "A concatenação de strings junta os textos ponta a ponta: Hello, Bruno!.",
    "It evaluates 2 + 3, which is 5, and cout writes 5.":
        "Avalia 2 + 3, que é 5, e o cout escreve 5.",
    "It evaluates 10 - 4, which is 6, and cout writes 6.":
        "Avalia 10 - 4, que é 6, e o cout escreve 6.",
    "It evaluates 6 * 7, which is 42, and cout writes 42.":
        "Avalia 6 * 7, que é 42, e o cout escreve 42.",
    "The literal \"x = \" is written first, then the number 3.":
        "O literal \"x = \" é escrito primeiro, depois o número 3.",
    "The literal \"x = \" is written first, then the number 40.":
        "O literal \"x = \" é escrito primeiro, depois o número 40.",
    "The literal \"x = \" is written first, then the number 99.":
        "O literal \"x = \" é escrito primeiro, depois o número 99.",
    "With two int operands the division truncates towards zero: 5 / 2 stores only the whole part.":
        "Com dois operandos int a divisão trunca para zero: 5 / 2 guarda só a parte inteira.",
    "With two int operands the division truncates towards zero: 9 / 4 stores only the whole part.":
        "Com dois operandos int a divisão trunca para zero: 9 / 4 guarda só a parte inteira.",
    "Which variable name is valid in C++?":
        "Que nome de variável é válido em C++?",
    "total2 is valid: C++ names may contain digits as long as they do not start with one.":
        "total2 é válido: os nomes em C++ podem conter dígitos desde que não comecem por um.",
    "cout prints the pieces in order: first the number, then the text.":
        "O cout imprime as peças por ordem: primeiro o número, depois o texto.",
    "cout prints the pieces in order: the text, then each number.":
        "O cout imprime as peças por ordem: o texto e depois cada número.",
    "With nothing before it, std::endl alone writes an empty line.":
        "Sem nada antes, o std::endl sozinho escreve uma linha vazia.",
    "Prints an empty line": "Imprime uma linha vazia",
    "Nothing": "Nada",
    "Which type holds the text \"42\"?": "Que tipo guarda o texto \"42\"?",
    "Text is held by std::string; char holds a single character.":
        "O texto é guardado em std::string; o char guarda um único caractere.",
    "How do you declare an integer variable with the value 5?":
        "Como declaras uma variável inteira com o valor 5?",
    "int x = 5; declares an int named x and gives it the value 5.":
        "int x = 5; declara um int chamado x e dá-lhe o valor 5.",
    "What does \"a\" + \"b\" mean for string literals?":
        "O que significa \"a\" + \"b\" para literais de string?",
    "It gives \"a b\"": "Dá \"a b\": o + junta os dois literais.",
    "Which header declares std::string?": "Que cabeçalho declara o std::string?",
    "std::string is declared in <string>; <cstring> holds the old C functions like strlen.":
        "O std::string é declarado em <string>; <cstring> tem as funções antigas de C como strlen.",
    "What is the correct signature of the entry point?":
        "Qual é a assinatura correta do ponto de entrada?",
    "int main() is the standard signature; it returns an int status code.":
        "int main() é a assinatura padrão; devolve um código de estado int.",

    # ---- C# ----
    "Which method prints text to the console in C#?":
        "Que método imprime texto na consola em C#?",
    "Console.WriteLine() is the C# way to write a line. System.out.println() is Java, print() is Python.":
        "Console.WriteLine() é a forma de escrever uma linha em C#. System.out.println() é Java, print() é Python.",
    "What does Console.ReadLine() give you?":
        "O que te dá o Console.ReadLine()?",
    "A random number": "Um número aleatório",
    "Nothing at all": "Absolutamente nada",
    "A line of text typed by the user": "Uma linha de texto escrita pelo utilizador",
    "True or false": "Verdadeiro ou falso",
    "Console.ReadLine() waits for the user to type a line and returns it as a string (text).":
        "O Console.ReadLine() espera que o utilizador escreva uma linha e devolve-a como string (texto).",
    "Which method prints text with a new line in C#?":
        "Que método imprime texto com mudança de linha em C#?",
    "Console.Write": "Console.Write",
    "Console.WriteLine writes the text and moves to a new line afterwards.":
        "O Console.WriteLine escreve o texto e passa para uma nova linha no fim.",
    "What does Console.Write(\"hi\") do differently from WriteLine?":
        "O que faz o Console.Write(\"hi\") de diferente do WriteLine?",
    "It does not add a new line": "Não acrescenta uma nova linha",
    "It adds two new lines": "Acrescenta duas novas linhas",
    "Write writes without a new line; WriteLine adds the new line at the end.":
        "O Write escreve sem mudança de linha; o WriteLine acrescenta a nova linha no fim.",
    "What does Console.ReadLine() return?":
        "O que devolve o Console.ReadLine()?",
    "The line the user typed": "A linha que o utilizador escreveu",
    "ReadLine returns the whole line the user typed, without the line break.":
        "O ReadLine devolve a linha inteira que o utilizador escreveu, sem a quebra de linha.",
    "Which method converts text into an int?":
        "Que método converte texto num int?",
    "int.ToString": "int.ToString",
    "int.Parse converts text like \"42\" into the int 42.":
        "O int.Parse converte texto como \"42\" no int 42.",
    "Which operator joins strings in C#?":
        "Que operador junta strings em C#?",
    "+ joins the two strings end to end in C#.":
        "O + junta as duas strings ponta a ponta em C#.",
    "What does \"${2 + 1} items\" print?":
        "O que imprime \"${2 + 1} items\"?",
    "The placeholder is evaluated, so 2 + 1 becomes 3.":
        "O marcador é avaliado, por isso 2 + 1 dá 3.",
    "String concatenation joins the texts end to end: Hello, Anna.":
        "A concatenação de strings junta os textos ponta a ponta: Hello, Anna.",
    "String concatenation joins the texts end to end: Hello, Bruno.":
        "A concatenação de strings junta os textos ponta a ponta: Hello, Bruno.",
    "It evaluates the addition first and prints 5.":
        "Avalia primeiro a adição e imprime 5.",
    "It evaluates the subtraction first and prints 6.":
        "Avalia primeiro a subtração e imprime 6.",
    "It evaluates the multiplication first and prints 42.":
        "Avalia primeiro a multiplicação e imprime 42.",
    "What is the value of \"hi\" + 5 in C#?":
        "Qual é o valor de \"hi\" + 5 em C#?",
    "A number joined to text becomes text, so the result is the concatenation.":
        "Um número junto a texto torna-se texto, por isso o resultado é a concatenação.",
    "Do simple statements in C# need a semicolon?":
        "As instruções simples em C# precisam de ponto e vírgula?",
    "No": "Não",
    "Yes": "Sim",
    "Yes - a simple statement ends with a semicolon.":
        "Sim — uma instrução simples termina com ponto e vírgula.",
    "Which of these starts a single-line comment in C#?":
        "Qual destes inicia um comentário de uma linha em C#?",
    "Which usings give you Console and List?":
        "Que usings te dão o Console e a List?",
    "Code that runs without an explicit Main method":
        "Código que corre sem um método Main explícito",
    "Console comes from System and List comes from System.Collections.Generic.":
        "O Console vem de System e a List de System.Collections.Generic.",
    "What are top-level statements?":
        "O que são instruções de topo (top-level statements)?",
    "Comments at the top of the file": "Comentários no topo do ficheiro",
    "Top-level statements let you write code at the file root, without an explicit Main method.":
        "As instruções de topo deixam-te escrever código na raiz do ficheiro, sem um método Main explícito.",
    "What is the value of \"cat\"[0] in C#?":
        "Qual é o valor de \"cat\"[0] em C#?",
    "Strings are zero-indexed, so index 0 of \"cat\" is its character number 1 ('c').":
        "As strings começam no índice 0, por isso o índice 0 de \"cat\" é o primeiro caractere ('c').",
    "What is the value of \"cat\".Length?":
        "Qual é o valor de \"cat\".Length?",
    "It counts the characters in \"cat\", which has 3 characters.":
        "Conta os caracteres de \"cat\", que tem 3 caracteres.",
    "Which variable name is valid in C#?":
        "Que nome de variável é válido em C#?",
    "total2 is valid: names may contain digits as long as they do not start with one.":
        "total2 é válido: os nomes podem conter dígitos desde que não comecem por um.",
    "Addition runs first (left to right), then the resulting number is joined to the text: 5!.":
        "A adição corre primeiro (da esquerda para a direita) e o número resultante junta-se ao texto: 5!.",
    "Left to right, the numbers become text and are joined: 23.":
        "Da esquerda para a direita, os números tornam-se texto e juntam-se: 23.",
    "What does Console.WriteLine() with no arguments print?":
        "O que imprime o Console.WriteLine() sem argumentos?",
    "An empty line": "Uma linha vazia",
    "WriteLine() with no arguments writes only the line break: an empty line.":
        "O WriteLine() sem argumentos escreve só a quebra de linha: uma linha vazia.",
    "Text is stored as a string; char holds a single character.":
        "O texto é guardado numa string; o char guarda um único caractere.",

    # ---- Java ----
    "Which statement prints a line in Java?":
        "Que instrução imprime uma linha em Java?",
    "System.out.println() writes a line to the console. print() is Python, echo() is PHP and console.log() is JavaScript.":
        "O System.out.println() escreve uma linha na consola. print() é Python, echo() é PHP e console.log() é JavaScript.",
    "What must every Java application have?":
        "O que tem de ter todas as aplicações Java?",
    "An import statement": "Uma instrução import",
    "A Scanner": "Um Scanner",
    "A main method": "Um método main",
    "A package declaration": "Uma declaração de pacote",
    "public static void main(String[] args) is the entry point: execution starts there. Imports, scanners and packages are useful but optional.":
        "public static void main(String[] args) é o ponto de entrada: a execução começa aí. Imports, scanners e pacotes são úteis mas opcionais.",
    "Which statement prints text followed by a new line in Java?":
        "Que instrução imprime texto seguido de uma nova linha em Java?",
    "System.out.println prints the text and moves to a new line afterwards.":
        "O System.out.println imprime o texto e passa para uma nova linha no fim.",
    "What does System.out.print(\"hi\") do differently from println?":
        "O que faz o System.out.print(\"hi\") de diferente do println?",
    "print writes without a new line; println adds the new line at the end.":
        "O print escreve sem mudança de linha; o println acrescenta a nova linha no fim.",
    "Which character ends a simple statement in Java?":
        "Que caractere termina uma instrução simples em Java?",
    "Which of these starts a single-line comment in Java?":
        "Qual destes inicia um comentário de uma linha em Java?",
    "// starts a single-line comment in Java; everything after it on that line is ignored.":
        "// inicia um comentário de uma linha em Java; tudo o que vem depois na linha é ignorado.",
    "What is the entry point of every Java application?":
        "Qual é o ponto de entrada de todas as aplicações Java?",
    "public static void print()": "public static void print()",
    "Compiles .java files into bytecode": "Compila ficheiros .java em bytecode",
    "The JVM looks for public static void main(String[] args) as the entry point.":
        "A JVM procura public static void main(String[] args) como ponto de entrada.",
    "What does the javac tool do?": "O que faz a ferramenta javac?",
    "Runs the program": "Corre o programa",
    "javac compiles .java source files into JVM bytecode (.class files).":
        "O javac compila ficheiros fonte .java em bytecode da JVM (ficheiros .class).",
    "String concatenation joins the texts end to end: Hi Bob.":
        "A concatenação de strings junta os textos ponta a ponta: Hi Bob.",
    "The literal \"x = \" is written first, then the value of x, which is 5.":
        "O literal \"x = \" é escrito primeiro e depois o valor de x, que é 5.",
    "The literal \"x = \" is written first, then the value of x, which is 7.":
        "O literal \"x = \" é escrito primeiro e depois o valor de x, que é 7.",
    "The literal \"x = \" is written first, then the value of x, which is 2.":
        "O literal \"x = \" é escrito primeiro e depois o valor de x, que é 2.",
    "The number 5 is converted to text and appended to the right of \"hi\".":
        "O número 5 é convertido em texto e acrescentado à direita de \"hi\".",
    "What must a public class in a file named Main.java be called?":
        "Como tem de se chamar uma classe public num ficheiro chamado Main.java?",
    "A public class must live in a file named after it, so in Main.java it must be Main.":
        "Uma classe public tem de viver num ficheiro com o seu nome, por isso em Main.java tem de ser Main.",
    "Which import do you need to use Scanner?":
        "Que import precisas para usar o Scanner?",
    "Scanner lives in the java.util package, so java.util.Scanner is the import.":
        "O Scanner vive no pacote java.util, por isso o import é java.util.Scanner.",
    "What does sc.nextInt() read?": "O que lê o sc.nextInt()?",
    "The next integer": "O próximo inteiro",
    "A whole line of text": "Uma linha inteira de texto",
    "nextInt() reads the next integer token, skipping whitespace before it.":
        "O nextInt() lê o próximo token inteiro, ignorando os espaços antes.",
    "With two int operands the division truncates towards zero: 7 / 2 stores only the whole part.":
        "Com dois operandos int a divisão trunca para zero: 7 / 2 guarda só a parte inteira.",
    "charAt reads the character at the zero-based position given as its argument.":
        "O charAt lê o caractere na posição indicada como argumento, contando a partir de zero.",
    "What does the escape sequence \"\" do inside a Java string?":
        "O que faz a sequência de escape \"\" dentro de uma string Java?",
    "Starts a comment": "Inicia um comentário",
    "Ends the string": "Termina a string",
    "\\\" ends the string literal; it does not print a backslash.":
        "\\\" termina o literal de string; não imprime uma barra invertida.",
    "Which of these is a valid variable name in Java?":
        "Qual destes é um nome de variável válido em Java?",
    "The literal \"x = \" is written first, then the number 6.":
        "O literal \"x = \" é escrito primeiro e depois o número 6.",

    # ---- Python ----
    "Which Python function writes text to the screen?":
        "Que função de Python escreve texto no ecrã?",
    "print() is Python's built-in output function. printf() belongs to C, echo() to PHP, and System.out.println() to Java.":
        "print() é a função de saída incluída no Python. printf() pertence a C, echo() a PHP e System.out.println() a Java.",
    "What does input() do?": "O que faz o input()?",
    "Sends data to the internet": "Envia dados para a internet",
    "Prints text to the screen": "Imprime texto no ecrã",
    "Reads a line of text typed by the user":
        "Lê uma linha de texto escrita pelo utilizador",
    "Ends the program": "Termina o programa",
    "input() reads from standard input - the text the user typed - and returns it as a string (text).":
        "O input() lê da entrada padrão — o texto que o utilizador escreveu — e devolve-o como string (texto).",
    "The variable name holds \"Anna\", so the three pieces join into Hello, Anna!":
        "A variável name guarda \"Anna\", por isso as três peças juntam-se em Hello, Anna!",
    "The variable name holds \"Bruno\", so the three pieces join into Hello, Bruno!":
        "A variável name guarda \"Bruno\", por isso as três peças juntam-se em Hello, Bruno!",
    "The variable name holds \"Carla\", so the greeting is Hello, Carla!":
        "A variável name guarda \"Carla\", por isso a saudação é Hello, Carla!",
    "The variable name holds \"Diego\", so the greeting is Hello, Diego!":
        "A variável name guarda \"Diego\", por isso a saudação é Hello, Diego!",
    "The variable name holds \"Elena\", so the greeting is Hello, Elena!":
        "A variável name guarda \"Elena\", por isso a saudação é Hello, Elena!",
    "It evaluates 2 + 3, which is 5, and the print statement writes 5.":
        "Avalia 2 + 3, que é 5, e a instrução print escreve 5.",
    "It evaluates 10 - 4, which is 6, and the print statement writes 6.":
        "Avalia 10 - 4, que é 6, e a instrução print escreve 6.",
    "It evaluates 6 * 7, which is 42, and the print statement writes 42.":
        "Avalia 6 * 7, que é 42, e a instrução print escreve 42.",
    "It evaluates 8 / 2, which is 4, and the print statement writes 4.":
        "Avalia 8 / 2, que é 4, e a instrução print escreve 4.",
    "It evaluates 2 * 0, which is 0, and the print statement writes 0.":
        "Avalia 2 * 0, que é 0, e a instrução print escreve 0.",
    "It evaluates 9 + 3, which is 12, and the print statement writes 12.":
        "Avalia 9 + 3, que é 12, e a instrução print escreve 12.",
    "It evaluates 5 * 5, which is 25, and the print statement writes 25.":
        "Avalia 5 * 5, que é 25, e a instrução print escreve 25.",
    "What happens when Python divides by zero, as in 7 / 0?":
        "O que acontece quando o Python divide por zero, como em 7 / 0?",
    "a new line": "uma nova linha",
    "A ValueError": "Um ValueError",
    "ZeroDivisionError": "ZeroDivisionError",
    "Dividing by zero raises ZeroDivisionError in Python - there is no result.":
        "Dividir por zero levanta ZeroDivisionError em Python — não há resultado.",
    "Which symbol starts a single-line comment in Python?":
        "Que símbolo inicia um comentário de uma linha em Python?",
    "# starts a comment: everything from the # to the end of the line is ignored.":
        "# inicia um comentário: tudo do # até ao fim da linha é ignorado.",
    "a space": "um espaço",
    "a double quote": "uma aspa dupla",
    "a backslash": "uma barra invertida",
    "\\n is the escape sequence for a new line.":
        "\\n é a sequência de escape para uma nova linha.",
    "a tab": "uma tabulação",
    "\\t is the escape sequence for a tab.":
        "\\t é a sequência de escape para uma tabulação.",
    "two backslashes": "duas barras invertidas",
    "a single backslash": "uma única barra invertida",
    "\\\\ is the escape sequence for a single backslash.":
        "\\\\ é a sequência de escape para uma única barra invertida.",
    "a double quote (\"": "uma aspa dupla (\"",
    "Backslash escapes the quote: it inserts a double-quote character instead of ending the string.":
        "A barra invertida escapa a aspa: insere um caractere de aspa dupla em vez de terminar a string.",
    "A user types 42 when your program calls input(). What have you stored in the variable?":
        "O utilizador escreve 42 quando o teu programa chama input(). O que ficou guardado na variável?",
    "An int": "Um int",
    "Text (a str)": "Texto (uma str)",
    "A float": "Um float",
    "A bool": "Um bool",
    "input() always returns text, no matter what the user typed: 42 is stored as the string \"42\".":
        "O input() devolve sempre texto, independentemente do que o utilizador escreveu: 42 fica guardado como a string \"42\".",
    "Which of these is NOT a valid variable name in Python?":
        "Qual destes NÃO é um nome de variável válido em Python?",
    "A name cannot start with a digit, so 2cool is invalid; the others are fine.":
        "Um nome não pode começar por um dígito, por isso 2cool é inválido; os outros são válidos.",
    "By default, what does print() put at the end of the text?":
        "Por omissão, o que é que o print() põe no fim do texto?",
    "A space": "Um espaço",
    "A tab": "Uma tabulação",
    "A new line": "Uma nova linha",
    "print() ends with a new line by default, so the next output starts on a fresh line.":
        "O print() termina com uma nova linha por omissão, por isso a saída seguinte começa numa linha nova.",
    "len() counts the characters in a string: \"hello\" has 5 characters.":
        "O len() conta os caracteres de uma string: \"hello\" tem 5 caracteres.",
    "len() counts the characters in a string: \"abc\" has 3 characters.":
        "O len() conta os caracteres de uma string: \"abc\" tem 3 caracteres.",
    "len() counts the characters in a string: \"\" has 0 characters.":
        "O len() conta os caracteres de uma string: \"\" tem 0 caracteres.",
    "len() counts the characters in a string: \"python\" has 6 characters.":
        "O len() conta os caracteres de uma string: \"python\" tem 6 caracteres.",
    "Are single quotes and double quotes equivalent for Python strings?":
        "As aspas simples e as aspas duplas são equivalentes nas strings de Python?",
    "Yes, they mean exactly the same": "Sim, significam exatamente o mesmo",
    "No, only double quotes are allowed": "Não, só são permitidas aspas duplas",
    "A TypeError, because you cannot join text and a number":
        "Um TypeError, porque não podes juntar texto e um número",
    "No, only single quotes are allowed": "Não, só são permitidas aspas simples",
    "Both quote styles create exactly the same string in Python; pick whichever you like.":
        "Os dois estilos de aspas criam exatamente a mesma string em Python; escolhe o que preferires.",
    "What does print(f\"{2 + 1} items\") print?":
        "O que imprime print(f\"{2 + 1} items\")?",
    "The f-string evaluates the expression inside the braces, so 2 + 1 becomes 3.":
        "A f-string avalia a expressão dentro das chaves, por isso 2 + 1 dá 3.",
    "What happens when you run print(\"Age: \" + 21)?":
        "O que acontece quando corres print(\"Age: \" + 21)?",
    "It prints Age: 21": "Imprime Age: 21",
    "It prints Age: 21.0": "Imprime Age: 21.0",
    "In Python, + cannot join text and a number, so this raises a TypeError.":
        "Em Python, o + não junta texto e um número, por isso isto levanta um TypeError.",

    # ---- Rust ----
    "Which macro writes a line of text to the screen in Rust?":
        "Que macro escreve uma linha de texto no ecrã em Rust?",
    "println! is a built-in macro that writes to stdout and appends a newline; Rust has no print function.":
        "O println! é uma macro incluída que escreve no stdout e acrescenta uma nova linha; o Rust não tem função print.",
    "How does print! differ from println!?":
        "Em que difere o print! do println!?",
    "It writes to stderr": "Escreve para o stderr",
    "It only accepts numbers": "Só aceita números",
    "It does not append a newline": "Não acrescenta uma nova linha",
    "It returns a String": "Devolve uma String",
    "print! writes the formatted text as-is, while println! adds a trailing newline.":
        "O print! escreve o texto formatado tal como está, enquanto o println! acrescenta uma nova linha no fim.",
    "Which punctuation normally ends a Rust statement?":
        "Que pontuação termina normalmente uma instrução em Rust?",
    "A period": "Um ponto final",
    "A colon": "Dois pontos",
    "A semicolon": "Um ponto e vírgula",
    "A semicolon separates statements; omitting it at the end of a block can make the block yield a value.":
        "Um ponto e vírgula separa instruções; omiti-lo no fim de um bloco pode fazer o bloco devolver um valor.",
    "What is the entry point of a Rust binary?":
        "Qual é o ponto de entrada de um binário Rust?",
    "The Rust compiler looks for a function named main with no arguments as the program entry point.":
        "O compilador de Rust procura uma função chamada main sem argumentos como ponto de entrada do programa.",
    "What is the type of the literal \"Hello\"?":
        "Qual é o tipo do literal \"Hello\"?",
    "A string literal is a borrowed string slice (&str); String is the growable owned version.":
        "Um literal de string é uma fatia de string emprestada (&str); String é a versão própria e expansível.",
    "Which placeholder inserts a value into a println! format string?":
        "Que marcador insere um valor numa string de formatação do println!?",
    "A pair of braces is the display placeholder; named arguments use {name} and debug uses {:?}.":
        "Um par de chavetas é o marcador de apresentação; os argumentos nomeados usam {name} e o debug usa {:?}.",
    "Which line prints two values separated by a space?":
        "Que linha imprime dois valores separados por um espaço?",
    "The format string supplies two placeholders and the following arguments fill them in order.":
        "A string de formatação fornece dois marcadores e os argumentos seguintes preenchem-nos por ordem.",
    "What does format! produce?": "O que produz o format!?",
    "An owned String": "Uma String própria",
    "A &str slice": "Uma fatia &str",
    "A printed line": "Uma linha impressa",
    "A Result value": "Um valor Result",
    "format! uses the same syntax as println! but returns the formatted text as a String instead of printing it.":
        "O format! usa a mesma sintaxe do println!, mas devolve o texto formatado como String em vez de o imprimir.",
    "Which escape sequence inserts a newline inside a string literal?":
        "Que sequência de escape insere uma nova linha dentro de um literal de string?",
    "The backslash-n escape becomes a line feed in the resulting string.":
        "A sequência barra invertida + n torna-se uma mudança de linha na string resultante.",
    "How do you print a literal opening brace with println!?":
        "Como imprimes uma chaveta de abertura literal com o println!?",
    "Braces are special in format strings, so a literal brace is doubled: {{ for { and }} for }.":
        "As chavetas são especiais nas strings de formatação, por isso uma chaveta literal é duplicada: {{ para { e }} para }.",
    "What is a raw string literal in Rust?":
        "O que é um literal de string raw em Rust?",
    "Raw strings do not process escape sequences, which is handy for paths and regular expressions.":
        "As strings raw não processam sequências de escape, o que dá jeito para caminhos e expressões regulares.",
    "Which macro writes a diagnostic to standard error?":
        "Que macro escreve um diagnóstico no erro padrão?",
    "eprintln! formats and prints to stderr, keeping diagnostic output separate from program output.":
        "O eprintln! formata e imprime no stderr, mantendo a saída de diagnóstico separada da saída do programa.",
    "How do you read a line of text from standard input?":
        "Como lês uma linha de texto da entrada padrão?",
    "read_line appends bytes to a mutable String buffer and returns how many bytes were read.":
        "O read_line acrescenta bytes a um buffer String mutável e devolve quantos bytes foram lidos.",
    "What does read_line return?": "O que devolve o read_line?",
    "The line itself": "A própria linha",
    "A boolean": "Um booleano",
    "A Result containing the byte count": "Um Result com o número de bytes",
    "The number of characters": "O número de caracteres",
    "The Result must be handled (for example with .unwrap()); on success it contains the number of bytes appended.":
        "O Result tem de ser tratado (por exemplo com .unwrap()); quando corre bem contém o número de bytes acrescentados.",
    "Why is .trim() commonly called on input?":
        "Porque é que se chama .trim() à entrada com frequência?",
    "To uppercase the text": "Para pôr o texto em maiúsculas",
    "To split into words": "Para dividir em palavras",
    "To validate the encoding": "Para validar a codificação",
    "To remove the trailing newline": "Para remover a mudança de linha final",
    "read_line keeps the newline character, so trim removes it before comparing or parsing.":
        "O read_line mantém o caractere de nova linha, por isso o trim remove-o antes de comparar ou converter.",
    "What does {:?} request in a format string?":
        "O que pede o {:?} numa string de formatação?",
    "Debug formatting": "Formatação de debug",
    "Decimal formatting": "Formatação decimal",
    "A quoted string": "Uma string entre aspas",
    "A hexadecimal dump": "Um despejo hexadecimal",
    "The Debug trait supplies a developer-friendly representation; Display is requested by plain {}.":
        "O trait Debug fornece uma representação para o programador; o Display é pedido com {}.",
    "Which trait must a type implement to be printed with {:?}?":
        "Que trait tem um tipo de implementar para ser impresso com {:?}?",
    "The {:?} formatter calls the Debug trait implementation, often derived with #[derive(Debug)].":
        "O formatador {:?} chama a implementação do trait Debug, muitas vezes derivada com #[derive(Debug)].",
    "Which syntax starts a line comment?":
        "Que sintaxe inicia um comentário de linha?",
    "Rust uses // for line comments and /* ... */ for block comments that can nest.":
        "O Rust usa // para comentários de linha e /* ... */ para comentários de bloco que podem aninhar.",
    "Is println! a function or a macro?":
        "O println! é uma função ou uma macro?",
    "A function": "Uma função",
    "A method": "Um método",
    "A keyword": "Uma palavra-chave",
    "A macro": "Uma macro",
    "The exclamation mark marks a macro invocation; macros are expanded by the compiler before type checking.":
        "O ponto de exclamação marca uma invocação de macro; as macros são expandidas pelo compilador antes da verificação de tipos.",
    "Which command compiles a single .rs file into an executable?":
        "Que comando compila um único ficheiro .rs num executável?",
    "rustc is the Rust compiler; cargo is the package manager that drives rustc for projects.":
        "O rustc é o compilador de Rust; o cargo é o gestor de pacotes que conduz o rustc nos projetos.",
    "Which command builds and runs a Cargo project?":
        "Que comando compila e corre um projeto Cargo?",
    "cargo run compiles the current package (if needed) and then executes the resulting binary.":
        "O cargo run compila o pacote atual (se for preciso) e depois executa o binário resultante.",
    "Which file describes a Cargo project and its dependencies?":
        "Que ficheiro descreve um projeto Cargo e as suas dependências?",
    "Cargo.toml holds package metadata and dependencies; Cargo.lock pins exact resolved versions.":
        "O Cargo.toml guarda os metadados e as dependências do pacote; o Cargo.lock fixa as versões resolvidas.",
    "What does panic! do?": "O que faz o panic!?",
    "Returns an error value": "Devolve um valor de erro",
    "Skips the next statement": "Salta a instrução seguinte",
    "Prints a warning and continues": "Imprime um aviso e continua",
    "Terminates the current thread with an error":
        "Termina a thread atual com um erro",
    "panic! starts unwinding (or aborts, depending on configuration), so it is not a recoverable error value.":
        "O panic! inicia o desenrolar da pilha (ou aborta, conforme a configuração), por isso não é um valor de erro recuperável.",
    "What does the let keyword do?": "O que faz a palavra-chave let?",
    "Binds a value to a name": "Liga um valor a um nome",
    "Declares a constant": "Declara uma constante",
    "Starts a loop": "Inicia um ciclo",
    "Imports a module": "Importa um módulo",
    "let introduces a new binding, which is immutable by default.":
        "O let introduz uma nova ligação, que é imutável por omissão.",
    "Can a Rust string literal contain non-ASCII characters?":
        "Um literal de string em Rust pode conter caracteres não-ASCII?",
    "No, only ASCII": "Não, só ASCII",
    "Yes, source files and strings are UTF-8":
        "Sim, os ficheiros fonte e as strings são UTF-8",
    "Only inside raw strings": "Só dentro de strings raw",
    "Only with a special crate": "Só com uma crate especial",
    "Rust source is UTF-8 and string slices are UTF-8 encoded text.":
        "O código Rust é UTF-8 e as fatias de string são texto codificado em UTF-8.",
    "Which placeholder prints a named argument?":
        "Que marcador imprime um argumento nomeado?",
    "println!(\"{name}\", name = value) fills the named placeholder from the matching argument.":
        "println!(\"{name}\", name = value) preenche o marcador nomeado com o argumento correspondente.",
    "What is stdout?": "O que é o stdout?",
    "A file containing errors": "Um ficheiro com erros",
    "The compiler log": "O registo do compilador",
    "The input buffer": "O buffer de entrada",
    "The standard output stream": "O fluxo de saída padrão",
    "stdout is the stream a program uses for normal output; stderr is reserved for diagnostics.":
        "O stdout é o fluxo que um programa usa para a saída normal; o stderr está reservado para diagnósticos.",
    "Which macro is the debug counterpart of println!?":
        "Que macro é a contrapartida de depuração do println!?",
    "dbg! prints to stderr with the file and line number and returns the value, which is useful while debugging.":
        "O dbg! imprime no stderr com o ficheiro e o número da linha e devolve o valor, o que é útil a depurar.",
    "What happens if a format string has more placeholders than arguments?":
        "O que acontece se a string de formatação tiver mais marcadores do que argumentos?",
    "Empty text is printed": "Imprime-se texto vazio",
    "Compilation fails": "A compilação falha",
    "The last argument is repeated": "O último argumento é repetido",
    "A warning is printed at runtime": "Aparece um aviso em execução",
    "Format strings are checked at compile time, so a mismatch is reported before the program runs.":
        "As strings de formatação são verificadas em tempo de compilação, por isso a incoerência é reportada antes de o programa correr.",
    "Which line prints the value of a variable named answer?":
        "Que linha imprime o valor de uma variável chamada answer?",
    "println! needs a literal format string; the variable is supplied as an argument.":
        "O println! precisa de uma string de formatação literal; a variável é fornecida como argumento.",

    # ---- nivel 1: enunciados de uma linha com codigo ----
    "Print exactly these two lines:": "Imprime exatamente estas duas linhas:",
    "It is impossible": "É impossível",
    "std::cout is the output stream; data flows out with <<.":
        "O std::cout é o fluxo de saída; os dados saem com <<.",
    "What does std::cout << 2 + 3 print?": "O que imprime std::cout << 2 + 3?",
    "What does std::cout << 10 - 4 print?": "O que imprime std::cout << 10 - 4?",
    "What does std::cout << 6 * 7 print?": "O que imprime std::cout << 6 * 7?",
    "What does std::cout << \"x = \" << 3 print?":
        "O que imprime std::cout << \"x = \" << 3?",
    "What does std::cout << 2 + 3 << \"!\" print?":
        "O que imprime std::cout << 2 + 3 << \"!\"?",
    "What does std::cout << \"\" << 2 << 3 print?":
        "O que imprime std::cout << \"\" << 2 << 3?",
    "What does std::cout << std::endl; with nothing before it do?":
        "O que faz std::cout << std::endl; sem nada antes?",
    "What does Console.WriteLine(2 + 3) print?":
        "O que imprime Console.WriteLine(2 + 3)?",
    "What does Console.WriteLine(10 - 4) print?":
        "O que imprime Console.WriteLine(10 - 4)?",
    "What does Console.WriteLine(6 * 7) print?":
        "O que imprime Console.WriteLine(6 * 7)?",
    "What does Console.WriteLine(2 + 3 + \"!\") print?":
        "O que imprime Console.WriteLine(2 + 3 + \"!\")?",
    "What does Console.WriteLine(\"\" + 2 + 3) print?":
        "O que imprime Console.WriteLine(\"\" + 2 + 3)?",
    "What does System.out.println(2 + 3) print?":
        "O que imprime System.out.println(2 + 3)?",
    "What does System.out.println(10 - 4) print?":
        "O que imprime System.out.println(10 - 4)?",
    "What does System.out.println(6 * 7) print?":
        "O que imprime System.out.println(6 * 7)?",
    "What is the value of \"hi\" + 5 in Java?":
        "Qual é o valor de \"hi\" + 5 em Java?",
    "What is the value of \"cat\".charAt(0)?":
        "Qual é o valor de \"cat\".charAt(0)?",
    "What is the value of \"cat\".length()?":
        "Qual é o valor de \"cat\".length()?",
    "What does print(2 + 3) print?": "O que imprime print(2 + 3)?",
    "What does print(10 - 4) print?": "O que imprime print(10 - 4)?",
    "What does print(6 * 7) print?": "O que imprime print(6 * 7)?",
    "What does print(8 / 2) print?": "O que imprime print(8 / 2)?",
    "What does print(2 * 0) print?": "O que imprime print(2 * 0)?",
    "What does print(9 + 3) print?": "O que imprime print(9 + 3)?",
    "What does print(5 * 5) print?": "O que imprime print(5 * 5)?",
    "What does len(\"hello\") return?": "O que devolve len(\"hello\")?",
    "What does len(\"abc\") return?": "O que devolve len(\"abc\")?",
    "What does len(\"\") return?": "O que devolve len(\"\")?",
    "What does len(\"python\") return?": "O que devolve len(\"python\")?",
    "What does \"\"${2 + 1} items\"\" print?":
        "O que imprime \"\"${2 + 1} items\"\"?",
}
