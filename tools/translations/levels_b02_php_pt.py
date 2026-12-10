"""Traducoes do track de PHP nos niveis 2 e 3."""

STRINGS = {
    # ---- nivel 2: numeros e matematica ----
    "Which operator adds two numbers in PHP?":
        "Que operador soma dois números em PHP?",
    "The percent sign": "O sinal de percentagem",
    "The double equals": "O duplo igual",
    "The plus sign adds numbers, while the dot joins text instead.":
        "O sinal de mais soma números, enquanto o ponto junta texto.",
    "Which operator multiplies two numbers in PHP?":
        "Que operador multiplica dois números em PHP?",
    "One asterisk multiplies; two asterisks raise a number to a power.":
        "Um asterisco multiplica; dois asteriscos elevam um número a uma potência.",
    "Which operator gives the remainder of a division?":
        "Que operador dá o resto de uma divisão?",
    "The percent sign gives the remainder, as in 7 % 2 = 1.":
        "O sinal de percentagem dá o resto, como em 7 % 2 = 1.",
    "What does 7 / 2 give in PHP?": "O que dá 7 / 2 em PHP?",
    "Division with the slash gives a float in PHP, so seven by two is 3.5.":
        "A divisão com a barra dá um float em PHP, por isso sete a dividir por dois é 3.5.",
    "What does intdiv(7, 2) give?": "O que dá intdiv(7, 2)?",
    "intdiv divides and throws the remainder away, so seven by two gives 3.":
        "O intdiv divide e deita fora o resto, por isso sete a dividir por dois dá 3.",
    "Which cast turns text into a whole number?":
        "Que cast transforma texto num número inteiro?",
    "The cast (int) reads the digits of the text and gives a whole number.":
        "O cast (int) lê os dígitos do texto e dá um número inteiro.",
    "What does (int) \"12abc\" give?": "O que dá (int) \"12abc\"?",
    "The cast reads digits from the start and stops at the first letter, so it gives 12.":
        "O cast lê dígitos desde o início e para na primeira letra, por isso dá 12.",
    "What does (int) \"abc\" give in PHP 8?":
        "O que dá (int) \"abc\" no PHP 8?",
    "Text that does not start with a number becomes 0 when cast to int.":
        "O texto que não começa com um número passa a 0 quando é convertido para int.",
    "Which type holds 3.5 in PHP?": "Que tipo guarda 3.5 em PHP?",
    "A number with a decimal part is a float, also called double.":
        "Um número com parte decimal é um float, também chamado double.",
    "What is the type of 3.0 / 2?": "Qual é o tipo de 3.0 / 2?",
    "What does 2 + 3 * 4 give?": "O que dá 2 + 3 * 4?",
    "Multiplication runs before addition, so 3 * 4 is 12 and 2 + 12 is 14.":
        "A multiplicação corre antes da soma, por isso 3 * 4 é 12 e 2 + 12 é 14.",
    "What does (2 + 3) * 4 give?": "O que dá (2 + 3) * 4?",
    "The parentheses run first, so 5 * 4 is 20.":
        "Os parênteses correm primeiro, por isso 5 * 4 é 20.",
    "What does 7 % 2 give?": "O que dá 7 % 2?",
    "Seven divided by two leaves a remainder of one.":
        "Sete a dividir por dois deixa resto um.",
    "What does -7 % 3 give in PHP?": "O que dá -7 % 3 em PHP?",
    "PHP keeps the sign of the dividend, so the remainder is negative here.":
        "O PHP mantém o sinal do dividendo, por isso aqui o resto é negativo.",
    "What does 10 / 4 give?": "O que dá 10 / 4?",
    "The slash always gives a float, so ten divided by four is 2.5.":
        "A barra dá sempre um float, por isso dez a dividir por quatro é 2.5.",
    "How do you round 2.4 to 2?": "Como arredondas 2.4 para 2?",
    "round() takes the nearest whole number, so 2.4 becomes 2.":
        "O round() toma o número inteiro mais próximo, por isso 2.4 fica 2.",
    "What does floor(2.9) give?": "O que dá floor(2.9)?",
    "floor() always goes down to the whole number below.":
        "O floor() desce sempre para o número inteiro abaixo.",
    "What does ceil(2.1) give?": "O que dá ceil(2.1)?",
    "ceil() always goes up to the next whole number.":
        "O ceil() sobe sempre para o número inteiro seguinte.",
    "What does abs(-5) give?": "O que dá abs(-5)?",
    "abs() removes the sign and gives the distance from zero.":
        "O abs() tira o sinal e dá a distância a zero.",
    "Which function gives the larger of two numbers?":
        "Que função dá o maior de dois números?",
    "max() returns the larger argument, as in max(3, 8) giving 8.":
        "O max() devolve o argumento maior, como em max(3, 8) que dá 8.",
    "What does max(3, 8) give?": "O que dá max(3, 8)?",
    "max returns the larger of its two arguments, which is 8.":
        "O max devolve o maior dos seus dois argumentos, que é 8.",
    "What does min(3, 8) give?": "O que dá min(3, 8)?",
    "min returns the smaller of its two arguments, which is 3.":
        "O min devolve o menor dos seus dois argumentos, que é 3.",
    "Which operator raises a number to a power in PHP?":
        "Que operador eleva um número a uma potência em PHP?",
    "Two asterisks raise to a power, as in 2 ** 3 giving 8; the caret is a bitwise operator.":
        "Dois asteriscos elevam a uma potência, como em 2 ** 3 que dá 8; o acento circunflexo é um operador de bits.",
    "What does 2 ** 3 give?": "O que dá 2 ** 3?",
    "Two to the power of three is two times two times two, which is 8.":
        "Dois elevado a três é dois vezes dois vezes dois, que é 8.",
    "What does $a = 5; $a += 3; leave in $a?":
        "O que deixa $a = 5; $a += 3; em $a?",
    "+= adds the right side to the variable, so 5 becomes 8.":
        "O += soma o lado direito à variável, por isso 5 fica 8.",
    "What does $a = 5; $a++; leave in $a?":
        "O que deixa $a = 5; $a++; em $a?",
    "++ adds one to the variable, so 5 becomes 6.":
        "O ++ soma um à variável, por isso 5 fica 6.",
    "Both values are numbers, so the plus adds them and prints 7.":
        "Os dois valores são números, por isso o mais soma-os e imprime 7.",
    "Numeric text becomes a number in arithmetic, so 5 + 2 prints 7.":
        "O texto numérico passa a número na aritmética, por isso 5 + 2 imprime 7.",
    "The dot joins text, so the two pieces print one after the other as 52.":
        "O ponto junta texto, por isso as duas peças imprimem uma a seguir à outra como 52.",
    "What does intval(\"7\") + 3 give?": "O que dá intval(\"7\") + 3?",
    "intval reads the number 7, and adding 3 gives 10.":
        "O intval lê o número 7, e somar 3 dá 10.",
    "What does (float) \"2.5\" + 1 give?": "O que dá (float) \"2.5\" + 1?",
    "The cast gives the float 2.5, and adding 1 gives 3.5.":
        "O cast dá o float 2.5, e somar 1 dá 3.5.",

    # ---- nivel 3: decisoes ----
    "explode() or preg_split() turns one line into pieces.":
        "O explode() ou o preg_split() transforma uma linha em peças.",
    "(int) converts text into a whole number.":
        "O (int) converte texto num número inteiro.",
    "Which construct runs a block only when a condition is true?":
        "Que construção corre um bloco só quando uma condição é verdadeira?",
    "if runs its block only when the condition between the parentheses is true.":
        "O if corre o seu bloco só quando a condição entre parênteses é verdadeira.",
    "Which operator assigns a value to a variable?":
        "Que operador atribui um valor a uma variável?",
    "A single equals assigns, while two or three equals compare two values.":
        "Um só igual atribui, enquanto dois ou três iguais comparam dois valores.",
    "Which operator checks that two values are equal and of the same type?":
        "Que operador verifica se dois valores são iguais e do mesmo tipo?",
    "The triple equals compares value and type, so \"5\" === 5 is false.":
        "O triplo igual compara valor e tipo, por isso \"5\" === 5 é falso.",
    "What does 5 > 3 give?": "O que dá 5 > 3?",
    "Five is bigger than three, so the comparison is true.":
        "Cinco é maior do que três, por isso a comparação é verdadeira.",
    "What does 5 >= 5 give?": "O que dá 5 >= 5?",
    "The >= operator accepts equal values as well, so 5 >= 5 is true.":
        "O operador >= também aceita valores iguais, por isso 5 >= 5 é verdadeiro.",
    "What does 3 != 3 give?": "O que dá 3 != 3?",
    "The two values are equal, so the not-equal comparison gives false.":
        "Os dois valores são iguais, por isso a comparação de diferença dá falso.",
    "Which keyword runs a block when the if condition is false?":
        "Que palavra-chave corre um bloco quando a condição do if é falsa?",
    "else takes the other branch when the if condition does not hold.":
        "O else toma o outro ramo quando a condição do if não se verifica.",
    "Which keyword tests a second condition after a false if?":
        "Que palavra-chave testa uma segunda condição depois de um if falso?",
    "elseif tests another condition before the code falls into else.":
        "O elseif testa outra condição antes de o código cair no else.",
    "Eight leaves no remainder, so the condition is true and Even prints.":
        "Oito não deixa resto, por isso a condição é verdadeira e imprime Even.",
    "Thirteen leaves a remainder of one, so the if condition is false and else runs.":
        "Treze deixa resto um, por isso a condição do if é falsa e corre o else.",
    "What does zero count as inside a condition?":
        "Com o que conta o zero dentro de uma condição?",
    "Zero is falsy in PHP, so if (0) does not run its block.":
        "O zero é falso em PHP, por isso if (0) não corre o seu bloco.",
    "What does a non-empty text value count as inside a condition?":
        "Com o que conta um texto não vazio dentro de uma condição?",
    "Any non-empty text other than the string 0 is truthy, so the block runs.":
        "Qualquer texto não vazio além da string 0 é verdadeiro, por isso o bloco corre.",
    "Which keyword stops a switch branch from running the next case?":
        "Que palavra-chave impede um ramo do switch de correr o caso seguinte?",
    "break ends the case; without it the next case also runs.":
        "O break termina o caso; sem ele o caso seguinte também corre.",
    "Which value does switch compare against each case?":
        "Que valor compara o switch com cada caso?",
    "The first case": "O primeiro caso",
    "The switch value": "O valor do switch",
    "The last case": "O último caso",
    "switch compares its own value with each case until one matches.":
        "O switch compara o seu próprio valor com cada caso até um coincidir.",
    "Which construct handles many fixed values more clearly than if/elseif?":
        "Que construção trata muitos valores fixos com mais clareza do que if/elseif?",
    "switch lists the expected values in cases, which reads better than a long elseif chain.":
        "O switch lista os valores esperados em casos, o que se lê melhor do que uma longa cadeia de elseif.",
    "What does the ternary operator return?":
        "O que devolve o operador ternário?",
    "A loop count": "Uma contagem de ciclo",
    "Always true": "Sempre verdadeiro",
    "One of two values, chosen by a condition": "Um de dois valores, escolhido por uma condição",
    "The ternary picks the value before or after the colon, depending on the condition.":
        "O ternário escolhe o valor antes ou depois dos dois pontos, conforme a condição.",
    "What does $n > 0 ? \"Positive\" : \"Negative\" give for $n = -3?":
        "O que dá $n > 0 ? \"Positive\" : \"Negative\" para $n = -3?",
    "The condition is false, so the ternary returns the value after the colon.":
        "A condição é falsa, por isso o ternário devolve o valor depois dos dois pontos.",
    "Which operator means and in PHP?": "Que operador significa e em PHP?",
    "&& is true only when both sides are true, while || needs just one.":
        "O && é verdadeiro só quando os dois lados são verdadeiros, enquanto o || precisa de um só.",
    "Which operator means or in PHP?": "Que operador significa ou em PHP?",
    "|| is true when at least one of the two sides is true.":
        "O || é verdadeiro quando pelo menos um dos dois lados é verdadeiro.",
    "Which operator inverts a condition?": "Que operador inverte uma condição?",
    "The exclamation mark turns true into false and false into true.":
        "O ponto de exclamação torna o verdadeiro em falso e o falso em verdadeiro.",
    "Out of range": "Fora do intervalo",
    "In range": "Dentro do intervalo",
    "The first comparison is false, so the whole && is false and else runs.":
        "A primeira comparação é falsa, por isso o && todo é falso e corre o else.",
    "The first test fails, the second matches the value 2, so two prints.":
        "O primeiro teste falha, o segundo coincide com o valor 2, por isso imprime two.",
    "What does max() return when it receives three arguments?":
        "O que devolve o max() quando recebe três argumentos?",
    "The sum of them": "A soma deles",
    "The last value": "O último valor",
    "max compares all the arguments and returns the biggest one.":
        "O max compara todos os argumentos e devolve o maior.",
    "The largest of the three values is 12.":
        "O maior dos três valores é 12.",
    "Which comparison accepts a score of 60 as a pass?":
        "Que comparação aceita uma nota de 60 como aprovação?",
    "The >= operator includes 60 itself, so a score of 60 passes.":
        "O operador >= inclui o próprio 60, por isso uma nota de 60 passa.",
    "Fifty-nine is below sixty, so the condition is false and Fail prints.":
        "Cinquenta e nove está abaixo de sessenta, por isso a condição é falsa e imprime Fail.",
    "Is a single equals the same as two equals in PHP?":
        "Um só igual é o mesmo que dois iguais em PHP?",
    "Yes, both assign": "Sim, os dois atribuem",
    "Yes, both compare": "Sim, os dois comparam",
    "No, one assigns and the other compares": "Não, um atribui e o outro compara",
    "A single equals stores a value, while two equals compare two values.":
        "Um só igual guarda um valor, enquanto dois iguais comparam dois valores.",
    "What does if (5) do?": "O que faz if (5)?",
    "Skips the block": "Salta o bloco",
    "Runs the block twice": "Corre o bloco duas vezes",
    "Causes an error": "Dá um erro",
    "Runs the block, because 5 is truthy": "Corre o bloco, porque 5 é verdadeiro",
    "A non-zero number counts as true, so the block runs.":
        "Um número diferente de zero conta como verdadeiro, por isso o bloco corre.",
    "What does -1 % 2 give in PHP?": "O que dá -1 % 2 em PHP?",
    "PHP keeps the sign of the dividend, so the remainder of a negative value is negative.":
        "O PHP mantém o sinal do dividendo, por isso o resto de um valor negativo é negativo.",
    "What happens when a case of switch has no break?":
        "O que acontece quando um caso do switch não tem break?",
    "The switch stops": "O switch para",
    "The next case also runs": "O caso seguinte também corre",
    "The program exits": "O programa termina",
    "The case repeats": "O caso repete-se",
    "Without break, execution falls through into the following cases.":
        "Sem break, a execução cai nos casos seguintes.",
}
