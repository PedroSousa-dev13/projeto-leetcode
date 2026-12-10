"""Traducoes do nivel 2 (numeros, tipos e variaveis) nos cinco ficheiros de lingua.

Uma entrada por frase inglesa; o codigo fica igual.
"""

STRINGS = {
    # ---- nivel 2: meta ----
    "Numbers & Math": "Números e Matemática",
    "Read numbers and do arithmetic with them.":
        "Lê números e faz aritmética com eles.",
    "Variables & Types": "Variáveis e Tipos",
    "Bind values, choose the right numeric type and understand ownership basics.":
        "Liga valores a nomes, escolhe o tipo numérico certo e compreende o essencial da posse.",

    # ---- C++ ----
    "Sum of Two Numbers": "Soma de Dois Números",
    "Read two whole numbers separated by a space on one line, then print their sum.":
        "Lê dois números inteiros separados por um espaço na mesma linha e imprime a soma.",
    "split() turns one line into pieces.": "O split() divide uma linha em partes.",
    "int(...) converts text into a whole number.":
        "O int(...) converte texto num número inteiro.",
    "Double It": "Duplica-o",
    "Read one integer and print twice its value.":
        "Lê um inteiro e imprime o dobro do seu valor.",
    "Multiplication uses the * operator.": "A multiplicação usa o operador *.",
    "Square It": "Eleva ao Quadrado",
    "Read one integer and print its square (the number times itself).":
        "Lê um inteiro e imprime o seu quadrado (o número vezes ele mesmo).",
    "n * n is the square of n.": "n * n é o quadrado de n.",
    "A negative times a negative is positive.": "Negativo vezes negativo dá positivo.",
    "Take the Difference": "Calcula a Diferença",
    "Read two integers on one line and print the first minus the second.":
        "Lê dois inteiros na mesma linha e imprime o primeiro menos o segundo.",
    "Subtraction uses the - operator, and the order matters.":
        "A subtração usa o operador - e a ordem importa.",
    "Which operator gives the remainder of an integer division?":
        "Que operador dá o resto de uma divisão inteira?",
    "% returns the remainder: 10 % 3 = 1. ** and ^ are not power/remainder operators in C++ (^ is bitwise XOR).":
        "O % devolve o resto: 10 % 3 = 1. Em C++, ** e ^ não são operadores de potência nem de resto (^ é XOR bit a bit).",
    "Which type should you use for a whole number?":
        "Que tipo deves usar para um número inteiro?",
    "int stores whole numbers like 42 or -7. double holds decimals, char a single character and bool true/false.":
        "O int guarda números inteiros como 42 ou -7. O double guarda decimais, o char um único caractere e o bool verdadeiro/falso.",
    "int stores whole numbers like 42; char holds a single character.":
        "O int guarda números inteiros como 42; o char guarda um único caractere.",
    "int is the type for whole numbers like 42; char holds a single character.":
        "O int é o tipo dos números inteiros como 42; o char guarda um único caractere.",
    "int stores whole numbers like 42; double stores values with a fractional part.":
        "O int guarda números inteiros como 42; o double guarda valores com parte fracionária.",

    # ---- valores de resto ----
    "What is the value of 13 % 5?": "Qual é o valor de 13 % 5?",
    "Evaluating 13 % 5 gives 3. % returns the remainder after division: 13 divided by 5 leaves 3.":
        "Calcular 13 % 5 dá 3. O % devolve o resto da divisão: 13 dividido por 5 deixa 3.",
    "What is the value of 17 % 2?": "Qual é o valor de 17 % 2?",
    "Evaluating 17 % 2 gives 1. % returns the remainder after division: 17 divided by 2 leaves 1.":
        "Calcular 17 % 2 dá 1. O % devolve o resto da divisão: 17 dividido por 2 deixa 1.",
    "What is the value of 20 % 3?": "Qual é o valor de 20 % 3?",
    "Evaluating 20 % 3 gives 2. % returns the remainder after division: 20 divided by 3 leaves 2.":
        "Calcular 20 % 3 dá 2. O % devolve o resto da divisão: 20 dividido por 3 deixa 2.",
    "What is the value of 9 % 2?": "Qual é o valor de 9 % 2?",
    "Evaluating 9 % 2 gives 1. % returns the remainder after division: 9 divided by 2 leaves 1.":
        "Calcular 9 % 2 dá 1. O % devolve o resto da divisão: 9 dividido por 2 deixa 1.",
    "What is the value of 10 % 4?": "Qual é o valor de 10 % 4?",
    "Evaluating 10 % 4 gives 2. % returns the remainder after division: 10 divided by 4 leaves 2.":
        "Calcular 10 % 4 dá 2. O % devolve o resto da divisão: 10 dividido por 4 deixa 2.",
    "What is the value of -7 % 3 in C++?": "Qual é o valor de -7 % 3 em C++?",
    "Evaluating -7 % 3 gives -1. % returns the remainder after division: -7 divided by 3 leaves -1.":
        "Calcular -7 % 3 dá -1. O % devolve o resto da divisão: -7 dividido por 3 deixa -1.",
    "What is the value of 23 % 3?": "Qual é o valor de 23 % 3?",
    "Evaluating 23 % 3 gives 2. % returns the remainder after division: 23 divided by 3 leaves 2.":
        "Calcular 23 % 3 dá 2. O % devolve o resto da divisão: 23 dividido por 3 deixa 2.",
    "What is the value of 30 % 4?": "Qual é o valor de 30 % 4?",
    "Evaluating 30 % 4 gives 2. % returns the remainder after division: 30 divided by 4 leaves 2.":
        "Calcular 30 % 4 dá 2. O % devolve o resto da divisão: 30 dividido por 4 deixa 2.",
    "What is the value of the expression 10 % 3?": "Qual é o valor da expressão 10 % 3?",
    "% returns the remainder: 10 divided by 3 leaves 1, so the expression is 1.":
        "O % devolve o resto: 10 dividido por 3 deixa 1, por isso a expressão vale 1.",
    "Which operator gives the remainder?": "Que operador dá o resto?",
    "% gives the remainder of an integer division.":
        "O % dá o resto de uma divisão inteira.",
    "% returns the remainder of a division, like 7 % 3 giving 1.":
        "O % devolve o resto de uma divisão, como 7 % 3 que dá 1.",
    "What is the result of 7 % 3 + 1?": "Qual é o resultado de 7 % 3 + 1?",
    "% binds tighter than +: first the remainder, then the addition.":
        "O % liga mais forte do que o +: primeiro o resto, depois a adição.",

    # ---- divisao inteira e floats ----
    "With two int operands the division truncates towards zero: 10 / 3 stores only the whole part.":
        "Com dois operandos int a divisão trunca para zero: 10 / 3 guarda só a parte inteira.",
    "What does 7 / 2 evaluate to with int operands?":
        "Quanto dá 7 / 2 com operandos int?",
    "With int operands, C++ integer division truncates: the fractional part is dropped.":
        "Com operandos int, a divisão inteira em C++ trunca: a parte fracionária é descartada.",
    "What is the type of 3 / 2.0?": "Qual é o tipo de 3 / 2.0?",
    "One operand is a double literal (2.0), so the division happens in floating point and gives a double.":
        "Um dos operandos é um literal double (2.0), por isso a divisão é feita em vírgula flutuante e dá um double.",
    "Because one operand is a double literal (2.0), the division runs in floating point and gives a double.":
        "Como um dos operandos é um literal double (2.0), a divisão é feita em vírgula flutuante e dá um double.",
    "How do you convert a double to an int in C++?":
        "Como convertes um double num int em C++?",
    "static_cast<int>(x) explicitly converts the double to an int, dropping the fractional part.":
        "O static_cast<int>(x) converte explicitamente o double num int e descarta a parte fracionária.",
    "(int)x is wrong": "(int)x está errado",
    "Subtracts one": "Subtrai um",
    "Adds one": "Soma um",
    "Multiplies by two": "Multiplica por dois",
    "What does std::abs(-7) return?": "O que devolve std::abs(-7)?",
    "std::abs returns the absolute value: the distance from zero.":
        "O std::abs devolve o valor absoluto: a distância até zero.",
    "After x = 5; x += 3, what is x?": "Depois de x = 5; x += 3, quanto vale x?",
    "+= adds the right side to x in place, so x becomes 8.":
        "O += soma o lado direito a x no próprio sítio, por isso x fica 8.",
    "After x = 10; x += 2, what is x?": "Depois de x = 10; x += 2, quanto vale x?",
    "+= adds the right side to x in place, so x becomes 12.":
        "O += soma o lado direito a x no próprio sítio, por isso x fica 12.",
    "What does ++ do?": "O que faz o ++?",
    "++ adds one to a variable.": "O ++ soma um a uma variável.",
    "What is 3.0 / 2?": "Quanto é 3.0 / 2?",
    "Dividing gives 1.5.": "A divisão dá 1.5.",
    "What is 5 + 2.5?": "Quanto é 5 + 2.5?",
    "Adding the two numbers gives 7.5.": "Somar os dois números dá 7.5.",
    "Which type stores whole numbers like 42?":
        "Que tipo guarda números inteiros como 42?",
    "What does 1.0f + 2 produce?": "O que produz 1.0f + 2?",
    "The f suffix makes the literal a float, so the whole expression is floating point.":
        "O sufixo f torna o literal um float, por isso a expressão inteira é de vírgula flutuante.",
    "What is sizeof(int) on most modern systems?":
        "Quanto é sizeof(int) na maioria dos sistemas modernos?",
    "int is 32 bits on modern systems, and 32 bits = 4 bytes.":
        "Nos sistemas modernos o int tem 32 bits, e 32 bits = 4 bytes.",
    "What does int x = 3.9; store?": "O que guarda int x = 3.9;?",
    "Assigning 3.9 to an int keeps only the whole part, so x stores 3.":
        "Atribuir 3.9 a um int guarda só a parte inteira, por isso x guarda 3.",
    "What is the value of 2 + 3 * 4?": "Qual é o valor de 2 + 3 * 4?",
    "Evaluating 2 + 3 * 4 gives 14. evaluating 2 + 3 * 4 gives 14.":
        "Calcular 2 + 3 * 4 dá 14: a multiplicação corre antes da adição.",
    "What is the value of (2 + 3) * 4?": "Qual é o valor de (2 + 3) * 4?",
    "Evaluating (2 + 3) * 4 gives 20: the parentheses run first, so the addition happens before the multiplication.":
        "Calcular (2 + 3) * 4 dá 20: os parênteses correm primeiro, por isso a adição acontece antes da multiplicação.",
    "What is the value of 2 + 3 + 4?": "Qual é o valor de 2 + 3 + 4?",
    "Evaluating 2 + 3 + 4 gives 9. evaluating 2 + 3 + 4 gives 9.":
        "Calcular 2 + 3 + 4 dá 9: a adição corre da esquerda para a direita.",
    "What is the value of 10 + 2 - 3?": "Qual é o valor de 10 + 2 - 3?",
    "Evaluating 10 + 2 - 3 gives 9. evaluating 10 + 2 - 3 gives 9.":
        "Calcular 10 + 2 - 3 dá 9: a adição corre primeiro, depois a subtração.",
    "Addition and subtraction are evaluated left to right: 10 + 2 = 12, then 12 - 3 = 9.":
        "A adição e a subtração avaliam-se da esquerda para a direita: 10 + 2 = 12 e depois 12 - 3 = 9.",
    "What is the value of 12 + 4 + 3?": "Qual é o valor de 12 + 4 + 3?",
    "Evaluating 12 + 4 + 3 gives 19. evaluating 12 + 4 + 3 gives 19.":
        "Calcular 12 + 4 + 3 dá 19: soma-se da esquerda para a direita.",

    # ---- C# ----
    "Which method converts text into an integer?":
        "Que método converte texto num inteiro?",
    "int.Parse() reads text like \"42\" and returns the number 42. int.ToString() does the opposite for numbers you already have.":
        "O int.Parse() lê texto como \"42\" e devolve o número 42. O int.ToString() faz o contrário para números que já tens.",
    "How do you convert a double to an int in C#?":
        "Como convertes um double num int em C#?",
    "(int) value casts the double to an int, dropping the fractional part.":
        "(int) value converte o double num int e descarta a parte fracionária.",
    "What does Math.Max(3, 9) return?": "O que devolve Math.Max(3, 9)?",
    "Math.Max compares the two arguments and returns the larger one.":
        "O Math.Max compara os dois argumentos e devolve o maior.",
    "What does Math.Abs(-7) return?": "O que devolve Math.Abs(-7)?",
    "Math.Abs returns the absolute value: the distance from zero.":
        "O Math.Abs devolve o valor absoluto: a distância até zero.",
    "What does int.Parse(\"42\") return?": "O que devolve int.Parse(\"42\")?",
    "int.Parse reads the digits of the text and builds the matching int.":
        "O int.Parse lê os dígitos do texto e constrói o int correspondente.",
    "What is the result of -7 % 3 in C#?": "Qual é o resultado de -7 % 3 em C#?",
    "% returns the remainder; with a negative dividend the result is negative.":
        "O % devolve o resto; com um dividendo negativo o resultado é negativo.",
    "What is the value of 7 / 2?": "Qual é o valor de 7 / 2?",
    "Evaluating 7 / 2 gives 3. / between two integers truncates towards zero, so 7 / 2 = 3.":
        "Calcular 7 / 2 dá 3. A divisão entre dois inteiros trunca para zero, por isso 7 / 2 = 3.",
    "What does int.MaxValue allow?": "O que permite o int.MaxValue?",
    "int.MaxValue is the largest value a C# int can hold: 2147483647.":
        "O int.MaxValue é o maior valor que um int de C# pode guardar: 2147483647.",
    "What is the default value of an int field?":
        "Qual é o valor por omissão de um campo int?",
    "It must be assigned": "Tem de ser atribuído",
    "What does Convert.ToInt32(\"42\") return?":
        "O que devolve Convert.ToInt32(\"42\")?",
    "Convert.ToInt32 reads the digits of the text and builds the matching int.":
        "O Convert.ToInt32 lê os dígitos do texto e constrói o int correspondente.",
    "What is the result of 3.0 / 2?": "Qual é o resultado de 3.0 / 2?",
    "One operand is a floating-point value, so the division is computed in floating point: 1.5.":
        "Um operando é de vírgula flutuante, por isso a divisão é feita em vírgula flutuante: 1.5.",
    "Which operator returns the remainder of a division?":
        "Que operador devolve o resto de uma divisão?",
    "% returns what is left over: 10 % 3 = 1. / divides, * multiplies and ^ is bitwise XOR - not a power operator.":
        "O % devolve o que sobra: 10 % 3 = 1. O / divide, o * multiplica e o ^ é XOR bit a bit — não é um operador de potência.",
    "What does int a = 5 / 2; produce?": "O que produz int a = 5 / 2;?",
    "Division between two ints is integer division: the decimal part is dropped, so 5 / 2 = 2. Use 5.0 / 2 for 2.5.":
        "A divisão entre dois int é divisão inteira: a parte decimal é descartada, por isso 5 / 2 = 2. Usa 5.0 / 2 para obter 2.5.",
    "One operand is a double literal (3.0), so the division runs in floating point and gives a double.":
        "Um dos operandos é um literal double (3.0), por isso a divisão é feita em vírgula flutuante e dá um double.",
    "How do you convert the double 3.9 into an int?":
        "Como convertes o double 3.9 num int?",
    "A cast (int) 3.9 drops the fractional part and gives 3.":
        "O cast (int) 3.9 descarta a parte fracionária e dá 3.",
    "What does Math.max(3, 9) return?": "O que devolve Math.max(3, 9)?",
    "What does Math.abs(-7) return?": "O que devolve Math.abs(-7)?",
    "What does x += 3 give when x = 5?": "Quanto dá x += 3 quando x = 5?",
    "What does x += 2 give when x = 10?": "Quanto dá x += 2 quando x = 10?",

    # ---- Java ----
    "What does Integer.parseInt(\"42\") return?":
        "O que devolve Integer.parseInt(\"42\")?",
    "Integer.parseInt reads the digits of the text and builds the matching int.":
        "O Integer.parseInt lê os dígitos do texto e constrói o int correspondente.",
    "What is the result of -7 % 3 in Java?": "Qual é o resultado de -7 % 3 em Java?",
    "% keeps the sign of the dividend in Java, so the remainder can be negative.":
        "Em Java o % mantém o sinal do dividendo, por isso o resto pode ser negativo.",
    "What is the value of 7 / 2 in Java?": "Qual é o valor de 7 / 2 em Java?",
    "Which operator adds 1 to a variable?": "Que operador soma 1 a uma variável?",
    "++ adds exactly one to a variable; += adds a chosen amount.":
        "O ++ soma exatamente um a uma variável; o += soma a quantidade que escolheres.",
    "What does x++ evaluate to if x = 5?": "A quanto dá x++ se x = 5?",
    "x++ gives the current value of x first and adds one afterwards.":
        "O x++ devolve primeiro o valor atual de x e só depois soma um.",
    "What is the default value of an uninitialized int field?":
        "Qual é o valor por omissão de um campo int não inicializado?",
    "Java gives uninitialized numeric fields the default value 0.":
        "O Java dá o valor por omissão 0 aos campos numéricos não inicializados.",
    "What is the maximum value of a Java int?": "Qual é o valor máximo de um int em Java?",
    "A Java int is 32 bits signed, so its maximum is 2^31 - 1 = 2147483647.":
        "Um int de Java tem 32 bits com sinal, por isso o máximo é 2^31 - 1 = 2147483647.",
    "What is the result of the expression 7 % 3?":
        "Qual é o resultado da expressão 7 % 3?",
    "The % operator returns the remainder of a division: 7 = 3 * 2 + 1, so the remainder is 1.":
        "O operador % devolve o resto de uma divisão: 7 = 3 * 2 + 1, por isso o resto é 1.",

    # ---- Python ----
    "Which line turns the text '42' into the number 42?":
        "Que linha transforma o texto '42' no número 42?",
    "int() converts text into a whole number. str() goes the other way, float() gives a decimal number, and number() does not exist.":
        "O int() converte texto num número inteiro. O str() faz o contrário, o float() dá um número decimal e o number() não existe.",
    "What is the value of 15 % 2?": "Qual é o valor de 15 % 2?",
    "Evaluating 15 % 2 gives 1. % returns the remainder after division: 15 divided by 2 leaves 1.":
        "Calcular 15 % 2 dá 1. O % devolve o resto da divisão: 15 dividido por 2 deixa 1.",
    "What is the value of -7 % 2 in Python?": "Qual é o valor de -7 % 2 em Python?",
    "Python floors the quotient (-7 / 2 is -4), so the remainder is -7 - (2 * -4) = 1 - it takes the sign of the divisor, unlike C-style truncation.":
        "O Python arredonda o quociente para baixo (-7 / 2 dá -4), por isso o resto é -7 - (2 * -4) = 1: fica com o sinal do divisor, ao contrário do truncamento à C.",
    "What is the value of 7 // 2?": "Qual é o valor de 7 // 2?",
    "Evaluating 7 // 2 gives 3. // is integer (floor) division, so 7 // 2 = 3.":
        "Calcular 7 // 2 dá 3. O // é divisão inteira (arredonda para baixo), por isso 7 // 2 = 3.",
    "What is the value of 9 // 4?": "Qual é o valor de 9 // 4?",
    "Evaluating 9 // 4 gives 2. // is integer (floor) division, so 9 // 4 = 2.":
        "Calcular 9 // 4 dá 2. O // é divisão inteira (arredonda para baixo), por isso 9 // 4 = 2.",
    "What is the value of 1 // 2?": "Qual é o valor de 1 // 2?",
    "Evaluating 1 // 2 gives 0. // is integer (floor) division, so 1 // 2 = 0.":
        "Calcular 1 // 2 dá 0. O // é divisão inteira (arredonda para baixo), por isso 1 // 2 = 0.",
    "What is the value of 10 // 3?": "Qual é o valor de 10 // 3?",
    "Evaluating 10 // 3 gives 3. // is integer (floor) division, so 10 // 3 = 3.":
        "Calcular 10 // 3 dá 3. O // é divisão inteira (arredonda para baixo), por isso 10 // 3 = 3.",
    "What is the value of 6 // 2?": "Qual é o valor de 6 // 2?",
    "Evaluating 6 // 2 gives 3. // is integer (floor) division, so 6 // 2 = 3.":
        "Calcular 6 // 2 dá 3. O // é divisão inteira (arredonda para baixo), por isso 6 // 2 = 3.",
    "Evaluating 7 / 2 gives 3,5. / is true division, so 7 / 2 = 3,5.":
        "Calcular 7 / 2 dá 3,5. O / é divisão real, por isso 7 / 2 = 3,5.",
    "What is the value of 5 / 2?": "Qual é o valor de 5 / 2?",
    "Evaluating 5 / 2 gives 2,5. / is true division, so 5 / 2 = 2,5.":
        "Calcular 5 / 2 dá 2,5. O / é divisão real, por isso 5 / 2 = 2,5.",
    "What is the value of 2 ** 5?": "Qual é o valor de 2 ** 5?",
    "Evaluating 2 ** 5 gives 32. the ** operator is exponentiation, so 2 ** 5 = 32.":
        "Calcular 2 ** 5 dá 32. O operador ** é potência, por isso 2 ** 5 = 32.",
    "What is the value of 3 ** 2?": "Qual é o valor de 3 ** 2?",
    "Evaluating 3 ** 2 gives 9. the ** operator is exponentiation, so 3 ** 2 = 9.":
        "Calcular 3 ** 2 dá 9. O operador ** é potência, por isso 3 ** 2 = 9.",
    "What is the value of 10 ** 3?": "Qual é o valor de 10 ** 3?",
    "Evaluating 10 ** 3 gives 1000. the ** operator is exponentiation, so 10 ** 3 = 1000.":
        "Calcular 10 ** 3 dá 1000. O operador ** é potência, por isso 10 ** 3 = 1000.",
    "Which operator performs integer (whole number) division?":
        "Que operador faz divisão inteira (de números inteiros)?",
    "// divides and drops the fractional part, keeping only the whole number.":
        "O // divide e descarta a parte fracionária, guardando só o número inteiro.",
    "What is the type of the result of 3 / 2?":
        "Qual é o tipo do resultado de 3 / 2?",
    "/ is true division, so 3 / 2 produces the float 1.5.":
        "O / é divisão real, por isso 3 / 2 produz o float 1.5.",
    "What does int(\"42\") return?": "O que devolve int(\"42\")?",
    "int() reads the digits of the text and builds the whole number.":
        "O int() lê os dígitos do texto e constrói o número inteiro.",
    "What does float(\"3.5\") return?": "O que devolve float(\"3.5\")?",
    "float() reads the text as a floating-point (decimal) number.":
        "O float() lê o texto como um número de vírgula flutuante (decimal).",
    "What does int(3.9) return?": "O que devolve int(3.9)?",
    "Converting a float to int truncates towards zero: the fractional part is dropped.":
        "Converter um float em int trunca para zero: a parte fracionária é descartada.",
    "How do you check whether a number n is even?":
        "Como verificas se um número n é par?",
    "A number is even when n % 2 leaves no remainder, so the test is n % 2 == 0.":
        "Um número é par quando n % 2 não deixa resto, por isso o teste é n % 2 == 0.",
    "What does abs(-5) return?": "O que devolve abs(-5)?",
    "abs returns the absolute value: the distance from zero, always non-negative.":
        "O abs devolve o valor absoluto: a distância até zero, sempre não negativa.",
    "What does round(3.7) return?": "O que devolve round(3.7)?",
    "round returns the nearest whole number.":
        "O round devolve o número inteiro mais próximo.",

    # ---- Rust ----
    "Read two integers, one per line, and print their sum.":
        "Lê dois inteiros, um por linha, e imprime a sua soma.",
    "Parse each trimmed line with .parse::<i32>().":
        "Converte cada linha depois do trim com .parse::<i32>().",
    "The sum of 2 and 3 is printed as a single number.":
        "A soma de 2 e 3 é impressa como um único número.",
    "Rectangle Area": "Área do Retângulo",
    "Read a width and a height, one per line, and print their product.":
        "Lê uma largura e uma altura, uma por linha, e imprime o seu produto.",
    "Both values can be stored as i32.": "Os dois valores cabem num i32.",
    "Swap the Lines": "Troca as Linhas",
    "Read two words, one per line, and print them in the opposite order.":
        "Lê duas palavras, uma por linha, e imprime-as pela ordem contrária.",
    "Keep each trimmed line in its own binding.":
        "Guarda cada linha (depois do trim) na sua própria ligação.",
    "The two println! calls can be in any order you like.":
        "As duas chamadas println! podem estar na ordem que quiseres.",
    "Which keyword declares a binding that cannot be reassigned?":
        "Que palavra-chave declara uma ligação que não pode ser reatribuída?",
    "let creates an immutable binding by default; add mut when reassignment is needed.":
        "O let cria uma ligação imutável por omissão; acrescenta mut quando preciso reatribuir.",
    "How do you declare a binding that can be reassigned?":
        "Como declaras uma ligação que pode ser reatribuída?",
    "The mut keyword goes after let and before the name, making that particular binding mutable.":
        "A palavra-chave mut vai depois do let e antes do nome, o que torna essa ligação mutável.",
    "What is shadowing in Rust?": "O que é shadowing em Rust?",
    "Declaring a new binding with the same name":
        "Declarar uma nova ligação com o mesmo nome",
    "Changing a mutable value in place": "Alterar um valor mutável no próprio sítio",
    "Copying a reference": "Copiar uma referência",
    "Renaming a variable": "Mudar o nome de uma variável",
    "A second let with the same name creates a new binding and can even change its type.":
        "Um segundo let com o mesmo nome cria uma nova ligação e pode até mudar o tipo.",
    "What is the default type of an integer literal such as 42?":
        "Qual é o tipo por omissão de um literal inteiro como 42?",
    "When no other type is known, Rust infers signed 32-bit integers for whole-number literals.":
        "Quando não se conhece outro tipo, o Rust infere inteiros de 32 bits com sinal para literais de números inteiros.",
    "What is the default type of a floating-point literal?":
        "Qual é o tipo por omissão de um literal de vírgula flutuante?",
    "Unsuffixed float literals infer f64, the double-precision type.":
        "Os literais de vírgula flutuante sem sufixo inferem f64, o tipo de precisão dupla.",
    "What is the type of the literal 3.0?": "Qual é o tipo do literal 3.0?",
    "A decimal point makes the literal a floating-point value, which defaults to f64.":
        "Um ponto decimal torna o literal um valor de vírgula flutuante, que por omissão é f64.",
    "What is the type of the literal true?": "Qual é o tipo do literal true?",
    "The bool type has exactly two values, true and false, and is used by conditions.":
        "O tipo bool tem exatamente dois valores, true e false, e é usado pelas condições.",
    "What is the type of the literal 'x'?": "Qual é o tipo do literal 'x'?",
    "Single quotes delimit a Unicode scalar value; double quotes delimit a string slice.":
        "As aspas simples delimitam um valor escalar Unicode; as aspas duplas delimitam uma fatia de string.",
    "What is the type of the literal \"x\"?": "Qual é o tipo do literal \"x\"?",
    "A double-quoted literal is a borrowed, statically allocated string slice.":
        "Um literal entre aspas duplas é uma fatia de string emprestada e alocada estaticamente.",
    "What does String::from(\"hi\") create?":
        "O que cria String::from(\"hi\")?",
    "A borrowed &str": "Uma &str emprestada",
    "A char array": "Um array de char",
    "An owned growable String": "Uma String própria e expansível",
    "String::from allocates owned storage for the characters, unlike the borrowed literal.":
        "O String::from aloca armazenamento próprio para os caracteres, ao contrário do literal emprestado.",
    "Which method converts a &str into an owned String?":
        "Que método converte uma &str numa String própria?",
    "to_string() allocates a new String with the same text.":
        "O to_string() aloca uma nova String com o mesmo texto.",
    "What does the usize type represent?": "O que representa o tipo usize?",
    "A signed 64-bit integer": "Um inteiro de 64 bits com sinal",
    "A non-negative size or index": "Um tamanho ou índice não negativo",
    "A floating-point number": "Um número de vírgula flutuante",
    "A single byte": "Um único byte",
    "usize is large enough to address any position in memory on the target platform, so collections use it for indices.":
        "O usize é grande o suficiente para endereçar qualquer posição de memória na plataforma alvo, por isso as coleções usam-no para índices.",
    "What happens with let x: u8 = 300;?": "O que acontece com let x: u8 = 300;?",
    "It wraps to 44": "Fica com o valor 44 (overflow)",
    "It becomes 300u16": "Passa a ser 300u16",
    "A compile-time error": "Um erro de compilação",
    "It becomes a float": "Passa a ser um float",
    "300 is outside the u8 range, and the compiler rejects an out-of-range literal at compile time.":
        "300 está fora do intervalo do u8 e o compilador recusa um literal fora do intervalo em tempo de compilação.",
    "What does the as keyword do?": "O que faz a palavra-chave as?",
    "Creates a reference": "Cria uma referência",
    "Starts an assertion": "Inicia uma asserção",
    "Declares an alias": "Declara um alias",
    "Performs a type cast": "Faz um cast de tipo",
    "as converts between numeric types, truncating floats toward zero when needed.":
        "O as converte entre tipos numéricos, truncando os floats para zero quando é preciso.",
    "Which type has a fixed length known at compile time?":
        "Que tipo tem um comprimento fixo conhecido em tempo de compilação?",
    "An array carries its length in its type, while a Vec can grow at runtime.":
        "Um array leva o comprimento no próprio tipo, enquanto um Vec pode crescer em execução.",
    "How do you read the first element of an array a?":
        "Como lês o primeiro elemento de um array a?",
    "Rust uses square brackets for indexing and panics when the index is out of bounds.":
        "O Rust usa parênteses retos para indexar e entra em pânico quando o índice está fora dos limites.",
    "How do you access the second field of a tuple t?":
        "Como acedes ao segundo campo de um tuple t?",
    "Tuple fields are accessed by numeric position starting at zero, using a dot.":
        "Os campos de um tuple acedem-se pela posição numérica, começando em zero, com um ponto.",
    "How does const differ from let?": "Em que difere o const do let?",
    "A const can be changed later": "Um const pode ser alterado depois",
    "A const is heap allocated": "Um const é alocado no heap",
    "A const is a function": "Um const é uma função",
    "A const needs an explicit type and a constant value":
        "Um const precisa de um tipo explícito e de um valor constante",
    "Constants are evaluated at compile time and must always carry an explicit type annotation.":
        "As constantes são avaliadas em tempo de compilação e têm sempre de levar uma anotação de tipo explícita.",
    "How long does a static item live?": "Quanto tempo vive um item static?",
    "For the whole program": "Durante todo o programa",
    "Until the end of the block": "Até ao fim do bloco",
    "Only inside one function": "Só dentro de uma função",
    "Until the next garbage collection": "Até à recolha de lixo seguinte",
    "A static has a fixed address and a lifetime equal to the entire program.":
        "Um static tem um endereço fixo e um tempo de vida igual ao programa inteiro.",
    "What does ownership mean in Rust?": "O que significa posse (ownership) em Rust?",
    "Values are garbage collected": "Os valores são recolhidos pelo garbage collector",
    "Each value has exactly one owner": "Cada valor tem exatamente um dono",
    "All variables are references": "Todas as variáveis são referências",
    "The compiler copies every value": "O compilador copia todos os valores",
    "When the owner goes out of scope the value is dropped; this is checked at compile time.":
        "Quando o dono sai do âmbito o valor é libertado; isto é verificado em tempo de compilação.",
    "After let b = a; where a is a String, what happens to a?":
        "Depois de let b = a; em que a é uma String, o que acontece a a?",
    "It is copied": "É copiado",
    "It becomes a reference to b": "Passa a ser uma referência a b",
    "It is moved and can no longer be used": "É movido e já não pode ser usado",
    "It is dropped immediately": "É libertado de imediato",
    "Non-Copy types move on assignment, so only b owns the String afterwards.":
        "Os tipos que não são Copy movem-se na atribuição, por isso só b passa a ser dono da String.",
    "How can you keep both bindings usable after copying text?":
        "Como manténs as duas ligações utilizáveis depois de copiar texto?",
    "clone performs a deep copy of the String allocation, leaving both values independent.":
        "O clone faz uma cópia profunda da alocação da String e deixa os dois valores independentes.",
    "What does &s produce for a String s?": "O que produz &s para uma String s?",
    "A shared reference to s": "Uma referência partilhada a s",
    "A copy of the characters": "Uma cópia dos caracteres",
    "The length of s": "O comprimento de s",
    "A shared borrow lets you read the value without taking ownership; only one of mutable or shared borrows can be active.":
        "Um empréstimo partilhado deixa-te ler o valor sem assumir a posse; só um empréstimo mutável ou partilhado pode estar ativo.",
    "What is required to modify a value through &mut s?":
        "O que é preciso para modificar um valor através de &mut s?",
    "Nothing, references are always mutable":
        "Nada, as referências são sempre mutáveis",
    "The binding s must be mutable": "A ligação s tem de ser mutável",
    "The value must be cloned": "O valor tem de ser clonado",
    "The type must implement Copy": "O tipo tem de implementar Copy",
    "A mutable borrow is only possible if the original binding was declared with mut.":
        "Um empréstimo mutável só é possível se a ligação original foi declarada com mut.",
    "What is the unit type in Rust?": "Qual é o tipo unit em Rust?",
    "The empty tuple () is returned by functions and expressions that produce no meaningful value.":
        "O tuple vazio () é devolvido por funções e expressões que não produzem um valor útil.",
    "What does i32::MAX represent?": "O que representa i32::MAX?",
    "The smallest signed 32-bit integer": "O menor inteiro de 32 bits com sinal",
    "The size of an i32 in bytes": "O tamanho de um i32 em bytes",
    "A random seed": "Uma semente aleatória",
    "The largest signed 32-bit integer": "O maior inteiro de 32 bits com sinal",
    "Associated constants such as i32::MAX document the boundaries of the numeric type.":
        "Constantes associadas como i32::MAX documentam os limites do tipo numérico.",
    "Which type can hold negative whole numbers?":
        "Que tipo pode guardar números inteiros negativos?",
    "Types starting with i are signed; types starting with u are unsigned and cannot be negative.":
        "Os tipos que começam por i têm sinal; os que começam por u não têm sinal e não podem ser negativos.",
    "Why does let v = Vec::new(); often need a type annotation?":
        "Porque é que let v = Vec::new(); precisa muitas vezes de uma anotação de tipo?",
    "Vec::new is private": "O Vec::new é privado",
    "The element type cannot be inferred yet": "O tipo dos elementos ainda não pode ser inferido",
    "Vectors must be mutable": "Os vetores têm de ser mutáveis",
    "It allocates on the heap": "Aloca no heap",
    "Without later use or an explicit annotation, the compiler cannot determine T in Vec<T>.":
        "Sem uso posterior nem anotação explícita, o compilador não consegue determinar T em Vec<T>.",
    "What does the suffix in 5u8 specify?": "O que especifica o sufixo em 5u8?",
    "The number of digits": "O número de dígitos",
    "The byte order": "A ordem dos bytes",
    "The exact integer type": "O tipo inteiro exato",
    "The variable name": "O nome da variável",
    "A numeric suffix fixes the literal's type, here the unsigned 8-bit integer u8.":
        "Um sufixo numérico fixa o tipo do literal, aqui o inteiro de 8 bits sem sinal u8.",
    "What does type Meters = f64; create?": "O que cria type Meters = f64;?",
    "A new struct": "Uma nova struct",
    "A constant": "Uma constante",
    "An alias for f64": "Um alias para f64",
    "Type aliases give an existing type a more descriptive name without creating a distinct type.":
        "Os aliases de tipo dão um nome mais descritivo a um tipo existente, sem criar um tipo distinto.",
}
