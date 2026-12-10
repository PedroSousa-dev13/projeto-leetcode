"""Traducoes do nivel 15 (filas) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 15: meta ----
    "Queues": "Filas",
    "Arrivals join the back and leave through the front. That one rule drives buffers, schedulers and the level-by-level visit that makes breadth-first search correct.":
        "As chegadas entram pelo fim e saem pela frente. Essa única regra move buffers, escalonadores e a visita nível a nível que torna a pesquisa em largura correta.",
    "Queue Operations": "Operações de Fila",
    "Read n followed by n operations. Each operation is either push X, which puts X at the back, or pop, which removes the element at the front. For every pop print the value removed, or empty when there is nothing to remove. Print each answer on its own line.":
        "Lê n e depois n operações. Cada operação é push X, que põe X no fim, ou pop, que remove o elemento da frente. Para cada pop imprime o valor removido, ou empty quando não há nada para remover. Imprime cada resposta na sua própria linha.",
    "A pop with no elements must print empty instead of failing.":
        "Um pop sem elementos tem de imprimir empty em vez de falhar.",
    "push is followed by its value, so the reader must consume two tokens.":
        "O push é seguido do seu valor, por isso o leitor tem de consumir dois tokens.",
    "Hot Potato": "Batata Quente",
    "Read n, then k, then n names. The names stand in a circle and every k-th one is eliminated, starting the count at the first name. Print the last name remaining. Passing the potato is a queue rotation: move k-1 names to the back, then remove the one at the front.":
        "Lê n, depois k e depois n nomes. Os nomes ficam em círculo e cada k-ésimo é eliminado, começando a contagem no primeiro nome. Imprime o último nome que resta. Passar a batata é rodar a fila: move k-1 nomes para o fim e depois remove o da frente.",
    "Rotating k-1 times and then removing the front gives the same elimination order as counting.":
        "Rodar k-1 vezes e depois remover a frente dá a mesma ordem de eliminação que contar.",
    "Stop when a single name is left; that name is the answer.":
        "Pára quando restar um só nome; esse nome é a resposta.",
    "First Unique Character": "Primeiro Caractere Único",
    "Read one word and print the first character that appears exactly once in it, or a single dash when every character repeats. Counting is the queue-friendly part: a first pass tallies occurrences, a second pass takes the first character whose tally is one.":
        "Lê uma palavra e imprime o primeiro caractere que aparece exatamente uma vez, ou um só traço quando todos se repetem. Contar é a parte amiga da fila: uma primeira passagem conta as ocorrências e uma segunda toma o primeiro caractere com contagem um.",
    "Two passes are enough: count, then look for the first character with a count of one.":
        "Duas passagens bastam: conta e depois procura o primeiro caractere com contagem um.",
    "When nothing is unique, the answer is a single dash.":
        "Quando nada é único, a resposta é um só traço.",

    # ---- conceitos ----
    "In what order does a queue hand elements back?":
        "Em que ordem uma fila devolve os elementos?",
    "Largest value first": "O maior valor primeiro",
    "Random order": "Ordem aleatória",
    "Elements leave through the front in the same order they arrived at the back.":
        "Os elementos saem pela frente pela mesma ordem em que chegaram ao fim.",
    "Where does an enqueue put the new element?":
        "Onde põe o enqueue o novo elemento?",
    "At the front of the queue": "Na frente da fila",
    "At the back of the queue": "No fim da fila",
    "In sorted position": "Na posição ordenada",
    "Wherever there is space": "Onde houver espaço",
    "Arrivals join the back so that older elements keep their place at the front.":
        "As chegadas entram pelo fim para os elementos mais antigos manterem o lugar na frente.",
    "What does dequeue do?": "O que faz o dequeue?",
    "Removes the element at the back": "Remove o elemento do fim",
    "Returns the back element without removing it": "Devolve o elemento do fim sem o remover",
    "Removes and returns the element at the front": "Remove e devolve o elemento da frente",
    "Empties the whole queue": "Esvazia a fila toda",
    "The front is the oldest element, so removing it preserves arrival order.":
        "A frente é o elemento mais antigo, por isso removê-lo preserva a ordem de chegada.",
    "Which algorithm relies on a queue to visit level by level?":
        "Que algoritmo se apoia numa fila para visitar nível a nível?",
    "Quicksort": "Quicksort",
    "BFS discovers neighbours in rings, and a first-in-first-out queue keeps those rings in order.":
        "A BFS descobre os vizinhos em anéis, e uma fila primeiro a entrar, primeiro a sair mantém esses anéis em ordem.",
    "What is a circular buffer used for?":
        "Para que serve um buffer circular?",
    "Reusing a fixed array as a queue without shifting elements":
        "Reutilizar um array fixo como fila sem deslocar elementos",
    "Storing elements in sorted order": "Guardar elementos ordenados",
    "Avoiding all memory allocation": "Evitar toda a alocação de memória",
    "Keeping a stack of recent calls": "Guardar uma pilha de chamadas recentes",
    "Two indices wrap around the array, so the front moves without any element being copied.":
        "Dois índices dão a volta ao array, por isso a frente avança sem copiar nenhum elemento.",
    "What is the cost of enqueue and dequeue in a well-implemented queue?":
        "Qual é o custo do enqueue e do dequeue numa fila bem implementada?",
    "Both ends are tracked directly, so neither operation depends on how many elements are stored.":
        "Os dois extremos são seguidos diretamente, por isso nenhuma das operações depende do número de elementos.",
    "Why is removing from the front of an array-based queue expensive?":
        "Porque é caro remover da frente de uma fila apoiada num array?",
    "The array must be sorted again": "O array tem de ser ordenado outra vez",
    "The front element is the largest": "O elemento da frente é o maior",
    "Every remaining element has to shift one position":
        "Todos os elementos restantes têm de deslizar uma posição",
    "Arrays cannot store duplicates": "Os arrays não guardam repetidos",
    "Shifting n elements turns a constant operation into linear work, which is why circular buffers exist.":
        "Deslocar n elementos transforma uma operação constante em trabalho linear, e é por isso que existem os buffers circulares.",
    "What is a deque?": "O que é um deque?",
    "A queue with two priorities": "Uma fila com duas prioridades",
    "Two separate queues joined together": "Duas filas separadas ligadas",
    "A queue that stores only integers": "Uma fila que só guarda inteiros",
    "A queue that allows insertion and removal at both ends":
        "Uma fila que permite inserir e remover nos dois extremos",
    "Double-ended queue: both the front and the back accept pushes and pops.":
        "Fila de duas pontas: tanto a frente como o fim aceitam pushes e pops.",
    "How does a priority queue differ from an ordinary queue?":
        "Como difere uma fila de prioridade de uma fila normal?",
    "The next element is chosen by priority, not by arrival":
        "O próximo elemento é escolhido pela prioridade, não pela chegada",
    "It stores more elements": "Guarda mais elementos",
    "It never blocks": "Nunca bloqueia",
    "It is always faster": "É sempre mais rápida",
    "An ordinary queue is first-in, first-out; a priority queue serves the highest-priority element regardless of age.":
        "Uma fila normal é primeiro a entrar, primeiro a sair; uma fila de prioridade serve o elemento de maior prioridade, seja qual for a idade.",
    "What does the front operation do?": "O que faz a operação front?",
    "Removes the oldest element": "Remove o elemento mais antigo",
    "Returns the oldest element without removing it": "Devolve o elemento mais antigo sem o remover",
    "Returns the newest element": "Devolve o elemento mais novo",
    "Reverses the queue": "Inverte a fila",
    "Inspection is separate from removal, exactly like peek on a stack.":
        "A inspeção é separada da remoção, tal como o peek numa pilha.",
    "Which real-world system behaves like a queue?":
        "Que sistema do mundo real se comporta como uma fila?",
    "A sorted bookshelf": "Uma estante ordenada",
    "A checkout line": "Uma fila de caixa",
    "A set of keys": "Um molho de chaves",
    "Whoever arrived first is served first, which is the queue contract.":
        "Quem chegou primeiro é servido primeiro, que é o contrato da fila.",
    "What should dequeue do when the queue is empty?":
        "O que deve o dequeue fazer quando a fila está vazia?",
    "Return zero": "Devolver zero",
    "Return the last element removed": "Devolver o último elemento removido",
    "Block forever without a way out": "Bloquear para sempre sem saída",
    "Report or handle the underflow": "Comunicar ou tratar o underflow",
    "There is no front element, so the caller must be told rather than handed a made-up value.":
        "Não há elemento na frente, por isso quem chama tem de ser avisado em vez de receber um valor inventado.",
    "What is the space cost of a queue holding n elements?":
        "Qual é o custo de espaço de uma fila com n elementos?",
    "Each element occupies one slot, so memory grows with the number stored.":
        "Cada elemento ocupa um lugar, por isso a memória cresce com o número guardado.",
    "Why does a breadth-first search find the shortest path in an unweighted graph?":
        "Porque é que a pesquisa em largura encontra o caminho mais curto num grafo sem pesos?",
    "It sorts the edges by weight": "Ordena as arestas pelo peso",
    "It visits nodes in order of distance from the start":
        "Visita os nós por ordem de distância ao início",
    "It tries every path at once": "Tenta todos os caminhos ao mesmo tempo",
    "It visits the farthest nodes first": "Visita primeiro os nós mais distantes",
    "Because the queue releases nearer nodes first, the first time a node is reached it is by a shortest route.":
        "Como a fila liberta primeiro os nós mais próximos, a primeira vez que se chega a um nó é pelo caminho mais curto.",
    "What happens to an element's position when a new element is enqueued?":
        "O que acontece à posição de um elemento quando entra um novo?",
    "It moves one step forward": "Avança um passo",
    "It is re-sorted": "É reordenado",
    "It keeps its place and waits": "Mantém o lugar e espera",
    "It is removed": "É removido",
    "Enqueue only touches the back, so everything already waiting is untouched.":
        "O enqueue só toca no fim, por isso tudo o que já espera fica intacto.",
    "What is a blocking queue used for?":
        "Para que serve uma fila bloqueante?",
    "Sorting elements as they arrive": "Ordenar os elementos à chegada",
    "Storing values without any limit": "Guardar valores sem limite",
    "Replacing a stack": "Substituir uma pilha",
    "Coordinating producers and consumers that run at different speeds":
        "Coordenar produtores e consumidores que correm a velocidades diferentes",
    "When the queue is full or empty, the caller waits instead of failing, which paces the two sides.":
        "Quando a fila está cheia ou vazia, quem chama espera em vez de falhar, o que regula os dois lados.",
    "Which structure would you use to simulate a printer that handles jobs in order?":
        "Que estrutura usarias para simular uma impressora que trata trabalhos por ordem?",
    "A heap": "Um heap",
    "A hash table": "Uma tabela de hash",
    "Jobs are printed in the order they were submitted, which is first-in, first-out.":
        "Os trabalhos são impressos pela ordem em que foram submetidos, que é primeiro a entrar, primeiro a sair.",
    "What is the difference between a queue and a stack in one sentence?":
        "Qual é a diferença entre uma fila e uma pilha numa frase?",
    "A queue is faster than a stack": "Uma fila é mais rápida do que uma pilha",
    "A queue removes the oldest element, a stack the newest":
        "Uma fila remove o elemento mais antigo; uma pilha, o mais novo",
    "A stack stores only numbers": "Uma pilha só guarda números",
    "They are the same structure": "São a mesma estrutura",
    "The removal end is the whole difference: front for a queue, top for a stack.":
        "O extremo de remoção é toda a diferença: a frente na fila, o topo na pilha.",
    "Why does a sliding-window maximum use a deque?":
        "Porque é que o máximo de janela deslizante usa um deque?",
    "It needs sorted storage": "Precisa de armazenamento ordenado",
    "It must store every value forever": "Tem de guardar todos os valores para sempre",
    "It keeps candidates at both ends, dropping the useless ones":
        "Mantém candidatos nos dois extremos e descarta os inúteis",
    "It avoids comparisons": "Evita comparações",
    "New values enter at the back and expired values leave at the front, so the maximum stays at one end.":
        "Os valores novos entram pelo fim e os expirados saem pela frente, por isso o máximo fica num extremo.",
    "What is a queue's head also called?":
        "Como também se chama a cabeça de uma fila?",
    "The top": "O topo",
    "The root": "A raiz",
    "The tail": "A cauda",
    "The front": "A frente",
    "The front is where elements leave; the back, or tail, is where they arrive.":
        "A frente é de onde os elementos saem; o fim, ou cauda, é onde chegam.",
    "What does it mean that a queue is a fair structure?":
        "O que significa que uma fila é uma estrutura justa?",
    "Every element waits for the same amount of turns": "Todos os elementos esperam o mesmo número de turnos",
    "It uses the least memory": "Usa a menor memória",
    "It never rejects an element": "Nunca rejeita um elemento",
    "It sorts by value": "Ordena por valor",
    "Arrival order is respected, so no element is served ahead of one that has waited longer.":
        "A ordem de chegada é respeitada, por isso nenhum elemento é servido antes de outro que esperou mais.",
    "When is a queue a poor fit?": "Quando é a fila uma má escolha?",
    "When order of arrival matters": "Quando a ordem de chegada importa",
    "When the most recent item must be handled first": "Quando o item mais recente tem de ser tratado primeiro",
    "When work must be buffered": "Quando o trabalho tem de ser guardado",
    "When levels must be visited in order": "Quando os níveis têm de ser visitados por ordem",
    "Handling the newest first is last-in, first-out, which is what a stack provides.":
        "Tratar o mais novo primeiro é último a entrar, primeiro a sair, que é o que a pilha dá.",
    "How many elements does dequeue change?":
        "Quantos elementos muda o dequeue?",
    "Every remaining element moves": "Todos os restantes se movem",
    "Nothing, it only reads": "Nenhum, só lê",
    "One: the element at the front is removed": "Um: o elemento da frente é removido",
    "Two: front and back": "Dois: frente e fim",
    "A proper queue removes one element; shifting the rest is the array implementation's mistake.":
        "Uma fila correta remove um elemento; deslocar o resto é o erro da implementação com array.",
    "What is the result of enqueueing 1, 2, 3 and then dequeueing twice?":
        "Qual é o resultado de enfileirar 1, 2, 3 e depois desenfileirar duas vezes?",
    "The values 3 and 2, in that order": "Os valores 3 e 2, por essa ordem",
    "The value 3 twice": "O valor 3 duas vezes",
    "Nothing, the queue is empty": "Nada, a fila está vazia",
    "The values 1 and 2, in that order": "Os valores 1 e 2, por essa ordem",
    "First in, first out: the oldest two elements are the ones that leave.":
        "Primeiro a entrar, primeiro a sair: os dois elementos mais antigos são os que saem.",
    "Why does a task scheduler often use a queue?":
        "Porque é que um escalonador de tarefas usa muitas vezes uma fila?",
    "Tasks should run in the order they were submitted":
        "As tarefas devem correr pela ordem em que foram submetidas",
    "Tasks must run by priority only": "As tarefas têm de correr só por prioridade",
    "Tasks must run in reverse order": "As tarefas têm de correr por ordem inversa",
    "Tasks must never wait": "As tarefas nunca podem esperar",
    "A fair first-come, first-served policy is exactly the queue discipline.":
        "Uma política justa de quem chega primeiro é servido primeiro é exatamente a disciplina da fila.",
    "What does it mean when a queue is bounded?":
        "O que significa uma fila ser limitada?",
    "It can only store numbers": "Só pode guardar números",
    "It has a maximum number of elements": "Tem um número máximo de elementos",
    "It is stored on disk": "É guardada no disco",
    "It has no front": "Não tem frente",
    "A bounded queue must decide what to do when full: reject the new element or make the caller wait.":
        "Uma fila limitada tem de decidir o que fazer quando enche: rejeitar o novo elemento ou fazer esperar quem chama.",
    "Which operation reads the back of the queue?":
        "Que operação lê o fim da fila?",
    "Removing the last element added": "Remover o último elemento acrescentado",
    "Removing the first element added": "Remover o primeiro elemento acrescentado",
    "Inspecting the last element added, without removing it":
        "Inspecionar o último elemento acrescentado, sem o remover",
    "Sorting the queue": "Ordenar a fila",
    "The back is the most recent arrival, and inspecting it leaves the queue unchanged.":
        "O fim é a chegada mais recente, e inspecioná-lo deixa a fila igual.",
    "What is the main advantage of a linked list queue over an array queue?":
        "Qual é a principal vantagem de uma fila com lista ligada sobre uma com array?",
    "It uses less memory per element": "Usa menos memória por elemento",
    "It keeps elements sorted": "Mantém os elementos ordenados",
    "It allows random access": "Permite acesso aleatório",
    "Removing from the front needs no shifting": "Remover da frente não precisa de deslocar nada",
    "A linked list simply moves the head pointer, while an array must move every remaining element.":
        "Uma lista ligada só move o ponteiro da cabeça; um array tem de mover todos os restantes.",
    "What does a queue guarantee about two elements enqueued in order?":
        "O que garante uma fila sobre dois elementos enfileirados por ordem?",
    "The first one is dequeued first": "O primeiro é desenfileirado primeiro",
    "The larger one is dequeued first": "O maior é desenfileirado primeiro",
    "The newer one is dequeued first": "O mais novo é desenfileirado primeiro",
    "Their order is undefined": "A ordem deles é indefinida",
    "That ordering guarantee is the defining property of a queue.":
        "Essa garantia de ordem é a propriedade que define uma fila.",
    "Why can a queue be used to buffer input that arrives faster than it is processed?":
        "Porque é que uma fila serve para guardar entrada que chega mais depressa do que é processada?",
    "It discards the extra input": "Descarta a entrada a mais",
    "It holds the arrivals in order until the consumer catches up":
        "Guarda as chegadas por ordem até o consumidor acompanhar",
    "It speeds up the producer": "Acelera o produtor",
    "It sorts the input by size": "Ordena a entrada por tamanho",
    "The queue absorbs the burst, and the consumer drains it in the original order.":
        "A fila absorve o pico e o consumidor esvazia-a pela ordem original.",
}
