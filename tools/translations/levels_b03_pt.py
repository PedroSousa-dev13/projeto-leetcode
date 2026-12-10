"""Traducoes do nivel 3 (decisoes) nos cinco ficheiros de lingua.

Enunciados com codigo entram pela primeira linha: o codigo fica intacto.
As palavras que o programa imprime (Even, Odd, Pass, Fail, A, B) ficam como estao,
porque sao texto de saida e nao prosa.
"""

STRINGS = {
    # ---- nivel 3: meta ----
    "Decisions": "Decisões",
    "Compare values and choose what to run: the backbone of real programs.":
        "Compara valores e escolhe o que correr: a base dos programas reais.",
    "Even or Odd": "Par ou Ímpar",
    "Read an integer and print Even when it is even, or Odd when it is odd.":
        "Lê um inteiro e imprime Even quando é par, ou Odd quando é ímpar.",
    "The % operator gives the remainder of a division.":
        "O operador % dá o resto de uma divisão.",
    "An even number has a remainder of 0 when divided by 2.":
        "Um número par tem resto 0 quando dividido por 2.",
    "Largest of Three": "O Maior de Três",
    "Read three whole numbers on one line and print the biggest one.":
        "Lê três números inteiros na mesma linha e imprime o maior.",
    "A built-in or if/else comparisons both work.":
        "Tanto uma função pronta como comparações if/else servem.",
    "Positive, Negative or Zero": "Positivo, Negativo ou Zero",
    "Read one integer and print Positive, Negative or Zero accordingly.":
        "Lê um inteiro e imprime Positive, Negative ou Zero conforme o caso.",
    "You need three branches, not two.": "Precisas de três ramos, não de dois.",
    "Pass or Fail": "Aprovado ou Reprovado",
    "Read a test score and print Pass when it is 60 or more, otherwise Fail.":
        "Lê uma nota e imprime Pass quando é 60 ou mais; caso contrário, Fail.",
    "60 passes, 59 does not: check >= 60, not > 60.":
        "60 passa e 59 não: verifica >= 60, não > 60.",
    "Fix the Largest of Three": "Corrige o Maior de Três",
    "The program ignores one of its three inputs. Repair it.":
        "O programa ignora uma das três entradas. Corrige-o.",
    "Count how many values the maximum call receives.":
        "Conta quantos valores recebe a chamada do máximo.",
    "Three inputs need two nested comparisons.":
        "Três entradas precisam de duas comparações encadeadas.",
    "Fix Even or Odd": "Corrige Par ou Ímpar",
    "The labels are inverted. Repair the condition so even numbers print Even.":
        "As etiquetas estão trocadas. Corrige a condição para os pares imprimirem Even.",

    # ---- C++ ----
    "Which statement runs a block of code only when a condition is true?":
        "Que instrução corre um bloco de código apenas quando uma condição é verdadeira?",
    "if checks a condition and runs the block only when it is true. else belongs to if, and endif/when are not C++ keywords.":
        "O if testa uma condição e corre o bloco só quando é verdadeira. O else pertence ao if, e endif/when não são palavras-chave de C++.",
    "Which operator compares two values for equality?":
        "Que operador compara dois valores para igualdade?",
    "== asks 'are these equal?', while = alone assigns a value. === and => do not exist in C++.":
        "O == pergunta «são iguais?», enquanto o = sozinho atribui um valor. Em C++, === e => não existem.",
    "With int a = 5, b = 3, what is a > b?":
        "Com int a = 5, b = 3, quanto vale a > b?",
    "a is 5 and b is 3, so a > b gives true.":
        "a é 5 e b é 3, por isso a > b dá verdadeiro.",
    "With int a = 5, b = 3, what is a < b?":
        "Com int a = 5, b = 3, quanto vale a < b?",
    "a is 5 and b is 3, so a < b gives false.":
        "a é 5 e b é 3, por isso a < b dá falso.",
    "With int a = 5, b = 5, what is a >= b?":
        "Com int a = 5, b = 5, quanto vale a >= b?",
    "a and b are both 5, so a >= b gives true.":
        "a e b valem 5, por isso a >= b dá verdadeiro.",
    "With int a = 3, b = 5, what is a <= b?":
        "Com int a = 3, b = 5, quanto vale a <= b?",
    "a is 3 and b is 5, so a <= b gives true.":
        "a é 3 e b é 5, por isso a <= b dá verdadeiro.",
    "False": "Falso",
    "True": "Verdadeiro",
    "It is undefined behaviour": "É comportamento indefinido",
    "It depends on the values": "Depende dos valores",
    "n = 8, so n % 2 == 0 is true and Even is written.":
        "n = 8, por isso n % 2 == 0 é verdadeiro e imprime-se Even.",
    "n = 13, so n % 2 == 0 is false and Odd is written.":
        "n = 13, por isso n % 2 == 0 é falso e imprime-se Odd.",
    "n = 0, so n % 2 == 0 is true and Even is written.":
        "n = 0, por isso n % 2 == 0 é verdadeiro e imprime-se Even.",
    "With score = 75, what does this print?": "Com score = 75, o que imprime isto?",
    "score = 75 is at least 60, so Pass is written.":
        "score = 75 é pelo menos 60, por isso imprime-se Pass.",
    "With score = 59, what does this print?": "Com score = 59, o que imprime isto?",
    "score = 59 is below 60, so Fail is written.":
        "score = 59 é abaixo de 60, por isso imprime-se Fail.",
    "With score = 95, what does this print?": "Com score = 95, o que imprime isto?",
    "score = 95 satisfies the first test (score >= 90), so A is written.":
        "score = 95 satisfaz o primeiro teste (score >= 90), por isso imprime-se A.",
    "Which operator compares values for equality in C++?":
        "Que operador compara valores para igualdade em C++?",
    "== compares two values for equality and gives a bool; = only assigns.":
        "O == compara dois valores para igualdade e dá um bool; o = só atribui.",
    "What happens if you write if (x = 5) in C++?":
        "O que acontece se escreveres if (x = 5) em C++?",
    "A compile error": "Um erro de compilação",
    "It compiles but is usually a bug": "Compila, mas normalmente é um erro",
    "If the first value is false, the second is not evaluated":
        "Se o primeiro valor é falso, o segundo não é avaliado",
    "Rounding errors can make equal values differ in the last bits":
        "Os erros de arredondamento podem fazer valores iguais diferirem nos últimos bits",
    "= assigns 5 to x, which is truthy, so the if body runs - almost always a bug written instead of ==.":
        "O = atribui 5 a x, o que é verdadeiro, por isso o corpo do if corre — quase sempre um erro escrito em vez de ==.",
    "With int b = 5, what does b > 3 ? \"a\" : \"c\" evaluate to?":
        "Com int b = 5, a quanto dá b > 3 ? \"a\" : \"c\"?",
    "With int b = 2, what does b > 3 ? \"a\" : \"c\" evaluate to?":
        "Com int b = 2, a quanto dá b > 3 ? \"a\" : \"c\"?",
    "The ternary returns the first text when the condition is true, else the second.":
        "O operador ternário devolve o primeiro texto quando a condição é verdadeira; senão, o segundo.",
    "With a = 5, b = 3, what is a && b?": "Com a = 5, b = 3, quanto vale a && b?",
    "Both operands are non-zero, so a && b is true.":
        "Os dois operandos são diferentes de zero, por isso a && b é verdadeiro.",
    "With a = 0, b = 3, what is a && b?": "Com a = 0, b = 3, quanto vale a && b?",
    "It does not compile": "Não compila",
    "It doesn't compile": "Não compila",
    "With a = 5, b = 0, what is a || b?": "Com a = 5, b = 0, quanto vale a || b?",
    "a is non-zero, so a || b is true even though b is 0.":
        "a é diferente de zero, por isso a || b é verdadeiro mesmo com b igual a 0.",
    "With a = 0, b = 0, what is a || b?": "Com a = 0, b = 0, quanto vale a || b?",
    "What does the ! operator do?": "O que faz o operador !?",
    "Inverts a bool": "Inverte um bool",
    "Both sides always run": "Os dois lados correm sempre",
    "Compares values": "Compara valores",
    "Which keyword adds an alternative when the if condition is false?":
        "Que palavra-chave acrescenta uma alternativa quando a condição do if é falsa?",
    "else runs its code when the if condition is false.":
        "O else corre o seu código quando a condição do if é falsa.",
    "What does break do in a switch?": "O que faz o break num switch?",
    "Leaves the switch": "Sai do switch",
    "Restarts the switch": "Reinicia o switch",
    "What does && short-circuit mean?": "O que significa o curto-circuito do &&?",
    "It returns numbers": "Devolve números",
    "Why is comparing doubles with == risky?":
        "Porque é arriscado comparar doubles com ==?",
    "It is not allowed": "Não é permitido",
    "Doubles hold rounded values, so two results that should be equal can differ in the last bits.":
        "Os doubles guardam valores arredondados, por isso dois resultados que deviam ser iguais podem diferir nos últimos bits.",
    "Can you compare two std::string values with ==?":
        "Podes comparar dois std::string com ==?",
    "No, it compares addresses": "Não, compara endereços",
    "Yes, it compares the contents": "Sim, compara o conteúdo",
    "Only with strcmp": "Só com strcmp",
    "What is the value of 'a' == 'a'?": "Qual é o valor de 'a' == 'a'?",
    "Both sides are the same character value, so == compares equal: true.":
        "Os dois lados têm o mesmo valor de caractere, por isso o == dá igual: true.",
    "With a = 5, b = 3, what is a != 0 && b != 0?":
        "Com a = 5, b = 3, quanto vale a != 0 && b != 0?",
    "Both values are non-zero, so a != 0 && b != 0 is true.":
        "Os dois valores são diferentes de zero, por isso a != 0 && b != 0 é verdadeiro.",
    "With a = 0, b = 3, what is a != 0 && b != 0?":
        "Com a = 0, b = 3, quanto vale a != 0 && b != 0?",
    "a is 0, so the first comparison is false and the whole && is false.":
        "a é 0, por isso a primeira comparação é falsa e o && inteiro é falso.",
    "With a = 5, b = 0, what is a != 0 || b != 0?":
        "Com a = 5, b = 0, quanto vale a != 0 || b != 0?",
    "a is non-zero, so a != 0 || b != 0 is true.":
        "a é diferente de zero, por isso a != 0 || b != 0 é verdadeiro.",
    "In Java, if (x = 5) is a compile error: an assignment is not a boolean expression.":
        "Em Java, if (x = 5) é um erro de compilação: uma atribuição não é uma expressão booleana.",
    "a is 0, so a && b is false.": "a é 0, por isso a && b é falso.",
    "Both operands are 0, so a || b is false.":
        "Os dois operandos são 0, por isso a || b é falso.",
    "Which remainder does an even number leave?":
        "Que resto deixa um número par?",
    "The comparison operator is the defect.": "O operador de comparação é o defeito.",
    "Which construct runs code only when a condition is true?":
        "Que construção corre código só quando uma condição é verdadeira?",
    "if tests a condition and runs code only when it is true. for and foreach repeat over items, while repeats until a condition is false.":
        "O if testa uma condição e corre código só quando é verdadeira. O for e o foreach repetem sobre itens; o while repete até a condição ser falsa.",
    "Which type best stores a yes/no value?":
        "Que tipo guarda melhor um valor de sim/não?",
    "bool stores exactly two values: true and false. It is the natural type for yes/no decisions.":
        "O bool guarda exatamente dois valores: true e false. É o tipo natural para decisões de sim/não.",
    "It throws an exception": "Lança uma exceção",

    # ---- C# ----
    "Which operator compares values for equality in C#?":
        "Que operador compara valores para igualdade em C#?",
    "== compares values for equality; = alone only assigns.":
        "O == compara valores para igualdade; o = sozinho só atribui.",
    "What does the ternary operator look like in C#?":
        "Como é o operador ternário em C#?",
    "With int b = 5, what does b > 3 ? \"a\" : \"c\" return?":
        "Com int b = 5, o que devolve b > 3 ? \"a\" : \"c\"?",
    "With int b = 2, what does b > 3 ? \"a\" : \"c\" return?":
        "Com int b = 2, o que devolve b > 3 ? \"a\" : \"c\"?",
    "With bool a = true, b = true, what is a && b?":
        "Com bool a = true, b = true, quanto vale a && b?",
    "&& is true only when both operands are true.":
        "O && é verdadeiro só quando os dois operandos são verdadeiros.",
    "With bool a = false, b = true, what is a && b?":
        "Com bool a = false, b = true, quanto vale a && b?",
    "&& short-circuits on the first false operand.":
        "O && faz curto-circuito no primeiro operando falso.",
    "With bool a = true, b = false, what is a || b?":
        "Com bool a = true, b = false, quanto vale a || b?",
    "|| is true when at least one operand is true.":
        "O || é verdadeiro quando pelo menos um operando é verdadeiro.",
    "With bool a = false, b = false, what is a || b?":
        "Com bool a = false, b = false, quanto vale a || b?",
    "|| is false only when both operands are false.":
        "O || é falso só quando os dois operandos são falsos.",
    "What does ! do to a bool?": "O que faz o ! a um bool?",
    "Inverts it": "Inverte-o",
    "Joins strings": "Junta strings",
    "Which keyword runs code when the if condition is false?":
        "Que palavra-chave corre código quando a condição do if é falsa?",
    "What is the is operator used for?": "Para que serve o operador is?",
    "String joining": "Juntar strings",
    "Type checking": "Verificar tipos",
    "The is operator checks whether an object is of a given type.":
        "O operador is verifica se um objeto é de um tipo dado.",
    "Which statement leaves the first matching case in a switch?":
        "Que instrução sai do primeiro case que corresponde num switch?",
    "break leaves the switch so the remaining cases are skipped.":
        "O break sai do switch, por isso os cases seguintes são ignorados.",
    "How do you compare string contents in C#?":
        "Como comparas o conteúdo de duas strings em C#?",
    "With n = 3, what does this print?": "Com n = 3, o que imprime isto?",
    "With n = 9, what does this print?": "Com n = 9, o que imprime isto?",
    "n = 3 leaves a remainder, so the false branch gives Odd.":
        "n = 3 deixa resto, por isso o ramo falso dá Odd.",
    "n = 9 leaves a remainder, so the false branch gives Odd.":
        "n = 9 deixa resto, por isso o ramo falso dá Odd.",
    "What is the value of 5 > 3 && 2 > 4?": "Qual é o valor de 5 > 3 && 2 > 4?",
    "&& is true only when both comparisons are true.":
        "O && é verdadeiro só quando as duas comparações são verdadeiras.",
    "What is the value of 5 > 3 || 2 > 4?": "Qual é o valor de 5 > 3 || 2 > 4?",
    "|| is true when at least one of the comparisons is true.":
        "O || é verdadeiro quando pelo menos uma das comparações é verdadeira.",

    # ---- Java ----
    "Which method compares two numbers and returns the larger one?":
        "Que método compara dois números e devolve o maior?",
    "Math.max(a, b) returns the bigger of the two values. Java's Math class has no big() or compareMax().":
        "O Math.max(a, b) devolve o maior dos dois valores. A classe Math do Java não tem big() nem compareMax().",
    "Which keyword starts a two-way decision?":
        "Que palavra-chave inicia uma decisão de dois caminhos?",
    "if (with an optional else) runs code only when a condition is true. while and for repeat code, and switch picks among many options.":
        "O if (com else opcional) corre código só quando uma condição é verdadeira. O while e o for repetem código, e o switch escolhe entre muitas opções.",
    "a is 5 and b is 3, so a > b compares 5 with 3 and gives true.":
        "a é 5 e b é 3, por isso a > b compara 5 com 3 e dá verdadeiro.",
    "a is 5 and b is 3, so a < b compares 5 with 3 and gives false.":
        "a é 5 e b é 3, por isso a < b compara 5 com 3 e dá falso.",
    "n = 8, so n % 2 == 0 is true and the first block prints Even.":
        "n = 8, por isso n % 2 == 0 é verdadeiro e o primeiro bloco imprime Even.",
    "n = 13, so n % 2 == 0 is false and the Odd block runs.":
        "n = 13, por isso n % 2 == 0 é falso e corre o bloco Odd.",
    "n = 0, so n % 2 == 0 is true and the Even block runs.":
        "n = 0, por isso n % 2 == 0 é verdadeiro e corre o bloco Even.",
    "With score = 75, what does the program print?":
        "Com score = 75, o que imprime o programa?",
    "score = 75 is at least 60, so the first branch prints Pass.":
        "score = 75 é pelo menos 60, por isso o primeiro ramo imprime Pass.",
    "With score = 59, what does the program print?":
        "Com score = 59, o que imprime o programa?",
    "score = 59 is below 60, so the else branch prints Fail.":
        "score = 59 é abaixo de 60, por isso o ramo else imprime Fail.",
    "Which operator compares two values for equality in Java?":
        "Que operador compara dois valores para igualdade em Java?",
    "What happens if you write if (x = 5) in Java?":
        "O que acontece se escreveres if (x = 5) em Java?",
    "It always runs": "Corre sempre",
    "It never runs": "Nunca corre",
    "With int b = 5, what does b > 3 ? a : c return?":
        "Com int b = 5, o que devolve b > 3 ? a : c?",
    "With int b = 2, what does b > 3 ? a : c return?":
        "Com int b = 2, o que devolve b > 3 ? a : c?",
    "The ternary picks the first branch when the condition is true, else the second.":
        "O ternário escolhe o primeiro ramo quando a condição é verdadeira; senão, o segundo.",
    "With boolean a = true, b = true, what is a && b?":
        "Com boolean a = true, b = true, quanto vale a && b?",
    "With boolean a = false, b = true, what is a && b?":
        "Com boolean a = false, b = true, quanto vale a && b?",
    "With boolean a = true, b = false, what is a || b?":
        "Com boolean a = true, b = false, quanto vale a || b?",
    "With boolean a = false, b = false, what is a || b?":
        "Com boolean a = false, b = false, quanto vale a || b?",
    "Reverses a boolean": "Inverte um booleano",
    "Compares two values": "Compara dois valores",
    "How do you compare the contents of two Java strings?":
        "Como comparas o conteúdo de duas strings em Java?",
    "equals compares the characters of the two strings; == would compare references.":
        "O equals compara os caracteres das duas strings; o == compararia referências.",
    "Which statement exits a switch case cleanly?":
        "Que instrução sai de um case do switch de forma limpa?",
    "break leaves the switch so the following cases are skipped.":
        "O break sai do switch, por isso os cases seguintes são ignorados.",
    "Both sides are always evaluated": "Os dois lados são sempre avaliados",
    "With boolean flag = false, what is !flag?":
        "Com boolean flag = false, quanto vale !flag?",
    "! reverses a boolean: not false is true.":
        "O ! inverte um booleano: não falso é verdadeiro.",
    "score = 95 satisfies score >= 90 first, so A is printed.":
        "score = 95 satisfaz score >= 90 primeiro, por isso imprime-se A.",
    "The labels are swapped: even numbers are reported as odd and the other way round. Repair the condition.":
        "As etiquetas estão trocadas: os pares são dados como ímpares e vice-versa. Corrige a condição.",

    # ---- Python ----
    "What does n % 2 == 0 mean?": "O que significa n % 2 == 0?",
    "Check the remainder that an even number leaves.":
        "Verifica o resto que um número par deixa.",
    "An even number always satisfies which condition?":
        "Que condição satisfaz sempre um número par?",
    "An even number leaves a remainder of 0 when divided by 2; an odd number leaves 1.":
        "Um número par deixa resto 0 quando dividido por 2; um ímpar deixa 1.",
    "Which built-in function returns the largest of its arguments?":
        "Que função incluída devolve o maior dos seus argumentos?",
    "max() returns the biggest value passed to it. There is no largest(), top() or biggest() built-in in Python.":
        "O max() devolve o maior valor que lhe passas. Em Python não há largest(), top() nem biggest().",
    "With a = 5 and b = 3, what is the truth value of a > b?":
        "Com a = 5 e b = 3, qual é o valor lógico de a > b?",
    "It raises an error": "Levanta um erro",
    "Comparing 5 > 3 gives true, so the truth value is True.":
        "Comparar 5 > 3 dá verdadeiro, por isso o valor lógico é True.",
    "With a = 5 and b = 3, what is the truth value of a < b?":
        "Com a = 5 e b = 3, qual é o valor lógico de a < b?",
    "Comparing 5 < 3 gives false, so the truth value is False.":
        "Comparar 5 < 3 dá falso, por isso o valor lógico é False.",
    "With a = 5 and b = 5, what is the truth value of a >= b?":
        "Com a = 5 e b = 5, qual é o valor lógico de a >= b?",
    "Comparing 5 >= 5 gives true, so the truth value is True.":
        "Comparar 5 >= 5 dá verdadeiro, por isso o valor lógico é True.",
    "With a = 3 and b = 5, what is the truth value of a <= b?":
        "Com a = 3 e b = 5, qual é o valor lógico de a <= b?",
    "Comparing 3 <= 5 gives true, so the truth value is True.":
        "Comparar 3 <= 5 dá verdadeiro, por isso o valor lógico é True.",
    "== compares two values for equality and gives True or False.":
        "O == compara dois valores para igualdade e dá True ou False.",
    "If n = 8, what does this print?": "Se n = 8, o que imprime isto?",
    "If n = 13, what does this print?": "Se n = 13, o que imprime isto?",
    "If n = 0, what does this print?": "Se n = 0, o que imprime isto?",
    "If n = 7, what does this print?": "Se n = 7, o que imprime isto?",
    "n = 8, so n % 2 == 0 is True and the Even branch runs.":
        "n = 8, por isso n % 2 == 0 é True e corre o ramo Even.",
    "n = 13, so n % 2 == 0 is False and the Odd branch runs.":
        "n = 13, por isso n % 2 == 0 é False e corre o ramo Odd.",
    "n = 0, so n % 2 == 0 is True and the Even branch runs.":
        "n = 0, por isso n % 2 == 0 é True e corre o ramo Even.",
    "n = 7, so n % 2 == 0 is False and the Odd branch runs.":
        "n = 7, por isso n % 2 == 0 é False e corre o ramo Odd.",
    "score = 75 satisfies score >= 60, so the Pass branch runs.":
        "score = 75 satisfaz score >= 60, por isso corre o ramo Pass.",
    "score = 59 fails score >= 60, so the Fail branch runs.":
        "score = 59 falha score >= 60, por isso corre o ramo Fail.",
    "With score = 60, what does the program print?":
        "Com score = 60, o que imprime o programa?",
    "score = 60 satisfies score >= 60, so the Pass branch runs.":
        "score = 60 satisfaz score >= 60, por isso corre o ramo Pass.",
    "With b = 5, what does the expression a if b > 3 else c evaluate to?":
        "Com b = 5, a quanto dá a expressão a if b > 3 else c?",
    "The condition b > 3 is true (b is 5), so the expression yields a.":
        "A condição b > 3 é verdadeira (b é 5), por isso a expressão dá a.",
    "With b = 2, what does the expression a if b > 3 else c evaluate to?":
        "Com b = 2, a quanto dá a expressão a if b > 3 else c?",
    "The condition b > 3 is false (b is 2), so the expression yields c.":
        "A condição b > 3 é falsa (b é 2), por isso a expressão dá c.",
    "With b = 9, what does the expression x if x % 3 == 0 else y evaluate to?":
        "Com b = 9, a quanto dá a expressão x if x % 3 == 0 else y?",
    "The condition b % 3 == 0 is true (b is 9), so the expression yields x.":
        "A condição b % 3 == 0 é verdadeira (b é 9), por isso a expressão dá x.",
    "What is the result of 5 and 3?": "Qual é o resultado de 5 and 3?",
    "and gives True only when both values are truthy.":
        "O and dá True só quando os dois valores são verdadeiros.",
    "What is the result of 0 and 3?": "Qual é o resultado de 0 and 3?",
    "What is the result of 5 or 0?": "Qual é o resultado de 5 or 0?",
    "or gives True when at least one value is truthy.":
        "O or dá True quando pelo menos um valor é verdadeiro.",
    "What is the result of 0 or 0?": "Qual é o resultado de 0 or 0?",
    "What does the expression not 0 evaluate to in Python?":
        "A quanto dá a expressão not 0 em Python?",
    "0 is falsy, so \"not 0\" is True.": "0 é falso, por isso \"not 0\" é True.",
    "With x = 5, what is the value of x > 0?":
        "Com x = 5, qual é o valor de x > 0?",
    "Comparing 5 > 0 gives true, so the value is True.":
        "Comparar 5 > 0 dá verdadeiro, por isso o valor é True.",
    "With x = 50, what is the value of x > 0?":
        "Com x = 50, qual é o valor de x > 0?",
    "Comparing 50 > 0 gives True, since 50 is greater than 0.":
        "Comparar 50 > 0 dá True, porque 50 é maior do que 0.",
    "With x = 0, what is the value of x > 0?": "Com x = 0, qual é o valor de x > 0?",
    "Comparing 0 > 0 gives false, so the value is False.":
        "Comparar 0 > 0 dá falso, por isso o valor é False.",
    "What is the value of bool(0)?": "Qual é o valor de bool(0)?",
    "bool() is True for non-zero numbers and non-empty strings; here that gives False.":
        "O bool() dá True para números diferentes de zero e strings não vazias; aqui dá False.",
    "What is the value of bool(\"hello\")?": "Qual é o valor de bool(\"hello\")?",
    "A non-empty string is truthy, so bool(\"hello\") is True.":
        "Uma string não vazia é verdadeira, por isso bool(\"hello\") é True.",
    "With x = 4, what does this print?": "Com x = 4, o que imprime isto?",
    "With x = 6, what does this print?": "Com x = 6, o que imprime isto?",
    "With x = 11, what does this print?": "Com x = 11, o que imprime isto?",
    "x = 4, so x >= 5 is False and the Out of range branch runs.":
        "x = 4, por isso x >= 5 é False e corre o ramo Out of range.",
    "x = 6 is between 5 and 10, so the In range branch runs.":
        "x = 6 está entre 5 e 10, por isso corre o ramo In range.",
    "x = 11 is greater than 10, so the Out of range branch runs.":
        "x = 11 é maior do que 10, por isso corre o ramo Out of range.",

    # ---- Rust ----
    "Branch with if, match and Option; compare values without truthiness.":
        "Ramos com if, match e Option; compara valores sem conversões implícitas para verdadeiro/falso.",
    "Read an integer and print even if it is divisible by two, otherwise print odd.":
        "Lê um inteiro e imprime even se for divisível por dois; caso contrário, imprime odd.",
    "The remainder operator is %.": "O operador de resto é %.",
    "Compare the remainder with zero using ==.":
        "Compara o resto com zero usando ==.",
    "Read three integers, one per line, and print the largest one.":
        "Lê três inteiros, um por linha, e imprime o maior.",
    "You can use if / else if / else or the max method.":
        "Podes usar if / else if / else ou o método max.",
    "Print only the number, not a sentence.": "Imprime só o número, não uma frase.",
    "Grade Bucket": "Escalões de Nota",
    "Read a score from 0 to 100 and print A for 90 or more, B for 70 or more, otherwise C.":
        "Lê uma nota de 0 a 100 e imprime A para 90 ou mais, B para 70 ou mais; caso contrário, C.",
    "Check the highest band first.": "Verifica primeiro o escalão mais alto.",
    "Use else if for the remaining bands.":
        "Usa else if para os restantes escalões.",
    "The labels are inverted. Repair the condition so even numbers print even.":
        "As etiquetas estão trocadas. Corrige a condição para os pares imprimirem even.",
    "What type must the condition of an if expression have?":
        "Que tipo tem de ter a condição de uma expressão if?",
    "Any type": "Qualquer tipo",
    "Rust has no truthiness: conditions must be exactly true or false.":
        "O Rust não tem valores implícitos de verdadeiro/falso: as condições têm de ser exatamente true ou false.",
    "Why is if called an expression in Rust?":
        "Porque é que o if é chamado expressão em Rust?",
    "It can produce a value": "Pode produzir um valor",
    "It always loops": "Faz sempre um ciclo",
    "It declares a function": "Declara uma função",
    "It returns a Result": "Devolve um Result",
    "The value of the branch taken can be bound to a name, provided all branches have the same type.":
        "O valor do ramo escolhido pode ligar-se a um nome, desde que todos os ramos tenham o mesmo tipo.",
    "Which operator means logical AND?": "Que operador significa AND lógico?",
    "&& short-circuits: the right side is evaluated only when the left side is true.":
        "O && faz curto-circuito: o lado direito só é avaliado quando o esquerdo é verdadeiro.",
    "What is the value of !true?": "Qual é o valor de !true?",
    "The unary ! negates a boolean value.": "O ! unário nega um valor booleano.",
    "What does it mean that match is exhaustive?":
        "O que significa que um match é exaustivo?",
    "All arms must return the same number": "Todos os braços têm de devolver o mesmo número",
    "It must have at least ten arms": "Tem de ter pelo menos dez braços",
    "It can only match numbers": "Só pode comparar números",
    "Every possible value must be covered": "Todos os valores possíveis têm de estar cobertos",
    "The compiler checks that some arm handles every value of the scrutinee's type.":
        "O compilador verifica que algum braço trata cada valor do tipo em análise.",
    "What does the _ arm in a match do?": "O que faz o braço _ num match?",
    "Matches any remaining value": "Corresponde a qualquer valor restante",
    "Matches only zero": "Corresponde só a zero",
    "Declares a variable": "Declara uma variável",
    "The wildcard pattern catches everything not handled by earlier arms.":
        "O padrão curinga apanha tudo o que os braços anteriores não trataram.",
    "What does if let Some(x) = opt do?": "O que faz if let Some(x) = opt?",
    "Always runs the block": "Corre sempre o bloco",
    "Runs the block only when opt contains a value":
        "Corre o bloco só quando opt contém um valor",
    "Unwraps and panics on None": "Desembrulha e entra em pânico com None",
    "Compares two options": "Compara duas opções",
    "if let matches a single pattern and ignores all other cases.":
        "O if let compara um único padrão e ignora todos os outros casos.",
    "Which variants does Option<T> have?": "Que variantes tem Option<T>?",
    "True and False": "True e False",
    "Left and Right": "Left e Right",
    "Option models an optional value; Result models an operation that can fail.":
        "O Option representa um valor opcional; o Result representa uma operação que pode falhar.",
    "What is the difference between == and =?": "Qual é a diferença entre == e =?",
    "Both assign": "Os dois atribuem",
    "Both compare": "Os dois comparam",
    "== declares a constant": "O == declara uma constante",
    "== compares, = assigns": "O == compara, o = atribui",
    "Using a single equals in a condition is a type error because assignment is not a boolean expression.":
        "Usar um só igual numa condição é um erro de tipo, porque a atribuição não é uma expressão booleana.",
    "Which comparison means strictly greater than?":
        "Que comparação significa estritamente maior do que?",
    "Rust uses the familiar operators <, >, <=, >=, == and != for comparisons.":
        "O Rust usa os operadores habituais <, >, <=, >=, == e != nas comparações.",
    "What is a match guard?": "O que é uma guarda de match?",
    "A second match inside an arm": "Um segundo match dentro de um braço",
    "An extra if condition on an arm": "Uma condição if extra num braço",
    "A default arm": "Um braço por omissão",
    "A loop around the match": "Um ciclo à volta do match",
    "A guard such as Some(x) if x > 0 refines a pattern before the arm is selected.":
        "Uma guarda como Some(x) if x > 0 refina o padrão antes de o braço ser escolhido.",
    "What does the matches! macro return?": "O que devolve a macro matches!?",
    "An Option": "Um Option",
    "A Result": "Um Result",
    "The matched value": "O valor comparado",
    "matches! is a compact way to test whether a value fits a pattern.":
        "O matches! é uma forma compacta de testar se um valor encaixa num padrão.",
    "What happens when .unwrap() is called on None?":
        "O que acontece quando se chama .unwrap() sobre None?",
    "It returns zero": "Devolve zero",
    "It returns another Option": "Devolve outro Option",
    "It compiles with an error": "Compila com um erro",
    "The program panics": "O programa entra em pânico",
    "unwrap assumes the success case and panics otherwise, so it should be avoided where failure is expected.":
        "O unwrap assume o caso de sucesso e entra em pânico nos restantes, por isso deve evitar-se quando a falha é esperada.",
    "What does .unwrap_or(0) do on an Option<i32>?":
        "O que faz .unwrap_or(0) num Option<i32>?",
    "Returns the contained value or 0": "Devolve o valor contido ou 0",
    "Always returns 0": "Devolve sempre 0",
    "Panics on None": "Entra em pânico com None",
    "Returns an Option": "Devolve um Option",
    "unwrap_or supplies a default value for the None case.":
        "O unwrap_or fornece um valor por omissão para o caso None.",
    "Why is if 1 invalid in Rust?": "Porque é que if 1 é inválido em Rust?",
    "1 is too small": "1 é demasiado pequeno",
    "Integers are not booleans": "Os inteiros não são booleanos",
    "if needs braces on the same line": "O if precisa de chavetas na mesma linha",
    "Numbers must be cast first": "Os números têm de ser convertidos primeiro",
    "There is no implicit conversion from numbers to bool in conditions.":
        "Não há conversão implícita de números para bool nas condições.",
    "Which construct checks several conditions in order?":
        "Que construção verifica várias condições por ordem?",
    "An else if chain evaluates its conditions top to bottom and runs the first matching block.":
        "Uma cadeia de else if avalia as condições de cima para baixo e corre o primeiro bloco que corresponde.",
    "What usually separates match arms?":
        "O que separa normalmente os braços de um match?",
    "A comma": "Uma vírgula",
    "Arms are expressions separated by commas; an arm with a block may omit the trailing comma.":
        "Os braços são expressões separadas por vírgulas; um braço com bloco pode omitir a vírgula final.",
    "What must be true about the branches of an if expression used as a value?":
        "O que tem de ser verdade nos ramos de uma expressão if usada como valor?",
    "They must have the same type": "Têm de ter o mesmo tipo",
    "They must all be numbers": "Têm de ser todos números",
    "They must all be empty": "Têm de ser todos vazios",
    "They must contain a return": "Têm de conter um return",
    "Type checking requires one common type for the value produced by every branch.":
        "A verificação de tipos exige um tipo comum para o valor produzido por cada ramo.",
    "What changes when you add a semicolon after an if expression?":
        "O que muda se puseres um ponto e vírgula depois de uma expressão if?",
    "It returns the branch value": "Devolve o valor do ramo",
    "The expression becomes a statement yielding ()":
        "A expressão torna-se uma instrução que dá ()",
    "It skips the else branch": "Salta o ramo else",
    "It causes a compile error": "Provoca um erro de compilação",
    "A trailing semicolon discards the value and turns the expression into a unit-valued statement.":
        "Um ponto e vírgula no fim descarta o valor e transforma a expressão numa instrução de valor unit.",
    "What does a.cmp(b) return?": "O que devolve a.cmp(b)?",
    "The difference": "A diferença",
    "An Ordering value": "Um valor Ordering",
    "Ord::cmp returns Less, Equal or Greater and is the basis for sorting.":
        "O Ord::cmp devolve Less, Equal ou Greater e é a base da ordenação.",
    "What does a <= b mean?": "O que significa a <= b?",
    "a is not equal to b": "a não é igual a b",
    "a is greater than b": "a é maior do que b",
    "a is assigned to b": "a é atribuído a b",
    "a is less than or equal to b": "a é menor ou igual a b",
    "The <= operator combines less-than and equality.":
        "O operador <= combina o menor-que com a igualdade.",
    "What is a nested if?": "O que é um if aninhado?",
    "An if inside another if": "Um if dentro de outro if",
    "Two ifs in different files": "Dois if em ficheiros diferentes",
    "An if after a loop": "Um if depois de um ciclo",
    "An if with no else": "Um if sem else",
    "Nesting lets you refine a condition, though a match or guard is often clearer.":
        "O aninhamento deixa-te refinar uma condição, embora um match ou uma guarda sejam muitas vezes mais claros.",
    "Can characters be compared with < in Rust?":
        "Os caracteres podem comparar-se com < em Rust?",
    "No, only with ==": "Não, só com ==",
    "Yes, by Unicode scalar value": "Sim, pelo valor escalar Unicode",
    "Only inside a match": "Só dentro de um match",
    "Only with a crate": "Só com uma crate",
    "char implements Ord, so comparisons follow Unicode code point order.":
        "O char implementa Ord, por isso as comparações seguem a ordem dos pontos de código Unicode.",
    "Can two Strings be compared with ==?": "Duas String podem comparar-se com ==?",
    "No, only pointers": "Não, só ponteiros",
    "Only after parsing": "Só depois de fazer parse",
    "Yes, by content": "Sim, pelo conteúdo",
    "Only with cmp_str": "Só com cmp_str",
    "String implements PartialEq by value, unlike languages where == compares object identity.":
        "A String implementa PartialEq por valor, ao contrário de linguagens em que o == compara a identidade do objeto.",
    "What values can a match on a bool have?":
        "Que valores pode ter um match sobre um bool?",
    "yes and no": "yes e no",
    "Any integer": "Qualquer inteiro",
    "true and false": "true e false",
    "Matching on a bool needs two arms, or one arm plus a wildcard.":
        "Um match sobre bool precisa de dois braços, ou de um braço mais um curinga.",
    "What does if let else provide?": "O que fornece o else num if let?",
    "A fallback when the pattern does not match":
        "Uma alternativa quando o padrão não corresponde",
    "A second condition": "Uma segunda condição",
    "A loop": "Um ciclo",
    "A compile-time assertion": "Uma asserção em tempo de compilação",
    "The else block runs when the pattern fails, which is useful with Option and Result.":
        "O bloco else corre quando o padrão falha, o que dá jeito com Option e Result.",
    "What does the pattern 1..=5 match?": "A que corresponde o padrão 1..=5?",
    "Only 1 and 5": "Só 1 e 5",
    "Any integer from 1 through 5": "Qualquer inteiro de 1 a 5",
    "Numbers above 5": "Números acima de 5",
    "The length of a range": "O comprimento de um intervalo",
    "An inclusive range pattern covers both endpoints.":
        "Um padrão de intervalo inclusivo cobre os dois extremos.",
    "What does Option::is_some() return?": "O que devolve Option::is_some()?",
    "The contained value": "O valor contido",
    "An iterator": "Um iterador",
    "true when the option holds a value": "true quando a opção tem um valor",
    "The number of variants": "O número de variantes",
    "Predicates such as is_some and is_none avoid unwrapping just to test the case.":
        "Predicados como is_some e is_none evitam desembrulhar só para testar o caso.",
    "How does expect differ from unwrap?": "Em que difere o expect do unwrap?",
    "expect never panics": "O expect nunca entra em pânico",
    "expect returns a Result": "O expect devolve um Result",
    "expect only works on Result": "O expect só funciona com Result",
    "expect adds a custom panic message":
        "O expect acrescenta uma mensagem de pânico própria",
    "Both panic on the failure case; expect includes your message in the panic output.":
        "Os dois entram em pânico no caso de falha; o expect inclui a tua mensagem na saída do pânico.",
    "Why does && short-circuit?": "Porque é que o && faz curto-circuito?",
    "The right side is skipped when the left side decides the result":
        "O lado direito é saltado quando o esquerdo decide o resultado",
    "It evaluates both sides in reverse": "Avalia os dois lados ao contrário",
    "It converts values to integers": "Converte valores em inteiros",
    "It always evaluates twice": "Avalia sempre duas vezes",
    "Short-circuiting avoids unnecessary work and prevents errors such as indexing after a failed bounds check.":
        "O curto-circuito evita trabalho desnecessário e previne erros como indexar depois de uma verificação de limites falhada.",
}
