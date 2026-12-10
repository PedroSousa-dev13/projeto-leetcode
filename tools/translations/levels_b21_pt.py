"""Traducoes do nivel 21 (o intruso) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 21: meta ----
    "Spot the Odd One Out": "Encontra o Intruso",
    "Which of these is not a linear data structure?":
        "Qual destas não é uma estrutura de dados linear?",
    "A binary tree": "Uma árvore binária",
    "A tree branches: one node leads to two, so the elements stop forming a single line.":
        "Uma árvore ramifica: um nó leva a dois, por isso os elementos deixam de formar uma só linha.",
    "Which of these is not a comparison operator?":
        "Qual destes não é um operador de comparação?",
    "A single equals sign assigns a value; comparing two values needs the double sign.":
        "Um só sinal de igual atribui um valor; comparar dois valores precisa do sinal duplo.",
    "Which of these is not a primitive type?":
        "Qual destes não é um tipo primitivo?",
    "Integer": "Inteiro",
    "Boolean": "Booleano",
    "Array": "Array",
    "Character": "Caractere",
    "An array is built from primitives and holds several values, which makes it a composite type.":
        "Um array é construído com primitivos e guarda vários valores, o que o torna um tipo composto.",
    "Which of these is not a valid index in an array of five elements?":
        "Qual destes não é um índice válido num array de cinco elementos?",
    "With zero-based indexing the last valid position is four, so five already falls outside.":
        "Com índices a começar em zero a última posição válida é quatro, por isso cinco já fica fora.",
    "Which of these is not a property of a stack?":
        "Qual destas não é uma propriedade de uma pilha?",
    "The oldest element leaves first": "O elemento mais antigo sai primeiro",
    "The newest element leaves first": "O elemento mais novo sai primeiro",
    "It supports push and pop": "Suporta push e pop",
    "It can be built on an array": "Pode ser construída sobre um array",
    "A stack removes whatever arrived most recently; serving the oldest first is a queue.":
        "Uma pilha remove o que chegou mais recentemente; servir o mais antigo primeiro é uma fila.",
    "Which of these is not a property of a queue?":
        "Qual destas não é uma propriedade de uma fila?",
    "It supports enqueue and dequeue": "Suporta enqueue e dequeue",
    "It can be built on a linked list": "Pode ser construída sobre uma lista ligada",
    "A queue serves whoever arrived first, so the newest element waits at the back.":
        "Uma fila serve quem chegou primeiro, por isso o elemento mais novo espera no fim.",
    "Which of these is not a reason to split code into functions?":
        "Qual destas não é uma razão para dividir o código em funções?",
    "It removes duplication": "Remove a duplicação",
    "It gives a name to an idea": "Dá um nome a uma ideia",
    "It makes the compiler skip type checks": "Faz o compilador saltar as verificações de tipos",
    "It makes testing easier": "Facilita os testes",
    "Splitting code organises it for people; the compiler still checks every type.":
        "Dividir o código organiza-o para as pessoas; o compilador continua a verificar todos os tipos.",
    "Which of these is not a sorting algorithm?":
        "Qual destes não é um algoritmo de ordenação?",
    "Breadth-first search walks the edges of a graph and never orders a collection.":
        "A pesquisa em largura percorre as arestas de um grafo e nunca ordena uma coleção.",
    "Which of these is not a search algorithm?":
        "Qual destes não é um algoritmo de pesquisa?",
    "Linear search": "Pesquisa linear",
    "Selection sort arranges values in order; the other three look for one value.":
        "O selection sort dispõe os valores por ordem; os outros três procuram um valor.",
    "Which of these is not required for binary search to work?":
        "Qual destes não é necessário para a pesquisa binária funcionar?",
    "Sorted data": "Dados ordenados",
    "Random access by index": "Acesso aleatório por índice",
    "A way to compare elements": "Uma forma de comparar elementos",
    "Binary search has to jump straight to the middle, which an array allows and a list does not.":
        "A pesquisa binária tem de saltar direto para o meio, o que um array permite e uma lista não.",
    "Which of these is not part of a while loop?":
        "Qual destas não faz parte de um ciclo while?",
    "A condition": "Uma condição",
    "A body": "Um corpo",
    "A way to end": "Uma forma de terminar",
    "A loop repeats work until the condition fails; it does not produce a value of its own.":
        "Um ciclo repete trabalho até a condição falhar; não produz um valor próprio.",
    "Which of these is not a common cause of an infinite loop?":
        "Qual destas não é uma causa comum de um ciclo infinito?",
    "A condition that never becomes false": "Uma condição que nunca fica falsa",
    "Forgetting to update the counter": "Esquecer-se de atualizar o contador",
    "Comparing the wrong variable": "Comparar a variável errada",
    "Updating the loop variable inside the body": "Atualizar a variável do ciclo dentro do corpo",
    "Updating the variable is exactly what lets the loop finish; the other three keep it running.":
        "Atualizar a variável é exatamente o que deixa o ciclo terminar; as outras três mantêm-no a correr.",
    "Which of these is not a way to handle an error?":
        "Qual destas não é uma forma de tratar um erro?",
    "Ignoring it and hoping": "Ignorá-lo e esperar",
    "Returning an error value": "Devolver um valor de erro",
    "Raising an exception": "Lançar uma exceção",
    "Logging it and stopping": "Registá-lo e parar",
    "An ignored error still happened; the other three make it visible to someone.":
        "Um erro ignorado aconteceu na mesma; as outras três tornam-no visível a alguém.",
    "Which of these is not a property of a hash table?":
        "Qual destas não é uma propriedade de uma tabela de hash?",
    "Lookup is constant on average": "A procura é constante em média",
    "Keys are kept in sorted order": "As chaves ficam por ordem",
    "It uses a hash function": "Usa uma função de hash",
    "Two keys can collide": "Duas chaves podem colidir",
    "A hash table scatters keys by their hash, so keeping them ordered is not part of the deal.":
        "Uma tabela de hash espalha as chaves pelo hash, por isso mantê-las ordenadas não faz parte do acordo.",
    "Which of these is not true of a linked list?":
        "Qual destas não é verdade numa lista ligada?",
    "Inserting at the front is constant time": "Inserir à frente é tempo constante",
    "Each node points to the next": "Cada nó aponta para o seguinte",
    "Reading the element at position n is constant time": "Ler o elemento na posição n é tempo constante",
    "It grows without copying everything": "Cresce sem copiar tudo",
    "Reaching position n means walking n links, which makes access linear.":
        "Chegar à posição n significa percorrer n ligações, o que torna o acesso linear.",
    "Which of these is not a graph traversal?":
        "Qual destes não é uma travessia de grafo?",
    "A topological sort": "Uma ordenação topológica",
    "Binary search assumes order and halves a range; it never walks an edge.":
        "A pesquisa binária assume ordem e divide um intervalo a meio; nunca percorre uma aresta.",
    "Which of these is not a growth class?":
        "Qual destas não é uma classe de crescimento?",
    "O(1/n)": "O(1/n)",
    "Work cannot shrink as the input grows, so dividing by n is not a class of its own.":
        "O trabalho não pode encolher quando a entrada cresce, por isso dividir por n não é uma classe própria.",
    "Which of these is not true of recursion?":
        "Qual destas não é verdade na recursão?",
    "It needs a base case": "Precisa de um caso base",
    "It always uses less memory than a loop": "Usa sempre menos memória do que um ciclo",
    "Each call keeps its own state": "Cada chamada mantém o seu estado",
    "It can overflow the stack": "Pode transbordar a pilha",
    "Every pending call sits on the stack, so recursion usually costs more memory.":
        "Cada chamada pendente fica na pilha, por isso a recursão costuma custar mais memória.",
    "Which of these is not a benefit of a clear variable name?":
        "Qual destas não é uma vantagem de um nome de variável claro?",
    "It explains the intent": "Explica a intenção",
    "It makes review easier": "Facilita a revisão",
    "It makes the program compile faster": "Faz o programa compilar mais depressa",
    "It reduces the comments needed": "Reduz os comentários necessários",
    "Names are read by people; the compiler treats every name the same way.":
        "Os nomes são lidos por pessoas; o compilador trata todos os nomes da mesma forma.",
    "Which of these is not a test case worth writing?":
        "Qual destes não é um caso de teste que valha a pena escrever?",
    "The empty input": "A entrada vazia",
    "The largest allowed input": "A maior entrada permitida",
    "An input at the boundary": "Uma entrada no limite",
    "Only the input that already works": "Só a entrada que já funciona",
    "A test that repeats a path already known to pass proves nothing new.":
        "Um teste que repete um caminho que já se sabe passar não prova nada de novo.",
    "Which of these is not a reason a program crashes?":
        "Qual destas não é uma razão para um programa rebentar?",
    "The code has no comments": "O código não tem comentários",
    "Reading past the end of an array": "Ler para lá do fim de um array",
    "Dereferencing a missing value": "Desreferenciar um valor em falta",
    "Comments disappear at compile time, so they cannot make a running program fail.":
        "Os comentários desaparecem na compilação, por isso não podem fazer falhar um programa em execução.",
    "Which of these is not a boolean operator?":
        "Qual destes não é um operador booleano?",
    "and": "and",
    "maybe": "maybe",
    "or": "or",
    "not": "not",
    "A boolean operator has to answer true or false, and maybe answers neither.":
        "Um operador booleano tem de responder verdadeiro ou falso, e o maybe não responde nem um nem outro.",
    "Which of these is not a string operation?":
        "Qual destas não é uma operação de texto?",
    "Taking the length": "Obter o comprimento",
    "Joining two strings": "Juntar duas strings",
    "Rounding to the nearest integer": "Arredondar para o inteiro mais próximo",
    "Extracting a substring": "Extrair uma substring",
    "Rounding turns one number into another and never touches text.":
        "Arredondar transforma um número noutro e nunca toca em texto.",
    "Which of these is not an integer?": "Qual destes não é um inteiro?",
    "An integer has no fractional part, and 3.5 has one.":
        "Um inteiro não tem parte fracionária, e o 3.5 tem.",
    "Which of these is not a scope?": "Qual destes não é um âmbito?",
    "The colour of the terminal": "A cor do terminal",
    "A function body": "O corpo de uma função",
    "A loop body": "O corpo de um ciclo",
    "A block of code": "Um bloco de código",
    "A scope is a region where a name is visible, not a setting of the window.":
        "Um âmbito é uma região onde um nome é visível, não uma definição da janela.",
    "Which of these is not a way to avoid duplicating code?":
        "Qual destas não é uma forma de evitar duplicar código?",
    "Extracting a function": "Extrair uma função",
    "Pasting the block a second time": "Colar o bloco uma segunda vez",
    "Using a loop": "Usar um ciclo",
    "Passing a parameter": "Passar um parâmetro",
    "Pasting is the duplication itself; the other three remove it.":
        "Colar é a própria duplicação; as outras três removem-na.",
    "Which of these is not a characteristic of a good function?":
        "Qual destas não é uma característica de uma boa função?",
    "It has one job": "Tem uma só tarefa",
    "Its name says what it does": "O nome diz o que faz",
    "It does several unrelated things": "Faz várias coisas sem relação",
    "It is easy to test": "É fácil de testar",
    "A function with many jobs is hard to name, hard to test and hard to reuse.":
        "Uma função com muitas tarefas é difícil de nomear, de testar e de reutilizar.",
    "Which of these is not a reason to prefer an array over a linked list?":
        "Qual destas não é uma razão para preferir um array a uma lista ligada?",
    "You read by index very often": "Lês por índice muitas vezes",
    "You want the values close in memory": "Queres os valores juntos na memória",
    "You know the size up front": "Sabes o tamanho de antemão",
    "You insert in the middle very often": "Inseres no meio muitas vezes",
    "Inserting in the middle shifts elements in an array, which is exactly where a list wins.":
        "Inserir no meio desloca elementos num array, e é exatamente aí que a lista ganha.",
    "Which of these is not a step of the debugging loop?":
        "Qual destes não é um passo do ciclo de depuração?",
    "Guessing until it works": "Adivinhar até funcionar",
    "Reproducing the fault": "Reproduzir a falha",
    "Forming a hypothesis": "Formar uma hipótese",
    "Confirming the fix": "Confirmar a correção",
    "Guessing skips the evidence; the other three are how the evidence gets built.":
        "Adivinhar salta as provas; as outras três são a forma de as construir.",
    "Which of these is not true about the size of a problem?":
        "Qual destas não é verdade sobre o tamanho de um problema?",
    "Some work does not depend on the input": "Há trabalho que não depende da entrada",
    "Bigger input always means slower code": "Entrada maior significa sempre código mais lento",
    "Reading the input already costs something": "Ler a entrada já custa algo",
    "Doubling the input can double the work": "Duplicar a entrada pode duplicar o trabalho",
    "Constant work ignores the input size, so growth is not automatic.":
        "O trabalho constante ignora o tamanho da entrada, por isso o crescimento não é automático.",
}
