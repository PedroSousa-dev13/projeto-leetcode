"""Traducoes do nivel 9 (recursao) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 9: meta ----
    "Recursion": "Recursão",
    "Solve a problem by solving a smaller copy of itself: base cases, recursive calls and the call stack.":
        "Resolve um problema resolvendo uma cópia menor dele: casos base, chamadas recursivas e a pilha de chamadas.",
    "Factorial": "Fatorial",
    "Read one integer n and print n! (n factorial) computed with a recursive function.":
        "Lê um inteiro n e imprime n! (fatorial de n) calculado com uma função recursiva.",
    "factorial(0) is 1 - that is your base case.":
        "factorial(0) é 1 — esse é o teu caso base.",
    "Otherwise n! = n * (n-1)!.": "Caso contrário n! = n * (n-1)!.",
    "Read one integer n and print 1 + 2 + ... + n using a recursive function.":
        "Lê um inteiro n e imprime 1 + 2 + ... + n com uma função recursiva.",
    "The sum of nothing is 0.": "A soma de nada é 0.",
    "sum(n) = n + sum(n - 1).": "sum(n) = n + sum(n - 1).",
    "Fibonacci": "Fibonacci",
    "Read one integer n (0 to 20) and print the n-th Fibonacci number with fib(0) = 0 and fib(1) = 1, using recursion.":
        "Lê um inteiro n (0 a 20) e imprime o n-ésimo número de Fibonacci com fib(0) = 0 e fib(1) = 1, usando recursão.",
    "Two base cases: 0 and 1.": "Dois casos base: 0 e 1.",
    "fib(n) = fib(n-1) + fib(n-2).": "fib(n) = fib(n-1) + fib(n-2).",

    # ---- conceitos ----
    "What is a recursive function?": "O que é uma função recursiva?",
    "A function that loops": "Uma função que faz um ciclo",
    "A function that returns nothing": "Uma função que não devolve nada",
    "Each call works on a smaller problem.":
        "Cada chamada trabalha sobre um problema menor.",
    "What is the base case of a recursion for?":
        "Para que serve o caso base de uma recursão?",
    "It makes the code faster": "Torna o código mais rápido",
    "It stores the result": "Guarda o resultado",
    "It prints the answer": "Imprime a resposta",
    "Without it the calls never end.": "Sem ele as chamadas nunca acabam.",
    "What is the recursive case?": "O que é o caso recursivo?",
    "The first line of the function": "A primeira linha da função",
    "The return type": "O tipo de retorno",
    "The part that calls the function again with a smaller input":
        "A parte que chama a função outra vez com uma entrada menor",
    "The comment": "O comentário",
    "It must move towards the base case.": "Tem de avançar para o caso base.",
    "What happens when a recursive function has no base case?":
        "O que acontece quando uma função recursiva não tem caso base?",
    "It compiles but returns nothing": "Compila mas não devolve nada",
    "It runs once": "Corre uma vez",
    "Infinite recursion and a stack overflow": "Recursão infinita e stack overflow",
    "Every call keeps a frame alive.": "Cada chamada mantém um frame vivo.",
    "What is a stack frame?": "O que é um frame da pilha?",
    "One call's local variables and return address on the call stack":
        "As variáveis locais e o endereço de retorno de uma chamada na pilha",
    "A sorting structure": "Uma estrutura de ordenação",
    "A type of loop": "Um tipo de ciclo",
    "Frames are pushed on call and popped on return.":
        "Os frames entram na chamada e saem no retorno.",
    "Why does each recursive call have its own parameters?":
        "Porque é que cada chamada recursiva tem os seus parâmetros?",
    "Parameters are global": "Os parâmetros são globais",
    "Each call gets a separate frame with its own copy":
        "Cada chamada tem um frame separado com a sua cópia",
    "They are shared deliberately": "São partilhados de propósito",
    "They are constants": "São constantes",
    "That is what makes recursion work.": "É isso que faz a recursão funcionar.",
    "For which kind of problem is recursion usually clearest?":
        "Em que tipo de problema a recursão é normalmente mais clara?",
    "Simple arithmetic": "Aritmética simples",
    "File reading": "Leitura de ficheiros",
    "Problems defined in terms of themselves, like trees and lists":
        "Problemas definidos em termos de si próprios, como árvores e listas",
    "Loops over a counter": "Ciclos sobre um contador",
    "The structure of the data mirrors the code.":
        "A estrutura dos dados espelha o código.",
    "Is recursion always faster than a loop?":
        "A recursão é sempre mais rápida do que um ciclo?",
    "It is exactly as fast": "É exatamente igual",
    "Only in C++": "Só em C++",
    "No - calls have overhead, but clarity often wins":
        "Não — as chamadas têm custo, mas a clareza compensa muitas vezes",
    "The compiler rarely removes the calls.":
        "O compilador raramente retira as chamadas.",
    "What is factorial(4)?": "Quanto é factorial(4)?",
    "What is the recursion depth of factorial(n)?":
        "Qual é a profundidade de recursão de factorial(n)?",
    "1 frame": "1 frame",
    "About n frames": "Cerca de n frames",
    "n squared": "n ao quadrado",
    "Log n": "Log n",
    "Each call waits for the next one.": "Cada chamada espera pela seguinte.",
    "What does a recursive list function usually do?":
        "O que faz normalmente uma função recursiva sobre listas?",
    "Sort the list first": "Ordena a lista primeiro",
    "Copy the whole list each time": "Copia a lista toda de cada vez",
    "Process the first element and recurse on the rest":
        "Trata o primeiro elemento e recorre no resto",
    "Use a global counter": "Usa um contador global",
    "The list shrinks towards the empty list.":
        "A lista encolhe até à lista vazia.",
    "What is memoization?": "O que é memoização?",
    "Writing comments": "Escrever comentários",
    "Sorting the arguments": "Ordenar os argumentos",
    "Using a loop instead": "Usar um ciclo em vez disso",
    "Caching results of calls so they are computed once":
        "Guardar os resultados das chamadas para serem calculados uma vez",
    "It turns exponential recursion into polynomial time.":
        "Transforma recursão exponencial em tempo polinomial.",
    "Why is naive Fibonacci slow for large n?":
        "Porque é que o Fibonacci ingénuo é lento para n grande?",
    "The same subproblems are recomputed many times":
        "Os mesmos subproblemas são recalculados muitas vezes",
    "It uses too little memory": "Usa pouca memória",
    "It sorts the numbers": "Ordena os números",
    "It never returns": "Nunca retorna",
    "The number of calls grows exponentially.":
        "O número de chamadas cresce exponencialmente.",
    "What is divide and conquer?": "O que é dividir para conquistar?",
    "Try every option": "Tentar todas as opções",
    "Split a problem, solve the parts recursively, combine":
        "Dividir um problema, resolver as partes recursivamente e juntar",
    "Sort before acting": "Ordenar antes de agir",
    "Use a global variable": "Usar uma variável global",
    "Merge sort is a classic example.": "O merge sort é um exemplo clássico.",
    "What does a recursive tree traversal do?":
        "O que faz uma travessia recursiva de árvore?",
    "Visits only the root": "Visita só a raiz",
    "Sorts the children": "Ordena os filhos",
    "Handles a node, then recurses into its children":
        "Trata um nó e depois recorre nos filhos",
    "Uses a map": "Usa um mapa",
    "The recursion follows the shape of the tree.":
        "A recursão segue a forma da árvore.",
    "What is mutual recursion?": "O que é recursão mútua?",
    "A function calling itself twice": "Uma função que se chama duas vezes",
    "A loop calling a function": "Um ciclo que chama uma função",
    "Two functions calling each other": "Duas funções que se chamam uma à outra",
    "Even and odd checks are a classic example.":
        "A verificação de par e ímpar é um exemplo clássico.",
    "What is the base case for summing a list recursively?":
        "Qual é o caso base para somar uma lista recursivamente?",
    "The empty list returns 0": "A lista vazia devolve 0",
    "The length of the list": "O comprimento da lista",
    "Every recursion needs a stopping point.":
        "Toda a recursão precisa de um ponto de paragem.",
    "What happens when recursion goes too deep?":
        "O que acontece quando a recursão fica demasiado funda?",
    "The stack overflows and the program crashes":
        "A pilha transborda e o programa rebenta",
    "It gets faster": "Fica mais rápido",
    "Nothing, it is unlimited": "Nada, é ilimitada",
    "What is a recursive data structure?":
        "O que é uma estrutura de dados recursiva?",
    "An array of numbers": "Um array de números",
    "One defined in terms of itself, like a list or a tree":
        "Uma definida em termos de si própria, como uma lista ou uma árvore",
    "A node of a tree contains more trees.":
        "Um nó de árvore contém mais árvores.",
    "What is the space cost of a recursion of depth d?":
        "Qual é o custo de espaço de uma recursão com profundidade d?",
    "O(d^2)": "O(d^2)",
    "O(log d)": "O(log d)",
    "O(d) stack frames": "O(d) frames da pilha",
    "Each pending call keeps a frame.": "Cada chamada pendente guarda um frame.",
    "In return n * f(n - 1), what is computed first?":
        "Em return n * f(n - 1), o que é calculado primeiro?",
    "f(n - 1) - the call must return before the multiplication":
        "f(n - 1) — a chamada tem de devolver antes da multiplicação",
    "n * n": "n * n",
    "The multiplication of n by f": "A multiplicação de n por f",
    "Nothing, it is lazy": "Nada, é preguiçoso",
    "The inner call completes first.": "A chamada interior termina primeiro.",
    "What does a tail-recursive function do with its result?":
        "O que faz uma função recursiva de cauda com o seu resultado?",
    "Multiplies it by n": "Multiplica-o por n",
    "Returns the call's result directly, without extra work after it":
        "Devolve o resultado da chamada diretamente, sem mais trabalho depois",
    "Prints it": "Imprime-o",
    "Stores it globally": "Guarda-o numa global",
    "Some languages can optimise this into a loop.":
        "Algumas linguagens otimizam isto para um ciclo.",
    "What is the difference between recursion and a stack used explicitly?":
        "Qual é a diferença entre recursão e uma pilha usada explicitamente?",
    "Recursion cannot be converted": "A recursão não pode ser convertida",
    "The stack is faster always": "A pilha é sempre mais rápida",
    "They are equivalent; recursion uses the call stack":
        "São equivalentes; a recursão usa a pilha de chamadas",
    "They solve different problems": "Resolvem problemas diferentes",
    "Any recursion can become a loop with a stack.":
        "Qualquer recursão pode passar a um ciclo com uma pilha.",
    "What does the recursion in merge sort do?":
        "O que faz a recursão no merge sort?",
    "Sorts only the first half": "Ordena só a primeira metade",
    "Reverses the list": "Inverte a lista",
    "Finds the maximum": "Encontra o máximo",
    "Sorts the two halves recursively, then merges them":
        "Ordena as duas metades recursivamente e depois junta-as",
    "Both halves reach size 1, then merging starts.":
        "As duas metades chegam ao tamanho 1 e depois começa a junção.",

    # ---- C++ ----
    "What is f(3)?": "Quanto é f(3)?",
    "What is power(2, 3)?": "Quanto é power(2, 3)?",
    "What is sum(4)?": "Quanto é sum(4)?",
    "What happens when C++ recursion goes too deep?":
        "O que acontece quando a recursão em C++ fica demasiado funda?",
    "A catchable exception": "Uma exceção apanhável",
    "Undefined behaviour - usually a crash":
        "Comportamento indefinido — normalmente um crash",
    "It is limited to 100 calls by the compiler":
        "O compilador limita a 100 chamadas",
    "There is no language-level check.": "Não há verificação ao nível da linguagem.",
    "Does C++ guarantee tail-call optimisation?":
        "O C++ garante a otimização de chamada de cauda?",
    "Only for lambdas": "Só para lambdas",
    "Only in C++20": "Só em C++20",
    "No, though many compilers perform it in -O2":
        "Não, embora muitos compiladores o façam em -O2",
    "Do not rely on it.": "Não contes com isso.",
    "What must a recursive function in C++ have before it can call itself?":
        "O que tem de ter uma função recursiva em C++ antes de se poder chamar?",
    "Only its declaration or definition is needed - a name in scope":
        "Basta a declaração ou a definição — um nome no âmbito",
    "A class": "Uma classe",
    "An include": "Um include",
    "A function can call itself directly.":
        "Uma função pode chamar-se a si própria diretamente.",

    # ---- C# ----
    "What is F(3)?": "Quanto é F(3)?",
    "What is Power(2, 3)?": "Quanto é Power(2, 3)?",
    "What is Sum(4)?": "Quanto é Sum(4)?",
    "Can a StackOverflowException in C# be caught?":
        "Uma StackOverflowException em C# pode ser apanhada?",
    "Yes, with try/catch": "Sim, com try/catch",
    "No - the process is terminated": "Não — o processo é terminado",
    "Only in Debug": "Só em Debug",
    "Deep recursion kills the process.": "A recursão funda mata o processo.",
    "What does a local recursive function look like in C# top-level code?":
        "Como é uma função local recursiva no código de topo de C#?",
    "A separate class is required": "É preciso uma classe separada",
    "It must be a lambda": "Tem de ser um lambda",
    "Recursion is impossible": "A recursão é impossível",
    "static int F(int n) => ...; declared among the statements":
        "static int F(int n) => ...; declarada entre as instruções",
    "Local functions can call themselves.":
        "As funções locais podem chamar-se a si próprias.",
    "What happens to the stack when a method returns?":
        "O que acontece à pilha quando um método retorna?",
    "The frame stays forever": "O frame fica para sempre",
    "Its frame is popped and the caller continues":
        "O frame sai e quem chamou continua",
    "The stack is cleared": "A pilha é limpa",
    "A new process starts": "Começa um novo processo",
    "That is the LIFO discipline.": "É a disciplina LIFO.",

    # ---- Java ----
    "What happens when Java recursion goes too deep?":
        "O que acontece quando a recursão em Java fica demasiado funda?",
    "The process always dies silently": "O processo morre sempre em silêncio",
    "A StackOverflowError is thrown (it can be caught)":
        "Lança-se um StackOverflowError (pode ser apanhado)",
    "It compiles but does nothing": "Compila mas não faz nada",
    "It is an Error, not an Exception.": "É um Error, não uma Exception.",
    "Where can a recursive method live in Java?":
        "Onde pode viver um método recursivo em Java?",
    "Only in an interface": "Só numa interface",
    "Only as a lambda": "Só como lambda",
    "In a class, like any other method": "Numa classe, como qualquer outro método",
    "Java has no free functions.": "O Java não tem funções livres.",
    "What is the default stack size for the main thread roughly?":
        "Qual é o tamanho por omissão da pilha da thread principal, aproximadamente?",
    "Unlimited": "Ilimitado",
    "About 1 MB, so a few thousand frames":
        "Cerca de 1 MB, ou seja alguns milhares de frames",
    "Exactly 10 frames": "Exatamente 10 frames",
    "1 GB": "1 GB",
    "Deep recursion runs out quickly.": "A recursão funda esgota-a depressa.",

    # ---- Python ----
    "What is Python's default recursion limit?":
        "Qual é o limite de recursão por omissão do Python?",
    "About 1000 calls, then RecursionError":
        "Cerca de 1000 chamadas e depois RecursionError",
    "Use sys.setrecursionlimit only when you really must.":
        "Usa sys.setrecursionlimit só quando for mesmo preciso.",
    "What does functools.lru_cache do to a recursive function?":
        "O que faz o functools.lru_cache a uma função recursiva?",
    "Makes it iterative": "Torna-a iterativa",
    "Caches its results per argument, avoiding recomputation":
        "Guarda os resultados por argumento, evitando recalcular",
    "Sorts the arguments": "Ordena os argumentos",
    "Limits the depth": "Limita a profundidade",
    "It memoises each call by its arguments, so the expensive recursion runs once per input - the classic fix for naive Fibonacci.":
        "Guarda cada chamada pelo argumento, por isso a recursão cara corre uma vez por entrada — a correção clássica para o Fibonacci ingénuo.",
    "Does Python optimise tail calls?": "O Python otimiza chamadas de cauda?",
    "Only with lru_cache": "Só com lru_cache",
    "Only in CPython 3.12": "Só no CPython 3.12",
    "CPython keeps every frame alive, so the stack still grows with the recursion depth.":
        "O CPython mantém cada frame vivo, por isso a pilha cresce com a profundidade.",
    "What is digits(1234)?": "Quanto é digits(1234)?",
    "Each call removes one digit: 1234 -> 123 -> 12 -> 1 -> 0.":
        "Cada chamada retira um dígito: 1234 -> 123 -> 12 -> 1 -> 0.",

    # ---- Rust ----
    "Solving a problem through a smaller copy of itself: base cases, the call stack and memoization.":
        "Resolver um problema através de uma cópia menor dele: casos base, a pilha de chamadas e a memoização.",
    "factorial(0) is 1, the base case.": "factorial(0) é 1, o caso base.",
    "Otherwise n! is n times (n-1)!.": "Caso contrário n! é n vezes (n-1)!.",
    "total(n) = n + total(n - 1).": "total(n) = n + total(n - 1).",
    "What is the base case of a recursive function?":
        "Qual é o caso base de uma função recursiva?",
    "The case that stops the recursion": "O caso que pára a recursão",
    "The case that calls itself": "O caso que se chama a si próprio",
    "The base case returns a direct answer so the chain of calls can stop.":
        "O caso base devolve uma resposta direta para a cadeia de chamadas parar.",
    "It recurses until the stack overflows": "Recorre até a pilha transbordar",
    "It runs faster": "Corre mais depressa",
    "The compiler rejects it": "O compilador rejeita-o",
    "Every call adds a frame until the stack runs out of space.":
        "Cada chamada acrescenta um frame até a pilha ficar sem espaço.",
    "The value returned at the end": "O valor devolvido no fim",
    "The call that solves a smaller copy of the problem":
        "A chamada que resolve uma cópia menor do problema",
    "A loop inside the function": "Um ciclo dentro da função",
    "The recursive case reduces the input and relies on the same function for the rest.":
        "O caso recursivo reduz a entrada e apoia-se na mesma função para o resto.",
    "What is 5 factorial?": "Quanto é 5 fatorial?",
    "5! is 5 * 4 * 3 * 2 * 1, which is 120.":
        "5! é 5 * 4 * 3 * 2 * 1, que dá 120.",
    "What is 0 factorial?": "Quanto é 0 fatorial?",
    "Undefined": "Indefinido",
    "By definition 0! is 1, which is the natural base case.":
        "Por definição 0! é 1, que é o caso base natural.",
    "With fib(0) = 0 and fib(1) = 1, what is fib(6)?":
        "Com fib(0) = 0 e fib(1) = 1, quanto é fib(6)?",
    "The sequence is 0, 1, 1, 2, 3, 5, 8, so the sixth index is 8.":
        "A sequência é 0, 1, 1, 2, 3, 5, 8, por isso o índice seis é 8.",
    "What is the sum 1 + 2 + ... + n?": "Quanto é a soma 1 + 2 + ... + n?",
    "n!": "n!",
    "n * (n + 1) / 2": "n * (n + 1) / 2",
    "2 * n": "2 * n",
    "The closed form pairs the terms and gives n(n+1)/2.":
        "A fórmula fechada junta os termos aos pares e dá n(n+1)/2.",
    "What does fib(10) return with fib(0)=0 and fib(1)=1?":
        "O que devolve fib(10) com fib(0)=0 e fib(1)=1?",
    "The sequence reaches 55 at index 10.": "A sequência chega a 55 no índice 10.",
    "What does each recursive call get on the call stack?":
        "O que recebe cada chamada recursiva na pilha de chamadas?",
    "Its own stack frame with its own locals":
        "O seu próprio frame, com as suas variáveis locais",
    "The same locals as the caller": "As mesmas variáveis locais de quem chama",
    "Every call pushes a frame, so each invocation has independent parameters and locals.":
        "Cada chamada empilha um frame, por isso cada invocação tem parâmetros e locais independentes.",
    "What is the recursion depth?": "O que é a profundidade de recursão?",
    "The number of loops": "O número de ciclos",
    "The number of active calls on the stack": "O número de chamadas ativas na pilha",
    "The size of the input": "O tamanho da entrada",
    "The number of returns": "O número de retornos",
    "Depth counts how many frames are waiting for the innermost call to finish.":
        "A profundidade conta quantos frames esperam que a chamada mais interior acabe.",
    "How does recursion compare with a loop?":
        "Como se compara a recursão com um ciclo?",
    "Recursion always uses less memory": "A recursão usa sempre menos memória",
    "A loop cannot express repetition": "Um ciclo não exprime repetição",
    "Recursion can be clearer but costs stack frames":
        "A recursão pode ser mais clara mas custa frames da pilha",
    "They are the same after compilation": "São iguais depois da compilação",
    "Recursion mirrors the problem definition, while a loop usually uses constant stack space.":
        "A recursão espelha a definição do problema; um ciclo costuma usar espaço de pilha constante.",
    "What is a tail call?": "O que é uma chamada de cauda?",
    "A call at the start of a function": "Uma chamada no início de uma função",
    "A call inside a loop": "Uma chamada dentro de um ciclo",
    "A call with no arguments": "Uma chamada sem argumentos",
    "A call that is the last action of a function":
        "Uma chamada que é a última ação de uma função",
    "If nothing remains to do after the call, some languages can reuse the frame; Rust does not guarantee it.":
        "Se nada falta fazer depois da chamada, algumas linguagens reutilizam o frame; o Rust não o garante.",
    "Caching results so repeated calls are cheap":
        "Guardar resultados para as chamadas repetidas serem baratas",
    "Deleting the base case": "Apagar o caso base",
    "Converting recursion into a loop": "Converter a recursão num ciclo",
    "Sorting the input first": "Ordenar a entrada primeiro",
    "A cache turns an exponential recursion such as naive Fibonacci into a linear one.":
        "Uma cache transforma uma recursão exponencial como o Fibonacci ingénuo numa linear.",
    "What is the time complexity of naive recursive Fibonacci?":
        "Qual é a complexidade temporal do Fibonacci recursivo ingénuo?",
    "O(2^n)": "O(2^n)",
    "Each call branches into two, so the call tree grows exponentially.":
        "Cada chamada abre em duas, por isso a árvore de chamadas cresce exponencialmente.",
    "What is the time complexity of recursive factorial?":
        "Qual é a complexidade temporal do fatorial recursivo?",
    "It makes one call per value from n down to the base case.":
        "Faz uma chamada por valor, de n até ao caso base.",
    "What is the time complexity of a recursive sum from n to 0?":
        "Qual é a complexidade temporal de uma soma recursiva de n até 0?",
    "There is one call per value, so the work grows linearly.":
        "Há uma chamada por valor, por isso o trabalho cresce linearmente.",
    "What is the complexity of recursive binary search?":
        "Qual é a complexidade da pesquisa binária recursiva?",
    "O(n log n)": "O(n log n)",
    "Each call halves the search range.": "Cada chamada reduz o intervalo a metade.",
    "Trying every possible answer": "Tentar todas as respostas possíveis",
    "Splitting a problem into smaller independent parts":
        "Dividir um problema em partes independentes menores",
    "Sorting before searching": "Ordenar antes de procurar",
    "Avoiding recursion": "Evitar a recursão",
    "The parts are solved separately and their results combined.":
        "As partes são resolvidas em separado e os resultados juntos.",
    "How does merge sort use recursion?":
        "Como o merge sort usa a recursão?",
    "It picks a pivot and partitions": "Escolhe um pivô e particiona",
    "It scans the list once": "Percorre a lista uma vez",
    "It sorts each half and merges the results":
        "Ordena cada metade e junta os resultados",
    "It uses a hash map": "Usa um hash map",
    "Recursively sorting both halves leaves two ordered lists that a linear merge combines.":
        "Ordenar as duas metades deixa duas listas ordenadas que uma junção linear combina.",
    "Why does a recursive enum often need Box?":
        "Porque é que um enum recursivo precisa muitas vezes de Box?",
    "To make it faster": "Para o tornar mais rápido",
    "To allow mutation": "Para permitir mutação",
    "To avoid the heap": "Para evitar o heap",
    "To give the type a known size": "Para dar ao tipo um tamanho conhecido",
    "Without indirection a type that contains itself would have infinite size.":
        "Sem indireção, um tipo que se contém a si próprio teria tamanho infinito.",
    "A function calling itself": "Uma função que se chama a si própria",
    "A function with two base cases": "Uma função com dois casos base",
    "Two loops nested": "Dois ciclos encadeados",
    "f calls g and g calls f, with a base case somewhere to stop the chain.":
        "f chama g e g chama f, com um caso base algures para parar a cadeia.",
    "What does recursion consume on each call?":
        "O que consome a recursão em cada chamada?",
    "Heap memory for a copy of the program": "Memória no heap para uma cópia do programa",
    "A stack frame for parameters and locals": "Um frame da pilha para parâmetros e locais",
    "A new thread": "Uma nova thread",
    "A file handle": "Um descritor de ficheiro",
    "The frame is released when the call returns.":
        "O frame é libertado quando a chamada retorna.",
    "When is a loop usually preferable to recursion?":
        "Quando é normalmente preferível um ciclo à recursão?",
    "When the problem is naturally recursive": "Quando o problema é naturalmente recursivo",
    "When there is a base case": "Quando há um caso base",
    "When the recursion is deep and memory matters":
        "Quando a recursão é funda e a memória importa",
    "When the input is a tree": "Quando a entrada é uma árvore",
    "A loop keeps constant stack usage and avoids overflow on very deep inputs.":
        "Um ciclo mantém o uso da pilha constante e evita o transbordo em entradas muito fundas.",
    "What must the base case return?": "O que tem de devolver o caso base?",
    "A call to the same function": "Uma chamada à mesma função",
    "The largest input": "A maior entrada",
    "A direct answer for the smallest input": "Uma resposta direta para a menor entrada",
    "It is the stopping point that supplies the first concrete value.":
        "É o ponto de paragem que fornece o primeiro valor concreto.",
    "How many moves does the Tower of Hanoi need for n disks?":
        "Quantos movimentos precisa a Torre de Hanói com n discos?",
    "2^n - 1": "2^n - 1",
    "n^2": "n^2",
    "2n": "2n",
    "Each disk doubles the previous work, giving 2^n - 1 moves.":
        "Cada disco duplica o trabalho anterior, o que dá 2^n - 1 movimentos.",
    "How do you recurse over a tree?": "Como se recorre sobre uma árvore?",
    "Sort the tree first": "Ordena a árvore primeiro",
    "Visit the node and recurse into its children":
        "Visita o nó e recorre nos filhos",
    "Use a hash map": "Usa um hash map",
    "Loop over every possible value": "Percorre todos os valores possíveis",
    "The node handles itself and delegates each subtree to the same function.":
        "O nó trata de si próprio e delega cada subárvore na mesma função.",
    "What happens on a stack overflow in Rust?":
        "O que acontece num stack overflow em Rust?",
    "The error is catchable": "O erro é apanhável",
    "The function returns None": "A função devolve None",
    "The process aborts": "O processo aborta",
    "The stack grows automatically": "A pilha cresce automaticamente",
    "Stack exhaustion is not a recoverable Result; the process is terminated.":
        "O esgotamento da pilha não é um Result recuperável; o processo é terminado.",
    "Can every recursion be rewritten with an explicit stack?":
        "Toda a recursão pode ser reescrita com uma pilha explícita?",
    "No, recursion is special": "Não, a recursão é especial",
    "Only tail recursion": "Só a recursão de cauda",
    "Only for trees": "Só para árvores",
    "Yes, at the cost of managing the stack yourself":
        "Sim, ao custo de gerires tu a pilha",
    "The call stack is a data structure, so it can be replaced by a Vec used as a stack.":
        "A pilha de chamadas é uma estrutura de dados, por isso pode ser substituída por um Vec usado como pilha.",
    "What is the first thing to check in a recursive function?":
        "O que é a primeira coisa a verificar numa função recursiva?",
    "The base case": "O caso base",
    "The loop counter": "O contador do ciclo",
    "The imports": "Os imports",
    "Without a correct base case the recursion never terminates.":
        "Sem um caso base correto a recursão nunca termina.",
    "Why is memoized Fibonacci O(n)?":
        "Porque é que o Fibonacci com memoização é O(n)?",
    "It uses a loop": "Usa um ciclo",
    "Each value is computed once and reused": "Cada valor é calculado uma vez e reutilizado",
    "It sorts the input": "Ordena a entrada",
    "It has no base case": "Não tem caso base",
    "The cache avoids recomputing the same subproblem.":
        "A cache evita recalcular o mesmo subproblema.",
}
