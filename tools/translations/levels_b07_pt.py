"""Traducoes do nivel 7 (funcoes e ambito) nos cinco ficheiros de lingua.

Enunciados com codigo entram pela primeira linha; o codigo fica intacto.
"""

STRINGS = {
    # ---- nivel 7: meta ----
    "Functions & Scope": "Funções e Âmbito",
    "Reuse code through functions: parameters, return values, local scope and the call stack.":
        "Reutiliza código com funções: parâmetros, valores de retorno, âmbito local e a pilha de chamadas.",
    "Read a width and a height on one line. Define a function area(w, h) that returns w * h and print its result.":
        "Lê uma largura e uma altura na mesma linha. Define uma função area(w, h) que devolve w * h e imprime o resultado.",
    "A function can return an expression directly.":
        "Uma função pode devolver uma expressão diretamente.",
    "Call the function with the two values you read.":
        "Chama a função com os dois valores que leste.",
    "Greet Function": "Função de Saudação",
    "Read one name. Define a function greet(name) that returns Hello, <name>! and print what it returns.":
        "Lê um nome. Define uma função greet(name) que devolve Hello, <name>! e imprime o que ela devolve.",
    "Return the text, do not print inside the function.":
        "Devolve o texto; não imprimas dentro da função.",
    "The caller prints the returned value.": "Quem chama imprime o valor devolvido.",
    "Max Function": "Função do Máximo",
    "Read two integers. Define a function maxOf(a, b) that returns the larger one and print its result.":
        "Lê dois inteiros. Define uma função maxOf(a, b) que devolve o maior e imprime o resultado.",
    "Compare the two parameters inside the function.":
        "Compara os dois parâmetros dentro da função.",
    "When they are equal, either value is fine.":
        "Quando são iguais, qualquer dos valores serve.",

    # ---- C++ ----
    "In C++, what does const on a parameter (e.g. const std::string& s) promise?":
        "Em C++, o que promete o const num parâmetro (por exemplo, const std::string& s)?",
    "That s will not be modified inside the function":
        "Que s não será modificado dentro da função",
    "That s is a copy": "Que s é uma cópia",
    "That s cannot be read": "Que s não pode ser lido",
    "That the function returns const": "Que a função devolve const",
    "const documents and enforces read-only access; with & it also avoids a copy.":
        "O const documenta e impõe acesso só de leitura; com o & também evita uma cópia.",
    "What is an argument?": "O que é um argumento?",
    "The name declared in the definition": "O nome declarado na definição",
    "The value passed to a function when it is called":
        "O valor passado a uma função quando é chamada",
    "The value a function returns": "O valor que uma função devolve",
    "A variable outside every function": "Uma variável fora de todas as funções",
    "The definition declares parameters; each call supplies arguments.":
        "A definição declara parâmetros; cada chamada fornece argumentos.",
    "What does the return statement do?": "O que faz a instrução return?",
    "Prints the value to the console": "Imprime o valor na consola",
    "Restarts the function": "Reinicia a função",
    "Ends the function and hands a value back to the caller":
        "Termina a função e devolve um valor a quem a chamou",
    "Declares a new variable": "Declara uma nova variável",
    "return leaves immediately, even from the middle of a loop.":
        "O return sai de imediato, mesmo do meio de um ciclo.",
    "What does a function return in Python when it has no return statement?":
        "O que devolve uma função em Python quando não tem instrução return?",
    "Nothing - the call is an error": "Nada — a chamada dá erro",
    "Python functions always return something; without return it is None.":
        "As funções de Python devolvem sempre algo; sem return é None.",
    "In C#, Java and C++, what return type does a function that returns nothing declare?":
        "Em C#, Java e C++, que tipo de retorno declara uma função que não devolve nada?",
    "void means: the function performs work but hands back no value.":
        "O void significa: a função faz trabalho mas não devolve valor.",
    "What is local scope?": "O que é o âmbito local?",
    "Every name is visible everywhere": "Todos os nomes são visíveis em todo o lado",
    "Names declared inside a function are only visible there":
        "Os nomes declarados dentro de uma função só aí são visíveis",
    "Variables are shared by all functions": "As variáveis são partilhadas por todas as funções",
    "Only the first function can use them": "Só a primeira função os pode usar",
    "Each call gets its own locals; they disappear when the call ends.":
        "Cada chamada tem as suas variáveis locais; desaparecem quando a chamada termina.",
    "Can code outside a function read a variable declared inside it?":
        "O código fora de uma função pode ler uma variável declarada dentro dela?",
    "Yes, always": "Sim, sempre",
    "Only if it was assigned first": "Só se foi atribuída primeiro",
    "No - the name is out of scope there": "Não — o nome está fora do âmbito aí",
    "Only in Python": "Só em Python",
    "Locals live inside the call's frame.":
        "As variáveis locais vivem no frame da chamada.",
    "What is a global variable?": "O que é uma variável global?",
    "A variable that never changes": "Uma variável que nunca muda",
    "A variable inside main only": "Uma variável só dentro do main",
    "A variable declared outside every function":
        "Uma variável declarada fora de todas as funções",
    "Globals are visible to every function, which is exactly why they are risky.":
        "As globais são visíveis para todas as funções, e é exatamente por isso que são arriscadas.",
    "What does shadowing mean?": "O que significa shadowing?",
    "A local name hides an outer (or global) one with the same name":
        "Um nome local esconde outro nome exterior (ou global) com o mesmo nome",
    "Two functions with the same name": "Duas funções com o mesmo nome",
    "A variable assigned twice": "Uma variável atribuída duas vezes",
    "Deleting a variable": "Apagar uma variável",
    "Inside the function you see the local one; outside the global one.":
        "Dentro da função vês o local; fora, o global.",
    "When a function modifies a global variable, what is that called?":
        "Quando uma função altera uma variável global, como se chama a isso?",
    "A return value": "Um valor de retorno",
    "A side effect": "Um efeito secundário",
    "A parameter": "Um parâmetro",
    "A pure function": "Uma função pura",
    "Anything a function changes outside itself is a side effect.":
        "Tudo o que uma função muda fora dela é um efeito secundário.",
    "What is a pure function?": "O que é uma função pura?",
    "A function with no parameters": "Uma função sem parâmetros",
    "A function that only prints": "Uma função que só imprime",
    "One that returns the same result for the same arguments and changes nothing outside":
        "Uma que devolve o mesmo resultado para os mesmos argumentos e não muda nada fora",
    "A function that calls another one": "Uma função que chama outra",
    "Pure functions are easy to test and reason about.":
        "As funções puras são fáceis de testar e de analisar.",
    "What is the call stack?": "O que é a pilha de chamadas?",
    "A list of every function ever written": "Uma lista de todas as funções já escritas",
    "The order in which lines run inside one function":
        "A ordem em que as linhas correm dentro de uma função",
    "The queue of events in the app": "A fila de eventos da aplicação",
    "The stack of active function calls, each with its own local variables":
        "A pilha de chamadas ativas, cada uma com as suas variáveis locais",
    "Each call pushes a frame; returning pops it.":
        "Cada chamada empilha um frame; o retorno retira-o.",
    "What happens when a function calls itself?":
        "O que acontece quando uma função se chama a si própria?",
    "Recursion - each call gets a new frame": "Recursão — cada chamada tem um novo frame",
    "It runs forever, always": "Corre para sempre, sempre",
    "It reuses the same variables": "Reutiliza as mesmas variáveis",
    "It is an error in every language": "É um erro em todas as linguagens",
    "The same code runs with new parameter values.":
        "O mesmo código corre com novos valores nos parâmetros.",
    "In C++, what is a function pointer?": "Em C++, o que é um ponteiro para função?",
    "A variable that stores the address of a function and can call it":
        "Uma variável que guarda o endereço de uma função e a pode chamar",
    "A pointer to a local variable inside a function":
        "Um ponteiro para uma variável local dentro de uma função",
    "A function that returns a pointer": "Uma função que devolve um ponteiro",
    "A reference to a class method": "Uma referência a um método de classe",
    "It lets you choose the function at runtime, e.g. for callbacks.":
        "Deixa-te escolher a função em execução, por exemplo para callbacks.",
    "What causes a stack overflow?": "O que causa um stack overflow?",
    "Too many variables in total": "Demasiadas variáveis no total",
    "A loop that runs once": "Um ciclo que corre uma vez",
    "Too many nested calls, e.g. recursion without a base case":
        "Demasiadas chamadas encadeadas, por exemplo recursão sem caso base",
    "A missing semicolon": "Um ponto e vírgula em falta",
    "The stack has a fixed size.": "A pilha tem um tamanho fixo.",
    "What does pass by value mean?": "O que significa passagem por valor?",
    "The function receives the caller's variable itself":
        "A função recebe a própria variável de quem chama",
    "The argument cannot be read": "O argumento não pode ser lido",
    "Only numbers can be passed": "Só se podem passar números",
    "The function receives a copy of the argument":
        "A função recebe uma cópia do argumento",
    "Assigning to the parameter does not change the caller's variable.":
        "Atribuir ao parâmetro não muda a variável de quem chama.",
    "Why can a function still change a list passed as an argument?":
        "Porque é que uma função ainda pode alterar uma lista passada como argumento?",
    "The copied value is a reference to the same list, so mutating it is visible outside":
        "O valor copiado é uma referência à mesma lista, por isso alterá-la vê-se fora",
    "Lists are passed by name": "As listas passam-se pelo nome",
    "Because lists are global": "Porque as listas são globais",
    "It cannot - lists are always copied deeply":
        "Não pode — as listas são sempre copiadas em profundidade",
    "The reference is copied, not the elements.":
        "Copia-se a referência, não os elementos.",
    "What is a function signature?": "O que é a assinatura de uma função?",
    "The first line of its body": "A primeira linha do corpo",
    "Its name plus its parameter types (and return type)":
        "O seu nome, os tipos dos parâmetros (e o tipo de retorno)",
    "The value it returns": "O valor que devolve",
    "Its comments": "Os seus comentários",
    "Callers only need the signature.": "Quem chama só precisa da assinatura.",
    "What is an early return?": "O que é um retorno antecipado?",
    "Returning from main": "Voltar do main",
    "A return inside a loop that runs after it ends":
        "Um return dentro de um ciclo que corre depois de ele acabar",
    "Leaving a function before its last statement":
        "Sair da função antes da última instrução",
    "Returning a default value": "Devolver um valor por omissão",
    "It is often used to handle edge cases first.":
        "Usa-se muitas vezes para tratar primeiro os casos limite.",
    "What is a higher-order function?": "O que é uma função de ordem superior?",
    "A function with many parameters": "Uma função com muitos parâmetros",
    "A function defined inside a class": "Uma função definida dentro de uma classe",
    "A recursive function": "Uma função recursiva",
    "A function that takes or returns another function":
        "Uma função que recebe ou devolve outra função",
    "Sort with a comparator is a classic example.":
        "Ordenar com um comparador é um exemplo clássico.",
    "In C++, what is the capture list of a lambda for?":
        "Em C++, para que serve a lista de captura de um lambda?",
    "It decides which outer variables the lambda can use":
        "Decide que variáveis exteriores o lambda pode usar",
    "It lists the lambda parameters": "Lista os parâmetros do lambda",
    "It declares the return type": "Declara o tipo de retorno",
    "It names the lambda": "Dá nome ao lambda",
    "[x] captures x by value, [&x] by reference, [=] and [&] capture everything.":
        "[x] captura x por valor, [&x] por referência, [=] e [&] capturam tudo.",
    "Why split code into functions?": "Porque dividir o código em funções?",
    "To make the program shorter at any cost":
        "Para tornar o programa mais curto a qualquer custo",
    "Reuse, readability and easier testing":
        "Reutilização, legibilidade e testes mais fáceis",
    "Because loops are forbidden": "Porque os ciclos são proibidos",
    "To avoid variables": "Para evitar variáveis",
    "Small named pieces are easier to understand and verify.":
        "Peças pequenas com nome são mais fáceis de entender e verificar.",
    "If f(x) = x + 1, what is f(f(1))?": "Se f(x) = x + 1, quanto é f(f(1))?",
    "The inner call returns 2, then the outer call returns 3.":
        "A chamada interior devolve 2 e a exterior devolve 3.",
    "What happens when a function hits return inside a loop?":
        "O que acontece quando uma função encontra return dentro de um ciclo?",
    "Only the loop ends": "Só o ciclo termina",
    "The loop restarts": "O ciclo reinicia",
    "The return is ignored": "O return é ignorado",
    "It exits the loop and the function at once":
        "Sai do ciclo e da função ao mesmo tempo",
    "return leaves both the loop and the function at once; break would only leave the loop.":
        "O return sai do ciclo e da função ao mesmo tempo; o break só sairia do ciclo.",
    "Can C++ overload functions with the same name but different parameter types?":
        "O C++ pode sobrecarregar funções com o mesmo nome e tipos de parâmetros diferentes?",
    "No, names must be unique": "Não, os nomes têm de ser únicos",
    "Only member functions": "Só funções membro",
    "Only if the return types differ": "Só se os tipos de retorno diferirem",
    "The overload is chosen from the argument types.":
        "A sobrecarga é escolhida pelos tipos dos argumentos.",
    "Can C++ give a parameter a default value, e.g. int f(int a, int b = 2)?":
        "O C++ pode dar um valor por omissão a um parâmetro, por exemplo int f(int a, int b = 2)?",
    "No, use overloads instead": "Não, usa sobrecargas",
    "Only in classes": "Só em classes",
    "Only for main": "Só no main",
    "Defaults must come after the non-default parameters.":
        "Os valores por omissão têm de vir depois dos parâmetros sem omissão.",
    "The program does not link": "O programa não liga",
    "A reference parameter aliases the caller's variable.":
        "Um parâmetro por referência é um alias da variável de quem chama.",
    "6 - int parameters are references by default":
        "6 — os parâmetros int são referências por omissão",
    "Without & the parameter is a copy.": "Sem o & o parâmetro é uma cópia.",
    "Undefined behaviour - falling off a non-void function":
        "Comportamento indefinido — sair de uma função não-void sem return",
    "C++ does not check all paths, but the result is undefined.":
        "O C++ não verifica todos os caminhos, mas o resultado é indefinido.",
    "What is a function prototype?": "O que é um protótipo de função?",
    "The first call of the function": "A primeira chamada da função",
    "A declaration of the signature before the definition":
        "Uma declaração da assinatura antes da definição",
    "A function without parameters": "Uma função sem parâmetros",
    "The return value of main": "O valor de retorno do main",
    "It lets code call a function defined later.":
        "Deixa o código chamar uma função definida mais adiante.",

    # ---- C# ----
    "In C#, what does the ref keyword do to a parameter?":
        "Em C#, o que faz a palavra-chave ref a um parâmetro?",
    "Passes the caller variable by reference, so changes are visible outside":
        "Passa a variável de quem chama por referência, por isso as mudanças vêem-se fora",
    "Copies the value twice": "Copia o valor duas vezes",
    "Makes the parameter optional": "Torna o parâmetro opcional",
    "Returns the value to the caller": "Devolve o valor a quem chama",
    "ref requires the variable to be initialized before the call; out is similar but does not.":
        "O ref exige a variável inicializada antes da chamada; o out é parecido mas não exige.",
    "In C#, what is an expression-bodied member (=>)?":
        "Em C#, o que é um membro com corpo de expressão (=>)?",
    "A concise syntax for a method or property with a single expression":
        "Uma sintaxe curta para um método ou propriedade com uma só expressão",
    "A field computed once at construction": "Um campo calculado uma vez na construção",
    "A lambda stored in a delegate": "Um lambda guardado num delegate",
    "A read-only property": "Uma propriedade só de leitura",
    "int Area() => w * h; is the same as int Area() { return w * h; }.":
        "int Area() => w * h; é o mesmo que int Area() { return w * h; }.",
    "What is a recursive function's base case for?":
        "Para que serve o caso base de uma função recursiva?",
    "It makes the function faster": "Torna a função mais rápida",
    "It stops the recursion": "Pára a recursão",
    "It declares parameters": "Declara parâmetros",
    "It returns a list": "Devolve uma lista",
    "Without a base case the calls never stop.":
        "Sem caso base as chamadas nunca param.",
    "In C#, what is a local function?": "Em C#, o que é uma função local?",
    "A function declared inside another method":
        "Uma função declarada dentro de outro método",
    "A function that runs only once": "Uma função que corre só uma vez",
    "A private static method": "Um método estático privado",
    "A lambda stored in a variable": "Um lambda guardado numa variável",
    "Local functions can capture the enclosing method variables and are not visible outside it.":
        "As funções locais podem capturar as variáveis do método que as contém e não são visíveis fora dele.",
    "What is a lambda (anonymous function)?":
        "O que é um lambda (função anónima)?",
    "A function written inline without a name": "Uma função escrita no local, sem nome",
    "A function declared as static": "Uma função declarada como static",
    "A variable holding a number": "Uma variável que guarda um número",
    "A comment": "Um comentário",
    "Handy for short one-off operations.":
        "Dá jeito para operações curtas de uso único.",
    "Can C# overload methods, e.g. Add(int, int) and Add(double, double)?":
        "O C# pode sobrecarregar métodos, por exemplo Add(int, int) e Add(double, double)?",
    "Yes - same name, different parameter types":
        "Sim — mesmo nome, tipos de parâmetros diferentes",
    "No, method names must be unique": "Não, os nomes dos métodos têm de ser únicos",
    "Only inside classes": "Só dentro de classes",
    "Only for static methods": "Só para métodos estáticos",
    "The compiler picks the overload from the argument types.":
        "O compilador escolhe a sobrecarga pelos tipos dos argumentos.",
    "A lambda assigned to a variable": "Um lambda atribuído a uma variável",
    "An expression-bodied method": "Um método com corpo de expressão",
    "An abstract method": "Um método abstrato",
    "A constructor": "Um construtor",
    "=> replaces the body when it is a single expression.":
        "O => substitui o corpo quando é uma só expressão.",
    "6 - int is a reference type": "6 — o int é um tipo por referência",
    "int is a value type: the method gets a copy.":
        "O int é um tipo de valor: o método recebe uma cópia.",
    "What does the compiler say when a non-void method may not return on every path?":
        "O que diz o compilador quando um método não-void pode não devolver em todos os caminhos?",
    "Nothing, it returns 0": "Nada, devolve 0",
    "A runtime exception is thrown": "Lança uma exceção em execução",
    "It returns null": "Devolve null",
    "CS0161: not all code paths return a value":
        "CS0161: nem todos os caminhos de código devolvem um valor",
    "Return completeness is checked at compile time.":
        "A completude do retorno é verificada em tempo de compilação.",
    "After calling it with a list, what does the caller see?":
        "Depois de a chamar com uma lista, o que vê quem chama?",
    "The list now ends with 1": "A lista passa a terminar em 1",
    "No change, the list was copied": "Nada muda, a lista foi copiada",
    "An error, lists cannot be passed": "Um erro, as listas não podem ser passadas",
    "A new list is returned": "Devolve-se uma nova lista",
    "The reference is copied, the list object is shared.":
        "Copia-se a referência; o objeto lista é partilhado.",
    "Can i be used after the loop?": "O i pode ser usado depois do ciclo?",
    "Yes, it stays in scope": "Sim, fica no âmbito",
    "No - it is scoped to the loop": "Não — pertence ao âmbito do ciclo",
    "Only inside a method": "Só dentro de um método",
    "Only inside a function": "Só dentro de uma função",
    "What is x afterwards?": "Quanto vale x depois disto?",
    "What happens for n <= 0?": "O que acontece para n <= 0?",
    "What kind of member is this?": "Que tipo de membro é este?",
    "After calling it with a list, what does the caller see?":
        "Depois de a chamar com uma lista, o que vê quem chama?",
    "Can i be used after the loop?": "O i pode ser usado depois do ciclo?",
    "After calling it on an array, what does the caller see?":
        "Depois de a chamar sobre um array, o que vê quem chama?",
    "What happens?": "O que acontece?",
    "What does print(add(2, 3)) show?": "O que mostra print(add(2, 3))?",
    "What does greet() return without arguments?":
        "O que devolve greet() sem argumentos?",
    "What is n afterwards?": "Quanto vale n depois disto?",
    "What is double(4)?": "Quanto é double(4)?",
    "After the loop, does i still exist?": "Depois do ciclo, o i ainda existe?",
    "print(add(2, 3))": "print(add(2, 3))",
    "empty": "vazio",
    "Only in Debug builds": "Só em builds Debug",
    "C# gives the loop's index block scope.":
        "O C# dá ao índice do ciclo o âmbito do bloco.",
    "What is a parameter?": "O que é um parâmetro?",
    "A variable a function declares to receive a value":
        "Uma variável que uma função declara para receber um valor",
    "The value passed at the call site": "O valor passado no local da chamada",
    "A function's return value": "O valor de retorno de uma função",
    "Parameters are the names in the definition; the values you pass are the arguments.":
        "Os parâmetros são os nomes na definição; os valores que passas são os argumentos.",

    # ---- Java ----
    "In Java, what does the final keyword on a parameter mean?":
        "Em Java, o que significa a palavra-chave final num parâmetro?",
    "The parameter cannot be reassigned inside the method":
        "O parâmetro não pode ser reatribuído dentro do método",
    "The method cannot be called twice": "O método não pode ser chamado duas vezes",
    "The argument is passed by reference": "O argumento é passado por referência",
    "The method returns nothing": "O método não devolve nada",
    "final only prevents reassigning the parameter; the object it references can still change.":
        "O final só impede reatribuir o parâmetro; o objeto referenciado pode mudar na mesma.",
    "In Java, how do you access a field hidden by a parameter with the same name?":
        "Em Java, como acedes a um campo escondido por um parâmetro com o mesmo nome?",
    "You cannot - the field is lost": "Não podes — o campo perde-se",
    "this refers to the current object; without it the parameter wins.":
        "O this refere o objeto atual; sem ele ganha o parâmetro.",
    "In Java, what is a default method in an interface?":
        "Em Java, o que é um método default numa interface?",
    "A method with a body that implementers may inherit":
        "Um método com corpo que as implementações podem herdar",
    "A method that returns null": "Um método que devolve null",
    "A constructor of the interface": "Um construtor da interface",
    "A method only callable from the same package":
        "Um método só chamável do mesmo pacote",
    "Added in Java 8 so interfaces can evolve without breaking implementers.":
        "Foi acrescentado no Java 8 para as interfaces evoluírem sem quebrar as implementações.",
    "Can Java overload methods with the same name but different parameter types?":
        "O Java pode sobrecarregar métodos com o mesmo nome e tipos de parâmetros diferentes?",
    "Only for constructors": "Só para construtores",
    "Java resolves the overload from the argument types.":
        "O Java resolve a sobrecarga pelos tipos dos argumentos.",
    "Does Java support default parameter values like Java's void f(int a, int b = 2)?":
        "O Java suporta valores por omissão em parâmetros como void f(int a, int b = 2)?",
    "Yes, since Java 8": "Sim, desde o Java 8",
    "No - write an overload instead": "Não — escreve uma sobrecarga",
    "Java has no default arguments.": "O Java não tem argumentos por omissão.",
    "After calling it on an array, what does the caller see?":
        "Depois de a chamar sobre um array, o que vê quem chama?",
    "No change, the array was copied": "Nada muda, o array foi copiado",
    "An error, arrays are immutable": "Um erro, os arrays são imutáveis",
    "a[0] is 9": "a[0] fica 9",
    "A new array is returned": "Devolve-se um novo array",
    "The reference is copied, the array object is shared.":
        "Copia-se a referência; o objeto array é partilhado.",
    "It returns 0 for n <= 0": "Devolve 0 para n <= 0",
    "It throws at runtime": "Lança uma exceção em execução",
    "It does not compile: missing return statement":
        "Não compila: falta a instrução return",
    "Every path of a non-void method must return.":
        "Todos os caminhos de um método não-void têm de devolver.",
    "Only inside a static method": "Só dentro de um método estático",
    "Only in main": "Só no main",
    "Block scope applies to the loop variable.":
        "O âmbito de bloco aplica-se à variável do ciclo.",
    "What is the difference between static and instance methods?":
        "Qual é a diferença entre métodos static e de instância?",
    "Static methods are faster": "Os métodos static são mais rápidos",
    "Static methods belong to the class, instance methods to an object":
        "Os métodos static pertencem à classe; os de instância a um objeto",
    "Instance methods cannot return values":
        "Os métodos de instância não podem devolver valores",
    "There is no difference": "Não há diferença",
    "Static methods have no this reference.":
        "Os métodos static não têm referência this.",

    # ---- Python ----
    "The parameters receive 2 and 3, and the function returns their sum.":
        "Os parâmetros recebem 2 e 3 e a função devolve a soma.",
    "Can two functions in the same Python file share a name?":
        "Duas funções no mesmo ficheiro Python podem ter o mesmo nome?",
    "No, it is a syntax error": "Não, é um erro de sintaxe",
    "Yes - the second definition replaces the first":
        "Sim — a segunda definição substitui a primeira",
    "Yes, and both stay callable by their types":
        "Sim, e ambas ficam chamáveis pelos seus tipos",
    "Only if they are inside a class": "Só se estiverem dentro de uma classe",
    "Python has no overloading by parameter types.":
        "O Python não tem sobrecarga por tipos de parâmetros.",
    "An error, name is required": "Um erro, o name é obrigatório",
    "Default values are used when the argument is omitted.":
        "Os valores por omissão usam-se quando o argumento é omitido.",
    "Integers are immutable: reassigning the parameter inside cannot touch n.":
        "Os inteiros são imutáveis: reatribuir o parâmetro dentro não toca em n.",
    "The lambda behaves like a tiny function.":
        "O lambda comporta-se como uma pequena função.",
    "No, i is destroyed when the loop ends": "Não, o i é destruído quando o ciclo acaba",
    "Yes - Python loop variables leak into the enclosing scope":
        "Sim — no Python as variáveis do ciclo ficam no âmbito que o contém",
    "Only if the loop ran at least once": "Só se o ciclo correu pelo menos uma vez",
    "Python does not give loops their own scope: the loop variable survives.":
        "O Python não dá âmbito próprio aos ciclos: a variável do ciclo sobrevive.",

    # ---- Rust ----
    "Named pieces of code in Rust: parameters, return values, borrowing, blocks and closures.":
        "Peças de código com nome em Rust: parâmetros, valores de retorno, empréstimos, blocos e closures.",
    "The last expression is returned without a semicolon.":
        "A última expressão é devolvida sem ponto e vírgula.",
    "Call area with the two parsed values.":
        "Chama a area com os dois valores convertidos.",
    "Return the text instead of printing inside the function.":
        "Devolve o texto em vez de imprimir dentro da função.",
    "format! builds the greeting as a new String.":
        "O format! constrói a saudação como uma nova String.",
    "How do you declare a function in Rust?":
        "Como declaras uma função em Rust?",
    "Rust functions start with the fn keyword, followed by the name and parentheses.":
        "As funções de Rust começam com a palavra-chave fn, seguida do nome e dos parênteses.",
    "Which token introduces a function's return type?":
        "Que símbolo introduz o tipo de retorno de uma função?",
    "The arrow separates the parameter list from the return type: fn f() -> i32.":
        "A seta separa a lista de parâmetros do tipo de retorno: fn f() -> i32.",
    "What does a function return when its last expression has no semicolon?":
        "O que devolve uma função quando a última expressão não tem ponto e vírgula?",
    "The value of that expression": "O valor dessa expressão",
    "The first parameter": "O primeiro parâmetro",
    "The final expression is the return value; this is the idiomatic Rust style.":
        "A expressão final é o valor de retorno; este é o estilo idiomático de Rust.",
    "What does adding a semicolon to the last expression do?":
        "O que faz acrescentar um ponto e vírgula à última expressão?",
    "Nothing changes": "Nada muda",
    "It returns the value twice": "Devolve o valor duas vezes",
    "It makes the function public": "Torna a função pública",
    "It discards the value and the function returns ()":
        "Descarta o valor e a função devolve ()",
    "A semicolon turns the expression into a statement, so the block yields the unit type.":
        "Um ponto e vírgula transforma a expressão numa instrução, por isso o bloco dá o tipo unit.",
    "What is the return type of a function written without `->`?":
        "Qual é o tipo de retorno de uma função escrita sem `->`?",
    "Without an arrow the function returns the unit type, written ().":
        "Sem seta a função devolve o tipo unit, escrito ().",
    "Which keyword leaves a function early with a value?":
        "Que palavra-chave sai da função antecipadamente com um valor?",
    "return stops the function immediately and hands the value to the caller.":
        "O return pára a função de imediato e entrega o valor a quem chama.",
    "The value passed at the call": "O valor passado na chamada",
    "The value returned": "O valor devolvido",
    "A name and type declared in the function definition":
        "Um nome e um tipo declarados na definição da função",
    "A global variable": "Uma variável global",
    "Parameters are declared by the function; arguments are supplied by each call.":
        "Os parâmetros são declarados pela função; os argumentos são fornecidos em cada chamada.",
    "Each call supplies arguments that are bound to the parameters.":
        "Cada chamada fornece argumentos que se ligam aos parâmetros.",
    "Does Rust copy an i32 when it is passed to a function?":
        "O Rust copia um i32 quando é passado a uma função?",
    "Yes, i32 implements Copy": "Sim, o i32 implementa Copy",
    "No, it moves": "Não, move-se",
    "Only with the ref keyword": "Só com a palavra-chave ref",
    "Only in debug builds": "Só em builds de debug",
    "Simple value types implement Copy, so the function receives an independent copy.":
        "Os tipos de valor simples implementam Copy, por isso a função recebe uma cópia independente.",
    "What happens when a String is passed by value to a function?":
        "O que acontece quando uma String é passada por valor a uma função?",
    "It is moved into the function": "É movida para dentro da função",
    "It becomes a &str": "Passa a ser uma &str",
    "It is cloned automatically": "É clonada automaticamente",
    "String does not implement Copy, so passing it by value transfers ownership.":
        "A String não implementa Copy, por isso passá-la por valor transfere a posse.",
    "What does `&s` do when calling a function?":
        "O que faz `&s` ao chamar uma função?",
    "Moves s": "Move s",
    "Clones s": "Clona s",
    "Borrows s without transferring ownership":
        "Empresta s sem transferir a posse",
    "Makes s mutable": "Torna s mutável",
    "The ampersand creates a shared reference, so the caller keeps ownership.":
        "O & cria uma referência partilhada, por isso quem chama mantém a posse.",
    "What does `&mut s` allow a function to do?":
        "O que permite `&mut s` a uma função?",
    "Read only": "Só ler",
    "Copy the value": "Copiar o valor",
    "Delete the binding": "Apagar a ligação",
    "Change the borrowed value": "Alterar o valor emprestado",
    "A mutable reference permits changes through the borrow while the caller keeps ownership.":
        "Uma referência mutável permite mudanças através do empréstimo e quem chama mantém a posse.",
    "What is shadowing?": "O que é shadowing?",
    "A new binding with the same name hides the previous one":
        "Uma nova ligação com o mesmo nome esconde a anterior",
    "Changing a type at runtime": "Mudar um tipo em execução",
    "let x = 1; let x = x + 1; creates a new x that hides the first.":
        "let x = 1; let x = x + 1; cria um novo x que esconde o primeiro.",
    "What is block scope?": "O que é o âmbito de bloco?",
    "Variables live for the whole program":
        "As variáveis vivem durante todo o programa",
    "A variable is only visible inside the block where it was declared":
        "Uma variável só é visível dentro do bloco onde foi declarada",
    "Only functions have names": "Só as funções têm nomes",
    "Blocks cannot declare variables": "Os blocos não podem declarar variáveis",
    "Each { } block introduces a scope, and its locals disappear when the block ends.":
        "Cada bloco { } introduz um âmbito e as suas variáveis desaparecem no fim do bloco.",
    "Can an inner block read a variable from the outer block?":
        "Um bloco interior pode ler uma variável do bloco exterior?",
    "No, never": "Não, nunca",
    "Only if it is mutable": "Só se for mutável",
    "Yes, outer names are visible inside": "Sim, os nomes exteriores são visíveis lá dentro",
    "Only with unsafe": "Só com unsafe",
    "Inner scopes can read outer bindings; the reverse is not true.":
        "Os âmbitos interiores podem ler as ligações exteriores; o contrário não é verdade.",
    "Can code after a block read a variable declared inside it?":
        "O código depois de um bloco pode ler uma variável declarada dentro dele?",
    "Only if it was assigned": "Só se foi atribuída",
    "No, the name is out of scope there": "Não, o nome está fora do âmbito aí",
    "The variable is dropped at the end of its block and is not visible afterwards.":
        "A variável é libertada no fim do bloco e deixa de ser visível.",
    "What is a closure?": "O que é uma closure?",
    "An anonymous function that can capture its environment":
        "Uma função anónima que pode capturar o seu ambiente",
    "A named function in a module": "Uma função com nome num módulo",
    "A loop with no body": "Um ciclo sem corpo",
    "A type alias": "Um alias de tipo",
    "Closures are written inline and can use variables from the surrounding scope.":
        "As closures escrevem-se no local e podem usar variáveis do âmbito à volta.",
    "Which syntax starts a closure in Rust?":
        "Que sintaxe inicia uma closure em Rust?",
    "Closure parameters sit between vertical bars, as in |x| x + 1.":
        "Os parâmetros da closure ficam entre barras verticais, como em |x| x + 1.",
    "What is the type of a plain function pointer taking an i32 and returning an i32?":
        "Qual é o tipo de um ponteiro para função que recebe um i32 e devolve um i32?",
    "Lower-case fn names the function pointer type; uppercase Fn is the trait.":
        "O fn em minúsculas nomeia o tipo de ponteiro para função; o Fn em maiúscula é o trait.",
    "What is recursion?": "O que é recursão?",
    "A loop that never ends": "Um ciclo que nunca acaba",
    "A function with two returns": "Uma função com dois returns",
    "A function that calls itself": "Uma função que se chama a si própria",
    "A recursive function solves a problem by calling itself on a smaller input.":
        "Uma função recursiva resolve um problema chamando-se a si própria com uma entrada menor.",
    "The stack of active calls, each with its locals":
        "A pilha de chamadas ativas, cada uma com as suas variáveis locais",
    "The queue of events": "A fila de eventos",
    "A heap allocation": "Uma alocação no heap",
    "Each call pushes a frame and returning pops it.":
        "Cada chamada empilha um frame e o retorno retira-o.",
    "Too many global variables": "Demasiadas variáveis globais",
    "Too many nested calls, such as recursion without a base case":
        "Demasiadas chamadas encadeadas, como recursão sem caso base",
    "The stack has a fixed size, and unbounded recursion exhausts it.":
        "A pilha tem tamanho fixo e a recursão sem limite esgota-a.",
    "What does `const` declare?": "O que declara o `const`?",
    "A mutable global": "Uma global mutável",
    "A compile-time constant": "Uma constante de tempo de compilação",
    "A closure": "Uma closure",
    "const values are known at compile time and cannot be changed at runtime.":
        "Os valores const são conhecidos em tempo de compilação e não podem mudar em execução.",
    "What does `static` declare?": "O que declara o `static`?",
    "A local variable": "Uma variável local",
    "A trait": "Um trait",
    "A value with a static lifetime, often global":
        "Um valor com tempo de vida estático, muitas vezes global",
    "static introduces a fixed global item that lives for the whole program.":
        "O static introduz um item global fixo que vive durante todo o programa.",
    "What is the unit type?": "O que é o tipo unit?",
    "() is the type with exactly one value, used when nothing meaningful is returned.":
        "() é o tipo com exatamente um valor, usado quando não se devolve nada de útil.",
    "What does the never type `!` mean as a return type?":
        "O que significa o tipo never `!` como tipo de retorno?",
    "The function returns nothing": "A função não devolve nada",
    "The function never returns": "A função nunca retorna",
    "The function returns an error": "A função devolve um erro",
    "The function is private": "A função é privada",
    "A diverging function such as panic! never hands control back to its caller.":
        "Uma função divergente como o panic! nunca devolve o controlo a quem a chamou.",
    "Can a function be declared inside another function?":
        "Uma função pode ser declarada dentro de outra função?",
    "No, only at module level": "Não, só ao nível do módulo",
    "Only with impl": "Só com impl",
    "Yes, as an inner fn": "Sim, como fn interior",
    "Only in tests": "Só em testes",
    "Rust allows nested fn items, although they cannot capture the outer locals.":
        "O Rust permite itens fn encadeados, embora não possam capturar as variáveis locais exteriores.",
    "Can a nested `fn` capture a local variable from the enclosing function?":
        "Um `fn` encadeado pode capturar uma variável local da função que o contém?",
    "Only if it is const": "Só se for const",
    "Only with &mut": "Só com &mut",
    "No, only closures capture": "Não, só as closures capturam",
    "An inner fn is a separate item; use a closure when the environment must be captured.":
        "Um fn interior é um item separado; usa uma closure quando precisas de capturar o ambiente.",
    "What forms a function's signature?": "O que forma a assinatura de uma função?",
    "Its name, parameter types and return type":
        "O nome, os tipos dos parâmetros e o tipo de retorno",
    "Its body": "O corpo",
    "Callers only need the signature: the types decide how the call is checked.":
        "Quem chama só precisa da assinatura: os tipos decidem como a chamada é verificada.",
    "What is an associated function?": "O que é uma função associada?",
    "Any function in main": "Qualquer função no main",
    "A function declared inside an impl block without self":
        "Uma função declarada dentro de um bloco impl sem self",
    "A closure stored in a field": "Uma closure guardada num campo",
    "A function in another module": "Uma função noutro módulo",
    "Type::new() is an associated function: it belongs to the type but has no self parameter.":
        "Type::new() é uma função associada: pertence ao tipo mas não tem parâmetro self.",
}
