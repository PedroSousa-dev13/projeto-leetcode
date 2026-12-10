"""Traducoes do nivel 24 (idiomas modernos) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 24: meta ----
    "Modern Idioms": "Idiomas Modernos",
    "Modern languages trade ceremony for intent: generics, type inference, lambdas and streams, optionals, and immutability. The problems put the functional trio to work - map, filter, fold - in the idiom of each language.":
        "As linguagens modernas trocam a cerimónia pela intenção: genéricos, inferência de tipos, lambdas e streams, opcionais e imutabilidade. Os problemas põem o trio funcional a trabalhar — map, filter, fold — no idioma de cada linguagem.",
    "Double the Line": "Duplicar a Linha",
    "Read N, then N whole numbers. Print each of them doubled, one per line. The doubling is one expression applied to every value, not a hand-written loop body.":
        "Lê N e depois N números inteiros. Imprime cada um duplicado, um por linha. Duplicar é uma expressão aplicada a cada valor, não um corpo de ciclo escrito à mão.",
    "Read N and then that many numbers": "Lê N e depois esse número de valores",
    "A map applies one expression to every value": "Um map aplica uma expressão a cada valor",
    "Print one result per line": "Imprime um resultado por linha",
    "Keep the Big Ones": "Ficar com os Grandes",
    "Read N, then a threshold, then N whole numbers. Print only the numbers greater than or equal to the threshold, one per line, in the original order.":
        "Lê N, depois um limite e depois N números inteiros. Imprime só os números maiores ou iguais ao limite, um por linha, pela ordem original.",
    "The threshold comes before the numbers": "O limite vem antes dos números",
    "A filter keeps the values whose predicate is true": "Um filter guarda os valores cujo predicado é verdadeiro",
    "Keep the original order and print one per line": "Mantém a ordem original e imprime um por linha",
    "Read N, then N whole numbers. Print the sum of the squares of those numbers.":
        "Lê N e depois N números inteiros. Imprime a soma dos quadrados desses números.",
    "Square each value before adding it": "Eleva cada valor ao quadrado antes de o somar",
    "A fold or a reduce accumulates a single number": "Um fold ou reduce acumula um só número",
    "Pick a type wide enough: squares outgrow 32 bits quickly":
        "Escolhe um tipo suficientemente largo: os quadrados passam dos 32 bits depressa",

    # ---- conceitos ----
    "What does a generic type parameter buy a function or a class?":
        "O que ganha uma função ou classe com um parâmetro de tipo genérico?",
    "One implementation that works for many types, checked by the compiler":
        "Uma implementação que serve muitos tipos, verificada pelo compilador",
    "A version of the function for every call, generated at runtime":
        "Uma versão da função por cada chamada, gerada em execução",
    "The ability to change a variable's type while the program runs":
        "A capacidade de mudar o tipo de uma variável durante a execução",
    "Automatic conversion between unrelated types":
        "Conversão automática entre tipos sem relação",
    "The compiler checks each use against the type that was passed in, so one body serves many types.":
        "O compilador verifica cada uso contra o tipo passado, por isso um só corpo serve muitos tipos.",
    "What is type inference?": "O que é inferência de tipos?",
    "The runtime changing a variable's type as needed":
        "O runtime mudar o tipo de uma variável conforme precisa",
    "The compiler deduces the type of a variable from the value assigned to it":
        "O compilador deduz o tipo de uma variável a partir do valor que lhe é atribuído",
    "A cast inserted wherever the type is unclear":
        "Um cast inserido onde o tipo não é claro",
    "A warning that appears when types do not match":
        "Um aviso que aparece quando os tipos não coincidem",
    "The type is fixed at that point; the annotation is simply written for you.":
        "O tipo fica fixo nesse ponto; a anotação é apenas escrita por ti.",
    "What is a lambda?": "O que é um lambda?",
    "A function that can only be called once": "Uma função que só pode ser chamada uma vez",
    "A function stored in a file of its own": "Uma função guardada no seu próprio ficheiro",
    "A function without a name, written where it is used":
        "Uma função sem nome, escrita onde é usada",
    "A function with no parameters at all": "Uma função sem parâmetros nenhuns",
    "Lambdas exist to be passed to another function, so they read best right at the call site.":
        "Os lambdas existem para serem passados a outra função, por isso lêem-se melhor no local da chamada.",
    "A lambda that returns another lambda": "Um lambda que devolve outro lambda",
    "A function that closes over nothing": "Uma função que não captura nada",
    "A class with a single method": "Uma classe com um só método",
    "A lambda that also captures values from the surrounding scope":
        "Um lambda que também captura valores do âmbito à volta",
    "The captured variables travel with the function, which is why later calls still see them.":
        "As variáveis capturadas viajam com a função, e é por isso que as chamadas seguintes ainda as vêem.",
    "What makes a function higher-order?":
        "O que torna uma função de ordem superior?",
    "It takes another function as an argument or returns one":
        "Recebe outra função como argumento ou devolve uma",
    "It is written above the entry point": "Está escrita acima do ponto de entrada",
    "It calls itself": "Chama-se a si própria",
    "It has more than three parameters": "Tem mais de três parâmetros",
    "Higher-order functions let behaviour be passed in instead of hard-coded.":
        "As funções de ordem superior deixam o comportamento ser passado em vez de fixado no código.",
    "What does map apply to every element of a collection?":
        "O que aplica o map a cada elemento de uma coleção?",
    "A filter, keeping only the elements that pass": "Um filtro, guardando só os elementos que passam",
    "A function, producing a new collection of the results":
        "Uma função, produzindo uma nova coleção com os resultados",
    "A sum, reducing the collection to one number": "Uma soma, reduzindo a coleção a um número",
    "A sort, ordering the elements": "Uma ordenação, dispondo os elementos",
    "The length never changes under map: every input element becomes one output element.":
        "O comprimento nunca muda com o map: cada elemento de entrada dá um de saída.",
    "The first element that fails the predicate": "O primeiro elemento que falha o predicado",
    "Every element, transformed": "Todos os elementos, transformados",
    "The elements for which the given predicate is true":
        "Os elementos para os quais o predicado dado é verdadeiro",
    "A single combined value": "Um só valor combinado",
    "Filter shrinks or keeps the collection; it never invents new elements.":
        "O filter encolhe ou mantém a coleção; nunca inventa elementos novos.",
    "What does a fold or a reduce produce?":
        "O que produz um fold ou reduce?",
    "A collection of the same length": "Uma coleção do mesmo comprimento",
    "A collection of the passing elements": "Uma coleção dos elementos que passam",
    "A sorted copy of the collection": "Uma cópia ordenada da coleção",
    "One value, accumulated from the whole collection":
        "Um só valor, acumulado a partir da coleção toda",
    "Each step combines the accumulator with the next element, so the result is a single value.":
        "Cada passo combina o acumulador com o elemento seguinte, por isso o resultado é um só valor.",
    "Why are iterators often called lazy?":
        "Porque é que os iteradores são muitas vezes chamados preguiçosos?",
    "Each element is computed only when it is asked for":
        "Cada elemento só é calculado quando é pedido",
    "They run on a background thread": "Correm numa thread em segundo plano",
    "They refuse to work on empty collections": "Recusam-se a trabalhar em coleções vazias",
    "They sort elements before yielding them": "Ordenam os elementos antes de os dar",
    "Laziness lets a pipeline stop early and never builds the whole intermediate list.":
        "A preguiça deixa um pipeline parar cedo e nunca constrói a lista intermédia toda.",
    "What is a method reference or a function pointer used for?":
        "Para que serve uma referência a método ou um ponteiro para função?",
    "Creating a copy of a function": "Criar uma cópia de uma função",
    "Passing an existing function where a lambda would only wrap it":
        "Passar uma função existente onde um lambda só a envolveria",
    "Marking a function as private": "Marcar uma função como privada",
    "Calling a function without its arguments": "Chamar uma função sem os seus argumentos",
    "Where the body just forwards to a named function, the reference is shorter than the lambda.":
        "Quando o corpo só encaminha para uma função com nome, a referência é mais curta do que o lambda.",
    "What does an optional or nullable type express?":
        "O que exprime um tipo opcional ou anulável?",
    "A value that can be of any type": "Um valor que pode ser de qualquer tipo",
    "A value that is never null": "Um valor que nunca é nulo",
    "A value that may be absent, checked by the compiler":
        "Um valor que pode faltar, verificado pelo compilador",
    "A value stored on the heap": "Um valor guardado no heap",
    "The point is that absence becomes part of the type, not a surprise at runtime.":
        "O ponto é que a ausência passa a fazer parte do tipo, não uma surpresa em execução.",
    "What does a null-coalescing default provide?":
        "O que fornece um valor por omissão para nulos?",
    "A way to ignore nulls in comparisons": "Uma forma de ignorar nulos nas comparações",
    "A cast from null to a number": "Um cast de nulo para número",
    "A faster null check": "Uma verificação de nulo mais rápida",
    "A value to use when the optional turns out to be empty":
        "Um valor a usar quando o opcional se revela vazio",
    "One expression covers both branches: use the value if present, the default otherwise.":
        "Uma expressão cobre os dois ramos: usa o valor se existir, o por omissão caso contrário.",
    "What is pattern matching?": "O que é pattern matching?",
    "Testing a value against several shapes and binding what matches":
        "Testar um valor contra várias formas e ligar o que corresponde",
    "Comparing two strings for equality": "Comparar duas strings para igualdade",
    "Sorting values by a pattern": "Ordenar valores por um padrão",
    "Repeating an action a fixed number of times": "Repetir uma ação um número fixo de vezes",
    "Each arm names the shape it handles, so the compiler can prove the cases were covered.":
        "Cada braço nomeia a forma que trata, por isso o compilador pode provar que os casos foram cobertos.",
    "What does destructuring a tuple or a record do?":
        "O que faz desestruturar um tuple ou um record?",
    "Copies the record into a new file": "Copia o record para um ficheiro novo",
    "Pulls the parts out into named variables in one step":
        "Tira as partes para variáveis com nome num só passo",
    "Removes the fields that are zero": "Remove os campos que são zero",
    "Sorts the fields alphabetically": "Ordena os campos alfabeticamente",
    "Instead of indexing part by part, the whole shape is unpacked at once.":
        "Em vez de indexar parte a parte, a forma toda é desempacotada de uma vez.",
    "What does immutability buy a program?":
        "O que ganha um programa com a imutabilidade?",
    "Faster arithmetic on every value": "Aritmética mais rápida em cada valor",
    "Smaller memory use by default": "Menos uso de memória por omissão",
    "Values that cannot change cannot cause surprise later":
        "Valores que não podem mudar não causam surpresas mais tarde",
    "Automatic parallel execution": "Execução paralela automática",
    "When nothing mutates, reading a value never has to worry about who else is writing it.":
        "Quando nada muda, ler um valor nunca tem de se preocupar com quem mais o escreve.",
    "What does RAII, using, or try-with-resources guarantee?":
        "O que garante RAII, using ou try-with-resources?",
    "A resource is shared between threads": "Um recurso é partilhado entre threads",
    "A resource is released as soon as it is created": "Um recurso é libertado logo que é criado",
    "A resource is locked while the program runs": "Um recurso fica bloqueado enquanto o programa corre",
    "A resource is released when its scope ends, even on an error path":
        "Um recurso é libertado quando o seu âmbito termina, mesmo num caminho de erro",
    "Cleanup is tied to scope, so an early return or an exception cannot leak it.":
        "A limpeza está ligada ao âmbito, por isso um retorno antecipado ou uma exceção não a podem perder.",
    "What is an extension method or a trait?":
        "O que é um método de extensão ou um trait?",
    "New behaviour added to an existing type without changing it":
        "Comportamento novo acrescentado a um tipo existente sem o mudar",
    "A subclass that replaces the original type": "Uma subclasse que substitui o tipo original",
    "A method that can only be called once": "Um método que só pode ser chamado uma vez",
    "A field added to every record": "Um campo acrescentado a cada record",
    "The type stays as it is; the behaviour is attached from the outside.":
        "O tipo fica como está; o comportamento é ligado de fora.",
    "What is an expression-bodied member?":
        "O que é um membro com corpo de expressão?",
    "A member that returns nothing": "Um membro que não devolve nada",
    "A method or a property written as a single expression instead of a block":
        "Um método ou propriedade escrito como uma só expressão em vez de um bloco",
    "A member defined inside a lambda": "Um membro definido dentro de um lambda",
    "A member with no parameters": "Um membro sem parâmetros",
    "Short definitions read as a formula, which suits tiny transforms.":
        "As definições curtas lêem-se como uma fórmula, o que serve bem para transformações pequenas.",
    "What is the risk of a shared mutable variable in concurrent code?":
        "Qual é o risco de uma variável mutável partilhada em código concorrente?",
    "The variable uses twice the memory": "A variável usa o dobro da memória",
    "The compiler refuses to compile it": "O compilador recusa compilá-la",
    "Two writers can interleave and lose each other's updates":
        "Dois escritores podem intercalar-se e perder as atualizações um do outro",
    "Readers always see partial values": "Os leitores vêem sempre valores parciais",
    "Interleaving depends on timing, so the bug tends to appear only sometimes.":
        "O intercalar depende do tempo, por isso o bug tende a aparecer só às vezes.",
    "What does a pure function promise?":
        "O que promete uma função pura?",
    "It never calls another function": "Nunca chama outra função",
    "It always runs in constant time": "Corre sempre em tempo constante",
    "It only works on numbers": "Só funciona com números",
    "The same input always gives the same output, with no side effects":
        "A mesma entrada dá sempre a mesma saída, sem efeitos secundários",
    "Purity is what makes a function safe to reuse, to cache, and to run in parallel.":
        "É a pureza que torna uma função segura para reutilizar, guardar em cache e correr em paralelo.",
    "What does composing pipelines mean?":
        "O que significa compor pipelines?",
    "Chaining small transformations so data flows through them":
        "Encadear pequenas transformações para os dados passarem por elas",
    "Merging two collections into one": "Juntar duas coleções numa",
    "Sorting a collection in place": "Ordenar uma coleção no local",
    "Splitting a collection by a predicate": "Dividir uma coleção por um predicado",
    "Each stage takes what the previous one produced, so the whole reads as one sentence.":
        "Cada etapa recebe o que a anterior produziu, por isso o todo lê-se como uma frase.",
    "What does string interpolation replace?":
        "O que substitui a interpolação de strings?",
    "Comparing strings for equality": "Comparar strings para igualdade",
    "Building text by concatenation or by format placeholders":
        "Construir texto por concatenação ou por marcadores de formato",
    "Converting strings to numbers": "Converter strings em números",
    "Trimming whitespace from strings": "Aparar espaços das strings",
    "The values sit inside the literal, so the text and its pieces stay together.":
        "Os valores ficam dentro do literal, por isso o texto e as suas peças ficam juntos.",
    "What do named or optional parameters give a caller?":
        "O que dão os parâmetros com nome ou opcionais a quem chama?",
    "A way to reorder the parameters arbitrarily": "Uma forma de reordenar os parâmetros à vontade",
    "A way to skip type checking": "Uma forma de saltar a verificação de tipos",
    "The ability to pass only the arguments that matter, by name":
        "A capacidade de passar só os argumentos que importam, pelo nome",
    "A way to make parameters mutable": "Uma forma de tornar os parâmetros mutáveis",
    "The call reads like the definition, which removes a whole class of silent mistakes.":
        "A chamada lê-se como a definição, o que remove toda uma classe de erros silenciosos.",
    "What does yield or an iterator protocol provide?":
        "O que fornece o yield ou um protocolo de iterador?",
    "A way to run two loops at once": "Uma forma de correr dois ciclos ao mesmo tempo",
    "A way to exit a loop early": "Uma forma de sair de um ciclo cedo",
    "A way to store all values in memory": "Uma forma de guardar todos os valores em memória",
    "A way to produce a sequence one value at a time":
        "Uma forma de produzir uma sequência um valor de cada vez",
    "The producer pauses after each value, so the consumer never needs the whole list.":
        "O produtor faz uma pausa depois de cada valor, por isso o consumidor nunca precisa da lista toda.",
    "What does enumerating with an index add to a loop?":
        "O que acrescenta enumerar com índice a um ciclo?",
    "The position of each element next to the element itself":
        "A posição de cada elemento ao lado do próprio elemento",
    "A counter of the matching elements": "Um contador dos elementos que correspondem",
    "The length of the collection": "O comprimento da coleção",
    "A sorted order for the elements": "Uma ordem ordenada para os elementos",
    "Index-aware code prints ranks, compares neighbours, and skips every other element.":
        "O código que conhece o índice imprime posições, compara vizinhos e salta elementos alternados.",
    "What does sorting with a key or a comparator do?":
        "O que faz ordenar com uma chave ou um comparador?",
    "Removes the elements that compare equal": "Remove os elementos que comparam iguais",
    "Orders elements by a value derived from each element":
        "Ordena os elementos por um valor derivado de cada um",
    "Reverses the collection twice": "Inverte a coleção duas vezes",
    "Sorts a copy and leaves the original untouched by accident":
        "Ordena uma cópia e deixa o original intacto por acidente",
    "The key function says what before means, instead of relying on the natural order.":
        "A função chave diz o que significa antes, em vez de depender da ordem natural.",
    "When is a plain loop better than a stream pipeline?":
        "Quando é um ciclo simples melhor do que um pipeline de streams?",
    "Whenever the collection has more than ten elements":
        "Sempre que a coleção tem mais de dez elementos",
    "Whenever the code must also compile on an older version":
        "Sempre que o código tem de compilar também numa versão antiga",
    "When the body is long or has side effects the pipeline would hide":
        "Quando o corpo é longo ou tem efeitos secundários que o pipeline esconderia",
    "Never; a pipeline is always clearer": "Nunca; um pipeline é sempre mais claro",
    "Readability is the tie-breaker: a pipeline that hides what happens loses to a loop that shows it.":
        "A legibilidade desempata: um pipeline que esconde o que acontece perde para um ciclo que o mostra.",
    "What is a record or a data class?":
        "O que é um record ou uma data class?",
    "A type that stores rows from a database": "Um tipo que guarda linhas de uma base de dados",
    "A type with no fields at all": "Um tipo sem campos nenhuns",
    "A type that cannot be compared": "Um tipo que não pode ser comparado",
    "A type whose purpose is holding named values":
        "Um tipo cujo propósito é guardar valores com nome",
    "Records trade behaviour for shape: the fields say what it is.":
        "Os records trocam comportamento por forma: os campos dizem o que é.",
    "What does avoiding null with a default empty collection buy?":
        "O que se ganha ao evitar nulos com uma coleção vazia por omissão?",
    "Callers never have to check for absence before looping":
        "Quem chama nunca tem de verificar a ausência antes de iterar",
    "A collection that cannot be modified": "Uma coleção que não pode ser modificada",
    "A collection stored on the stack": "Uma coleção guardada na pilha",
    "A collection that sorts itself": "Uma coleção que se ordena a si própria",
    "An empty collection behaves like any other, so the special case simply disappears.":
        "Uma coleção vazia comporta-se como qualquer outra, por isso o caso especial desaparece.",
    "What is the common thread of modern language idioms?":
        "Qual é o fio comum dos idiomas modernos?",
    "Use the lowest-level construct available": "Usar a construção de mais baixo nível disponível",
    "Say what should happen, not the steps of how to do it":
        "Dizer o que deve acontecer, não os passos de como o fazer",
    "Avoid functions shorter than five lines": "Evitar funções com menos de cinco linhas",
    "Prefer mutation over copying": "Preferir a mutação à cópia",
    "The machine still takes the same steps; the source simply stops spelling them out.":
        "A máquina dá os mesmos passos; o código-fonte apenas deixa de os soletrar.",
}
