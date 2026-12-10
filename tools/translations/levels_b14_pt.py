"""Traducoes do nivel 14 (pilhas) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 14: meta ----
    "Stacks": "Pilhas",
    "A stack only ever touches its top, and that single rule solves bracket matching, postfix arithmetic and the next-greater problem in one pass.":
        "Uma pilha só toca no topo, e essa única regra resolve parênteses, aritmética posfixa e o próximo maior numa só passagem.",
    "Balanced Brackets": "Parênteses Equilibrados",
    "Read one string made only of the characters ()[]{} and decide whether every bracket is closed by the matching kind, in the right order. Print yes when the string is balanced and no otherwise. A stack is the natural tool: an opening bracket waits on top until its closing partner arrives.":
        "Lê uma string feita só com os caracteres ()[]{} e decide se cada parêntese é fechado pelo tipo correspondente, na ordem certa. Imprime yes quando a string está equilibrada e no caso contrário. A pilha é a ferramenta natural: um parêntese de abertura espera no topo até chegar o seu par de fecho.",
    "Push every opening bracket; a closing bracket must match the element on top.":
        "Empilha cada parêntese de abertura; um de fecho tem de corresponder ao elemento do topo.",
    "The string is balanced only if the stack is empty at the end as well.":
        "A string só está equilibrada se a pilha também estiver vazia no fim.",
    "Next Greater Element": "Próximo Elemento Maior",
    "Read n followed by n integers. For each position print the first value to its right that is strictly greater, or -1 when there is none. Print the answers on one line separated by single spaces. Scanning with a stack of still-unanswered positions does this in one pass.":
        "Lê n e depois n inteiros. Para cada posição imprime o primeiro valor à sua direita que seja estritamente maior, ou -1 se não houver. Imprime as respostas numa linha, separadas por um só espaço. Percorrer com uma pilha de posições ainda sem resposta faz isto numa só passagem.",
    "Keep the positions that are still waiting for a greater value, in decreasing value order.":
        "Guarda as posições que ainda esperam um valor maior, por ordem decrescente de valor.",
    "When the current value is greater than the top, it answers that position; pop and repeat.":
        "Quando o valor atual é maior do que o do topo, responde a essa posição; retira e repete.",
    "Evaluate Postfix": "Avaliar Posfixa",
    "Read n followed by n tokens forming a postfix expression: integers and the operators +, - and *. Print the integer result. Every operator applies to the two most recent values, so a stack of operands evaluates the whole expression in one left-to-right pass.":
        "Lê n e depois n tokens que formam uma expressão posfixa: inteiros e os operadores +, - e *. Imprime o resultado inteiro. Cada operador aplica-se aos dois valores mais recentes, por isso uma pilha de operandos avalia a expressão toda numa só passagem da esquerda para a direita.",
    "Numbers are pushed; an operator pops two values, computes, and pushes the result back.":
        "Os números são empilhados; um operador retira dois valores, calcula e volta a empilhar o resultado.",
    "The second value popped is the left operand: order matters for subtraction.":
        "O segundo valor retirado é o operando da esquerda: a ordem importa na subtração.",

    # ---- conceitos ----
    "Which end of a stack do push and pop operate on?":
        "Em que extremo da pilha atuam o push e o pop?",
    "The top, the end written most recently": "No topo, o extremo escrito mais recentemente",
    "The bottom, where the first element sits": "No fundo, onde está o primeiro elemento",
    "Either end, whichever the caller picks": "Em qualquer extremo, à escolha de quem chama",
    "The element in the middle": "No elemento do meio",
    "A stack only ever touches its top, which is why the newest element is the first one to leave.":
        "Uma pilha só toca no topo, e é por isso que o elemento mais novo é o primeiro a sair.",
    "In what order does a stack hand elements back?":
        "Em que ordem uma pilha devolve os elementos?",
    "First in, first out": "O primeiro a entrar é o primeiro a sair",
    "Last in, first out": "O último a entrar é o primeiro a sair",
    "Smallest value first": "O menor valor primeiro",
    "The order they were inserted": "Pela ordem em que foram inseridos",
    "Push places an element on top and pop removes from the top, so the most recent arrival leaves first.":
        "O push põe um elemento no topo e o pop retira do topo, por isso o mais recente sai primeiro.",
    "What must code do before calling pop on a stack?":
        "O que tem o código de fazer antes de chamar pop numa pilha?",
    "Sort the stack": "Ordenar a pilha",
    "Copy the whole stack": "Copiar a pilha toda",
    "Check that the stack is not empty": "Verificar que a pilha não está vazia",
    "Nothing, pop is always safe": "Nada, o pop é sempre seguro",
    "Popping an empty stack is an underflow: the operation has no element to return.":
        "Retirar de uma pilha vazia é um underflow: a operação não tem elemento para devolver.",
    "What is the cost of push and pop on a stack backed by a dynamic array?":
        "Qual é o custo do push e do pop numa pilha apoiada num array dinâmico?",
    "O(n) every time": "O(n) de cada vez",
    "O(1) amortised": "O(1) amortizado",
    "Each push is constant work, and the rare resize is paid for across the pushes that caused it.":
        "Cada push é trabalho constante, e o redimensionamento raro é pago pelos pushes que o provocaram.",
    "Which structure fits checking that brackets are balanced?":
        "Que estrutura serve para verificar se os parênteses estão equilibrados?",
    "A queue": "Uma fila",
    "A sorted list": "Uma lista ordenada",
    "Every closing bracket must match the most recent opening one, which is exactly the last element pushed.":
        "Cada parêntese de fecho tem de corresponder ao de abertura mais recente, que é exatamente o último empilhado.",
    "What does peek do on a stack?": "O que faz o peek numa pilha?",
    "Removes the top element": "Remove o elemento do topo",
    "Returns the top element without removing it": "Devolve o elemento do topo sem o remover",
    "Returns the bottom element": "Devolve o elemento do fundo",
    "Empties the stack": "Esvazia a pilha",
    "Peek exists so code can inspect the top while leaving the stack unchanged.":
        "O peek existe para o código inspecionar o topo sem mudar a pilha.",
    "In an array-backed stack, what does the index of the top element also tell you?":
        "Numa pilha apoiada num array, o que mais diz o índice do elemento do topo?",
    "How much memory the array reserved": "Quanta memória o array reservou",
    "The largest value stored": "O maior valor guardado",
    "How many elements the stack currently holds": "Quantos elementos a pilha tem agora",
    "How many pushes ever happened": "Quantos pushes já aconteceram",
    "The top index is the count minus one, so it doubles as the size of the stack.":
        "O índice do topo é a contagem menos um, por isso serve também de tamanho da pilha.",
    "What happens to the elements under the top when you push?":
        "O que acontece aos elementos debaixo do topo quando fazes push?",
    "They move down one slot": "Descem um lugar",
    "They are re-sorted": "São reordenados",
    "They are discarded": "São descartados",
    "They stay exactly where they are": "Ficam exatamente onde estão",
    "A push only writes a new top; everything already stored keeps its position and order.":
        "Um push só escreve um novo topo; tudo o que já está guardado mantém a posição e a ordem.",
    "Why does a recursive function grow the call stack?":
        "Porque é que uma função recursiva faz crescer a pilha de chamadas?",
    "Each call keeps its own frame until it returns":
        "Cada chamada mantém o seu frame até retornar",
    "Each call copies the previous result": "Cada chamada copia o resultado anterior",
    "Recursion allocates a new thread": "A recursão aloca uma nova thread",
    "The compiler stores calls in a file": "O compilador guarda as chamadas num ficheiro",
    "A frame holds the local state of one call, so nested calls pile up until they unwind.":
        "Um frame guarda o estado local de uma chamada, por isso as chamadas encadeadas acumulam-se até desenrolarem.",
    "What is a stack overflow?": "O que é um stack overflow?",
    "Popping from an empty stack": "Retirar de uma pilha vazia",
    "Pushing beyond the space reserved for the stack":
        "Empilhar para lá do espaço reservado para a pilha",
    "A stack that holds strings": "Uma pilha que guarda textos",
    "Two stacks sharing memory": "Duas pilhas a partilhar memória",
    "The stack has a fixed region; exceeding it is a fatal error rather than a recoverable one.":
        "A pilha tem uma região fixa; excedê-la é um erro fatal, não recuperável.",
    "Which traversal uses an explicit stack to avoid recursion?":
        "Que travessia usa uma pilha explícita para evitar recursão?",
    "Breadth-first search": "Pesquisa em largura",
    "Binary search": "Pesquisa binária",
    "Depth-first search": "Pesquisa em profundidade",
    "DFS dives as deep as it can and needs to remember the way back, which is a last-in-first-out job.":
        "A DFS mergulha o mais fundo que pode e precisa de lembrar o caminho de volta, o que é trabalho de último a entrar, primeiro a sair.",
    "What is the value of the postfix expression 3 4 +?":
        "Qual é o valor da expressão posfixa 3 4 +?",
    "Postfix applies the operator to the two values before it, so 3 and 4 are added.":
        "A posfixa aplica o operador aos dois valores anteriores, por isso 3 e 4 são somados.",
    "Why is postfix easier to evaluate than infix?":
        "Porque é que a posfixa é mais fácil de avaliar do que a infixa?",
    "It needs no operator precedence rules": "Não precisa de regras de precedência",
    "It uses fewer numbers": "Usa menos números",
    "It never needs a stack": "Nunca precisa de pilha",
    "It only works with integers": "Só funciona com inteiros",
    "The order of operations is already encoded in the token sequence, so one left-to-right pass is enough.":
        "A ordem das operações já está codificada na sequência de tokens, por isso basta uma passagem da esquerda para a direita.",
    "What does a linked-list-backed stack do on push?":
        "O que faz uma pilha apoiada numa lista ligada no push?",
    "Adds a node at the tail": "Acrescenta um nó na cauda",
    "Adds a node at the head": "Acrescenta um nó na cabeça",
    "Rebuilds the whole list": "Reconstrói a lista toda",
    "Inserts in sorted order": "Insere por ordem",
    "The head is the top, so inserting there keeps push constant time.":
        "A cabeça é o topo, por isso inserir aí mantém o push em tempo constante.",
    "When is a stack the wrong choice?":
        "Quando é a pilha a escolha errada?",
    "When the newest item matters most": "Quando o item mais novo é o mais importante",
    "When order must be undone": "Quando a ordem tem de ser desfeita",
    "When items must be served in arrival order": "Quando os itens têm de sair pela ordem de chegada",
    "When nesting must be tracked": "Quando é preciso seguir o aninhamento",
    "Serving in arrival order is first-in, first-out, which is the queue contract.":
        "Servir pela ordem de chegada é primeiro a entrar, primeiro a sair, que é o contrato da fila.",
    "How many elements can a stack hold?":
        "Quantos elementos pode uma pilha ter?",
    "Exactly 100": "Exatamente 100",
    "Only as many as its type allows": "Só tantos quantos o seu tipo permitir",
    "One at a time": "Um de cada vez",
    "As many as the memory allocated to it allows":
        "Tantos quantos a memória que lhe foi alocada permitir",
    "The limit is capacity, not a fixed count: an array stack resizes and a linked stack grows per node.":
        "O limite é a capacidade, não uma contagem fixa: a pilha em array redimensiona e a ligada cresce nó a nó.",
    "Which everyday object behaves like a stack?":
        "Que objeto do dia a dia se comporta como uma pilha?",
    "A pile of plates": "Uma pilha de pratos",
    "A queue at a till": "Uma fila numa caixa",
    "A bookshelf sorted by author": "Uma estante ordenada por autor",
    "A round table": "Uma mesa redonda",
    "You take the plate on top, which is the last one placed there.":
        "Tiras o prato de cima, que é o último que lá foi posto.",
    "Why is a stack the natural fit for undo?":
        "Porque é que a pilha serve naturalmente para desfazer?",
    "Actions are undone alphabetically": "As ações são desfeitas por ordem alfabética",
    "The most recent action is the first to undo": "A ação mais recente é a primeira a desfazer",
    "Undo must be random": "O desfazer tem de ser aleatório",
    "The oldest action is the most important": "A ação mais antiga é a mais importante",
    "Undo walks backwards through history, and backwards through history is a stack.":
        "O desfazer percorre a história para trás, e percorrer a história para trás é uma pilha.",
    "What does amortised O(1) mean for a stack that grows by doubling?":
        "O que significa O(1) amortizado numa pilha que cresce ao duplicar?",
    "Every push is guaranteed to be free": "Todos os pushes são garantidamente grátis",
    "The stack never resizes": "A pilha nunca redimensiona",
    "Occasional resizes average out to constant cost per push":
        "Os redimensionamentos ocasionais dão, em média, custo constante por push",
    "Pushes become slower over time": "Os pushes ficam mais lentos com o tempo",
    "Doubling copies n elements once, and that cost is spread over the n pushes it enables.":
        "Duplicar copia n elementos uma vez, e esse custo reparte-se pelos n pushes que permite.",
    "What is the minimal set of operations a stack must offer?":
        "Qual é o conjunto mínimo de operações que uma pilha tem de ter?",
    "Push, pop, and a search by value": "Push, pop e uma pesquisa por valor",
    "Push, pop, and iteration from the bottom": "Push, pop e iteração a partir do fundo",
    "Insert and remove at any position": "Inserir e remover em qualquer posição",
    "Push, pop, and a way to inspect the top": "Push, pop e uma forma de inspecionar o topo",
    "Everything else is built on those three; searching is not part of the contract.":
        "Tudo o resto é construído sobre essas três; a pesquisa não faz parte do contrato.",
    "You push 1, 2 and 3, then pop twice. What remains on the stack?":
        "Empilhas 1, 2 e 3 e depois retiras duas vezes. O que fica na pilha?",
    "Popping removes 3 and then 2, so the first element pushed is what is left.":
        "O pop remove 3 e depois 2, por isso fica o primeiro elemento empilhado.",
    "What is a monotonic stack used for?":
        "Para que serve uma pilha monótona?",
    "Sorting an array in place": "Ordenar um array no local",
    "Finding next greater or smaller elements in linear time":
        "Encontrar os próximos elementos maiores ou menores em tempo linear",
    "Storing values in sorted order forever": "Guardar valores ordenados para sempre",
    "Reversing a linked list": "Inverter uma lista ligada",
    "Candidates that can no longer win are popped, so each element enters and leaves once.":
        "Os candidatos que já não podem ganhar são retirados, por isso cada elemento entra e sai uma vez.",
    "Why does backtracking suit a stack?":
        "Porque é que o backtracking assenta bem numa pilha?",
    "Decisions are independent of each other": "As decisões são independentes umas das outras",
    "Backtracking never revisits a state": "O backtracking nunca revisita um estado",
    "The last decision made is the first to be undone":
        "A última decisão tomada é a primeira a desfazer",
    "It avoids storing any state": "Evita guardar qualquer estado",
    "Exploring and retreating mirrors push and pop, so the most recent choice is the one reverted.":
        "Explorar e recuar espelha o push e o pop, por isso a escolha mais recente é a que se reverte.",
    "Which of these is not a stack operation?":
        "Qual destas não é uma operação de pilha?",
    "Enqueue": "Enqueue",
    "Enqueue belongs to a queue: it adds at the back rather than the top.":
        "O enqueue pertence à fila: acrescenta no fim, não no topo.",
    "What is the difference between a stack and the call stack?":
        "Qual é a diferença entre uma pilha e a pilha de chamadas?",
    "The call stack is the runtime's own record of active calls":
        "A pilha de chamadas é o registo do próprio runtime das chamadas ativas",
    "They are the same object": "São o mesmo objeto",
    "A stack holds only numbers": "Uma pilha só guarda números",
    "The call stack is stored on disk": "A pilha de chamadas fica no disco",
    "One is a data structure you build, the other is maintained by the runtime for function calls.":
        "Uma é uma estrutura de dados que constróis; a outra é mantida pelo runtime para as chamadas de função.",
    "How does a stack help convert infix to postfix?":
        "Como ajuda uma pilha a converter infixa em posfixa?",
    "It stores the numbers in order": "Guarda os números por ordem",
    "It holds operators until precedence allows them out":
        "Segura os operadores até a precedência permitir que saiam",
    "It sorts the operators alphabetically": "Ordena os operadores alfabeticamente",
    "It removes all parentheses first": "Remove primeiro todos os parênteses",
    "Operators wait on the stack while higher-precedence work is emitted ahead of them.":
        "Os operadores esperam na pilha enquanto o trabalho de maior precedência sai à frente deles.",
    "What is the space cost of a stack holding n elements?":
        "Qual é o custo de espaço de uma pilha com n elementos?",
    "Each element occupies one slot, so memory grows in proportion to how many are stored.":
        "Cada elemento ocupa um lugar, por isso a memória cresce na proporção do que está guardado.",
    "What should code do when a pop is requested and the stack is empty?":
        "O que deve o código fazer quando se pede um pop e a pilha está vazia?",
    "Return zero silently": "Devolver zero em silêncio",
    "Return the last value ever popped": "Devolver o último valor alguma vez retirado",
    "Grow the stack": "Crescer a pilha",
    "Report or handle the underflow instead of returning garbage":
        "Comunicar ou tratar o underflow em vez de devolver lixo",
    "An empty stack has no top, so the caller must be told rather than given a made-up value.":
        "Uma pilha vazia não tem topo, por isso quem chama tem de ser avisado em vez de receber um valor inventado.",
    "Which problem is naturally solved by pushing and popping along a scan?":
        "Que problema se resolve naturalmente com push e pop ao longo de uma passagem?",
    "Matching each element with the nearest previous one that satisfies a condition":
        "Emparelhar cada elemento com o anterior mais próximo que satisfaça uma condição",
    "Sorting the input": "Ordenar a entrada",
    "Computing every pair of elements": "Calcular todos os pares de elementos",
    "Finding the median": "Encontrar a mediana",
    "Keeping the unresolved candidates on a stack finds the nearest match in a single pass.":
        "Manter os candidatos por resolver numa pilha encontra a correspondência mais próxima numa só passagem.",
    "Why does a stack make a good choice for nested structures?":
        "Porque é que a pilha é uma boa escolha para estruturas aninhadas?",
    "Nesting is always two levels deep": "O aninhamento tem sempre dois níveis",
    "Nesting opens and closes in last-in, first-out order":
        "O aninhamento abre e fecha por ordem de último a entrar, primeiro a sair",
    "Nested items are unordered": "Os itens aninhados não têm ordem",
    "It flattens the structure": "Achata a estrutura",
    "The innermost structure closes first, which is precisely the top of the stack.":
        "A estrutura mais interior fecha primeiro, que é precisamente o topo da pilha.",
}
