"""Traducoes do nivel 26 (pratica de entrevista) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 26: meta ----
    "Interview Practice": "Prática de Entrevista",
    "Two pointers and sliding windows: the two patterns that turn a quadratic interview into a linear one. Add the method - examples first, brute force second, complexity said out loud - and the practice problems follow the same shape a whiteboard would ask for.":
        "Dois ponteiros e janelas deslizantes: os dois padrões que transformam uma entrevista quadrática numa linear. Acrescenta o método — exemplos primeiro, força bruta depois, complexidade dita em voz alta — e os problemas seguem a mesma forma que um quadro branco pediria.",
    "Pair with a Sum": "Par com uma Soma",
    "Read N, then N whole numbers in ascending order, then a target. If two of the numbers add up to the target, print them separated by a space, smaller first; when several pairs work, print the one with the smaller first element. If none works, print none. One pass, no nested loops.":
        "Lê N, depois N números inteiros por ordem crescente e depois um alvo. Se dois dos números somarem o alvo, imprime-os separados por um espaço, o menor primeiro; quando vários pares servem, imprime o de menor primeiro elemento. Se nenhum servir, imprime none. Uma só passagem, sem ciclos encadeados.",
    "Start one pointer at each end of the sorted list":
        "Começa com um ponteiro em cada extremo da lista ordenada",
    "Too small means move the left pointer; too big means move the right one":
        "Demasiado pequeno significa mover o ponteiro esquerdo; demasiado grande, mover o direito",
    "Each element is visited once, so the scan is linear":
        "Cada elemento é visitado uma vez, por isso a passagem é linear",
    "Max Window Sum": "Soma Máxima de Janela",
    "Read N, then k, then N whole numbers. Print the largest sum of any k consecutive numbers. If k is greater than N, print none. Slide the window instead of summing every range.":
        "Lê N, depois k e depois N números inteiros. Imprime a maior soma de k números consecutivos. Se k for maior do que N, imprime none. Desliza a janela em vez de somar todos os intervalos.",
    "Sum the first k numbers once as the seed": "Soma os primeiros k números uma vez, como semente",
    "Each step adds the entering number and drops the leaving one":
        "Cada passo soma o número que entra e retira o que sai",
    "If k is larger than N there is no window at all":
        "Se k for maior do que N não há janela nenhuma",
    "Palindrome Check": "Verificação de Palíndromo",
    "Read a word made of lowercase letters. Print yes if it reads the same backwards, otherwise no. Compare from both ends instead of building the reverse.":
        "Lê uma palavra feita de letras minúsculas. Imprime yes se se lê igual ao contrário, senão no. Compara pelos dois extremos em vez de construir o inverso.",
    "One pointer starts at the first letter, the other at the last":
        "Um ponteiro começa na primeira letra, o outro na última",
    "Mismatch means no; meeting in the middle means yes":
        "Uma diferença significa no; encontrarem-se ao meio significa yes",
    "A single letter is a palindrome of itself": "Uma só letra é palíndromo de si própria",

    # ---- conceitos ----
    "What is the two pointers technique?": "O que é a técnica dos dois ponteiros?",
    "Two indexes that move toward each other or in step over a sorted structure, replacing a nested loop":
        "Dois índices que se aproximam ou avançam juntos sobre uma estrutura ordenada, substituindo um ciclo encadeado",
    "Two variables that hold the same value": "Duas variáveis que guardam o mesmo valor",
    "A pair of loops that run one inside the other": "Um par de ciclos, um dentro do outro",
    "Two threads scanning the same array": "Duas threads a percorrer o mesmo array",
    "The pair replaces the inner loop, which usually turns quadratic work into linear.":
        "O par substitui o ciclo interior, o que normalmente transforma trabalho quadrático em linear.",
    "When does the two pointer technique apply to a sum problem on a sorted array?":
        "Quando é que a técnica dos dois ponteiros se aplica a um problema de soma num array ordenado?",
    "Whenever the array has at least four elements": "Sempre que o array tem pelo menos quatro elementos",
    "When moving the left or the right boundary predictably raises or lowers the sum":
        "Quando mover o limite esquerdo ou o direito aumenta ou baixa a soma de forma previsível",
    "Only when every number is positive": "Só quando todos os números são positivos",
    "Only when the target is an even number": "Só quando o alvo é um número par",
    "The order is what supplies the rule: too big means step one end inward.":
        "É a ordem que dá a regra: demasiado grande significa recuar um dos extremos.",
    "What does a sliding window keep?": "O que mantém uma janela deslizante?",
    "Every element seen so far": "Todos os elementos vistos até agora",
    "The largest element at each position": "O maior elemento em cada posição",
    "A contiguous run of elements that grows and shrinks while the data is scanned once":
        "Uma sequência contígua de elementos que cresce e encolhe enquanto os dados são percorridos uma vez",
    "A queue of all the visited indexes": "Uma fila de todos os índices visitados",
    "The window slides forward, so each element enters and leaves exactly once.":
        "A janela desliza para a frente, por isso cada elemento entra e sai exatamente uma vez.",
    "What is the difference between a fixed and a variable window?":
        "Qual é a diferença entre uma janela fixa e uma variável?",
    "A fixed window is faster in every case": "Uma janela fixa é mais rápida em todos os casos",
    "A variable window never shrinks": "Uma janela variável nunca encolhe",
    "They are the same thing with different names": "São a mesma coisa com nomes diferentes",
    "A fixed window has a set size; a variable one grows and shrinks to satisfy a condition":
        "Uma janela fixa tem um tamanho definido; uma variável cresce e encolhe para satisfazer uma condição",
    "Fixed size k slides; variable size stops to let the window adapt.":
        "A de tamanho fixo k desliza; a variável pára para a janela se adaptar.",
    "Why does a sliding window beat the brute force of trying every range?":
        "Porque é que uma janela deslizante bate a força bruta de tentar todos os intervalos?",
    "Each element is visited a constant number of times instead of once per range":
        "Cada elemento é visitado um número constante de vezes em vez de uma vez por intervalo",
    "It uses less memory for the input": "Usa menos memória para a entrada",
    "It sorts the array first": "Ordena o array primeiro",
    "It avoids comparisons altogether": "Evita por completo as comparações",
    "One pass instead of all pairs of ends turns quadratic work into linear.":
        "Uma passagem em vez de todos os pares de extremos transforma trabalho quadrático em linear.",
    "What is the first solution an interviewer expects to hear?":
        "Qual é a primeira solução que um entrevistador espera ouvir?",
    "The optimal one, written in silence": "A ótima, escrita em silêncio",
    "A correct one, even if slow, with its complexity stated out loud":
        "Uma correta, mesmo que lenta, com a complexidade dita em voz alta",
    "A recursive one, because recursion is elegant": "Uma recursiva, porque a recursão é elegante",
    "A one-liner using the newest library": "Uma linha com a biblioteca mais recente",
    "Correct first, fast second: the brute force is the baseline every improvement is measured against.":
        "Correto primeiro, rápido depois: a força bruta é a base contra a qual cada melhoria é medida.",
    "Why say the complexity of each version out loud?":
        "Porque dizer a complexidade de cada versão em voz alta?",
    "It impresses the interviewer with vocabulary": "Impressiona o entrevistador com vocabulário",
    "It is required by the compiler": "É exigido pelo compilador",
    "It shows the trade-off that the next change is meant to win":
        "Mostra o compromisso que a mudança seguinte deve ganhar",
    "It makes the code run faster": "Faz o código correr mais depressa",
    "Naming the cost before and after turns an edit into an argument.":
        "Nomear o custo antes e depois transforma uma edição num argumento.",
    "What is the value of asking clarifying questions before coding?":
        "Qual é o valor de fazer perguntas de esclarecimento antes de programar?",
    "It delays the coding so the interviewer talks more":
        "Atrasa a programação para o entrevistador falar mais",
    "It shows doubt about the problem": "Mostra dúvida sobre o problema",
    "It removes the need to test": "Remove a necessidade de testar",
    "It pins down the input shape, the duplicates, and the size the solution must handle":
        "Fixa a forma da entrada, os repetidos e o tamanho que a solução tem de tratar",
    "The answer to one question often halves the work.":
        "A resposta a uma pergunta reduz muitas vezes o trabalho a metade.",
    "Why write examples before coding?":
        "Porque escrever exemplos antes de programar?",
    "A worked example exposes the shape of the answer and the awkward cases":
        "Um exemplo resolvido mostra a forma da resposta e os casos incómodos",
    "Examples make the code longer": "Os exemplos tornam o código mais longo",
    "The judge provides the examples anyway": "O juiz fornece os exemplos de qualquer modo",
    "Examples only help with strings": "Os exemplos só ajudam com strings",
    "An example with an answer is a test the code can be checked against.":
        "Um exemplo com resposta é um teste contra o qual o código pode ser verificado.",
    "What should the first test of a new solution be?":
        "Qual deve ser o primeiro teste de uma solução nova?",
    "The largest possible input": "A maior entrada possível",
    "The example from the statement, traced by hand or run as a case":
        "O exemplo do enunciado, seguido à mão ou corrido como caso",
    "An empty input, always first": "Uma entrada vazia, sempre primeiro",
    "Random values, to be thorough": "Valores aleatórios, para ser minucioso",
    "If the example fails, nothing else matters yet.":
        "Se o exemplo falha, nada mais importa ainda.",
    "Why test the empty input?": "Porque testar a entrada vazia?",
    "It is the fastest case to run": "É o caso mais rápido de correr",
    "The judge never uses empty inputs": "O juiz nunca usa entradas vazias",
    "The answer for nothing is defined, and many solutions skip it by accident":
        "A resposta para nada está definida, e muitas soluções saltam-na por acidente",
    "It proves the loop is correct": "Prova que o ciclo está correto",
    "Empty is the boundary where a loop that assumes one element shows its flaw.":
        "O vazio é o limite onde um ciclo que assume um elemento mostra a falha.",
    "Why test a single element?": "Porque testar um só elemento?",
    "It checks the speed of the solution": "Verifica a velocidade da solução",
    "It proves the input was read correctly": "Prova que a entrada foi lida corretamente",
    "It removes the need for other tests": "Remove a necessidade de outros testes",
    "It is the smallest input a loop that pairs elements must still handle":
        "É a menor entrada que um ciclo que emparelha elementos ainda tem de tratar",
    "One element is where a second pointer runs off the end.":
        "Um elemento é onde um segundo ponteiro sai do fim.",
    "What does an off-by-one in a window usually cost?":
        "O que custa normalmente um erro de um numa janela?",
    "One element too many or too few, which only some inputs reveal":
        "Um elemento a mais ou a menos, que só algumas entradas revelam",
    "A crash on every input": "Um crash em todas as entradas",
    "It only shows up when the input has fewer than k elements":
        "Só aparece quando a entrada tem menos de k elementos",
    "A wrong answer on empty inputs only": "Uma resposta errada só em entradas vazias",
    "Window bugs hide at the edges: the first run and the last.":
        "Os bugs de janela escondem-se nas margens: a primeira volta e a última.",
    "When is a hash table the better partner for a pair-sum problem?":
        "Quando é uma tabela de hash o melhor parceiro para um problema de par com soma?",
    "When the array is sorted ascending": "Quando o array está ordenado por ordem crescente",
    "When the input is unsorted and the order does not matter":
        "Quando a entrada não está ordenada e a ordem não importa",
    "When duplicates must be reported": "Quando os repetidos têm de ser indicados",
    "When memory is unlimited": "Quando a memória é ilimitada",
    "A hash map finds the complement in one step; two pointers need the order.":
        "Um hash map encontra o complemento num só passo; os dois ponteiros precisam da ordem.",
    "What does monotonic mean in this context?":
        "O que significa monótono neste contexto?",
    "The values are all positive": "Os valores são todos positivos",
    "The values never repeat": "Os valores nunca se repetem",
    "Moving in one direction never helps once the decision has been taken":
        "Mover numa direção nunca ajuda depois de a decisão estar tomada",
    "The array is sorted descending": "O array está ordenado por ordem decrescente",
    "Monotonicity is what lets a pointer move only forward.":
        "É a monotonia que deixa um ponteiro mover-se só para a frente.",
    "Why keep the brute force around while optimising?":
        "Porque manter a força bruta enquanto otimizas?",
    "The judge requires both versions": "O juiz exige as duas versões",
    "It documents the problem for readers": "Documenta o problema para os leitores",
    "It makes the fast version compile": "Faz a versão rápida compilar",
    "It is the oracle that checks the fast version on random inputs":
        "É o oráculo que verifica a versão rápida em entradas aleatórias",
    "Comparing against a known-slow-and-correct version catches the subtle cases.":
        "Comparar com uma versão lenta e correta conhecida apanha os casos subtis.",
    "What is the risk of optimising before the solution is correct?":
        "Qual é o risco de otimizar antes de a solução estar correta?",
    "The faster version is wrong in a new, harder-to-see way":
        "A versão mais rápida está errada de uma forma nova e mais difícil de ver",
    "The code becomes too short to read": "O código fica demasiado curto para ler",
    "The compiler rejects the change": "O compilador rejeita a mudança",
    "The judge times out": "O juiz esgota o tempo",
    "A fast wrong answer is still wrong, and now with fewer working parts to compare.":
        "Uma resposta errada rápida continua errada, e agora com menos peças a funcionar para comparar.",
    "What does it mean to talk through the code while writing it?":
        "O que significa falar sobre o código enquanto o escreves?",
    "Reading every line out loud, character by character":
        "Ler cada linha em voz alta, caractere a caractere",
    "Naming the intent of each step so the interviewer can follow the plan":
        "Nomear a intenção de cada passo para o entrevistador seguir o plano",
    "Explaining the syntax of the language": "Explicar a sintaxe da linguagem",
    "Staying silent until the tests pass": "Ficar em silêncio até os testes passarem",
    "The explanation is half of the exercise; silence hides the reasoning.":
        "A explicação é metade do exercício; o silêncio esconde o raciocínio.",
    "Why name variables by role rather than by letter?":
        "Porque nomear variáveis pelo papel em vez de por uma letra?",
    "Longer names compile to faster code": "Nomes mais longos compilam para código mais rápido",
    "The judge checks the names": "O juiz verifica os nomes",
    "The name states what the pointer means, which is the whole point of the technique":
        "O nome diz o que o ponteiro significa, que é todo o ponto da técnica",
    "Letters are reserved for loops": "As letras estão reservadas para os ciclos",
    "left and right explain the invariant; i and j only enumerate it.":
        "left e right explicam o invariante; i e j apenas o enumeram.",
    "What is the invariant of a two pointer scan?":
        "Qual é o invariante de uma passagem com dois ponteiros?",
    "The claim that the array is sorted": "A afirmação de que o array está ordenado",
    "The count of steps taken so far": "A contagem dos passos dados até agora",
    "The sum of all the elements": "A soma de todos os elementos",
    "The statement about the data that holds between the two pointers at every step":
        "A afirmação sobre os dados que se mantém entre os dois ponteiros em cada passo",
    "The invariant is what makes each move correct rather than hopeful.":
        "É o invariante que torna cada movimento correto em vez de uma esperança.",
    "When can a window be shrunk safely?":
        "Quando pode uma janela encolher com segurança?",
    "When the condition it broke can only be restored by dropping the leftmost element":
        "Quando a condição quebrada só pode ser restaurada retirando o elemento mais à esquerda",
    "Whenever an element leaves the window": "Sempre que um elemento sai da janela",
    "Only after the whole array is scanned": "Só depois de o array todo ser percorrido",
    "Never; windows only grow": "Nunca; as janelas só crescem",
    "Shrinking is the other half of the sweep, and it is what keeps the window valid.":
        "Encolher é a outra metade da varredura, e é o que mantém a janela válida.",
    "What does a fixed window of size k need before the first element is counted?":
        "O que precisa uma janela fixa de tamanho k antes de o primeiro elemento ser contado?",
    "The sum of the previous window, carried over": "A soma da janela anterior, transportada",
    "The state of the first k elements, computed once as the seed":
        "O estado dos primeiros k elementos, calculado uma vez como semente",
    "The sort of the whole array": "A ordenação do array todo",
    "The maximum element of the array": "O maior elemento do array",
    "The first window is the seed; after that, one element enters and one leaves.":
        "A primeira janela é a semente; depois disso, um elemento entra e outro sai.",
    "Why is a single pass usually enough for window problems?":
        "Porque é que uma só passagem costuma bastar nos problemas de janela?",
    "The input is sorted": "A entrada está ordenada",
    "The window is small": "A janela é pequena",
    "The window carries the state, so nothing has to be recomputed from scratch":
        "A janela transporta o estado, por isso nada tem de ser recalculado de raiz",
    "The answer fits in memory": "A resposta cabe na memória",
    "Enter and leave: one addition and one subtraction replace the whole inner loop.":
        "Entrar e sair: uma soma e uma subtração substituem o ciclo interior todo.",
    "What is the best possible complexity for the maximum window sum?":
        "Qual é a melhor complexidade possível para a soma máxima de janela?",
    "Quadratic, because every window must be tried": "Quadrática, porque cada janela tem de ser tentada",
    "Constant, because only one window matters": "Constante, porque só uma janela importa",
    "Logarithmic, because the windows halve": "Logarítmica, porque as janelas se dividem a meio",
    "Linear in the size of the input": "Linear no tamanho da entrada",
    "Each element enters and leaves once, so the work is proportional to the input.":
        "Cada elemento entra e sai uma vez, por isso o trabalho é proporcional à entrada.",
    "When does the two pointer technique fail on an unsorted array?":
        "Quando é que a técnica dos dois ponteiros falha num array desordenado?",
    "The order that lets one pointer decide is missing, so both would have to move":
        "Falta a ordem que deixa um ponteiro decidir, por isso os dois teriam de se mover",
    "It never fails; the pointers still work": "Nunca falha; os ponteiros funcionam na mesma",
    "Only when the array has duplicates": "Só quando o array tem repetidos",
    "Only when the target is negative": "Só quando o alvo é negativo",
    "Without order, the rule for which end to move has no basis.":
        "Sem ordem, a regra de que extremo mover não tem base.",
    "What is the role of duplicates in a pair-sum problem?":
        "Qual é o papel dos repetidos num problema de par com soma?",
    "They always break the technique": "Quebram sempre a técnica",
    "They must not break the pointer rule or produce the same pair twice":
        "Não podem quebrar a regra dos ponteiros nem produzir o mesmo par duas vezes",
    "They are removed before the scan": "São removidos antes da passagem",
    "They make the answer unique": "Tornam a resposta única",
    "Decide the policy - any pair, the first pair - and the code follows it.":
        "Decide a política — qualquer par, o primeiro par — e o código segue-a.",
    "Why report the answer as soon as a two pointer condition holds?":
        "Porque indicar a resposta assim que a condição dos dois ponteiros se verifica?",
    "Reporting later would use more memory": "Indicar mais tarde usaria mais memória",
    "The judge requires the earliest match": "O juiz exige a correspondência mais cedo",
    "The first match is the earliest one in the scan, and the scan is already optimal":
        "A primeira correspondência é a mais cedo na passagem, e a passagem já é ótima",
    "The pointers stop moving after that": "Os ponteiros param de se mover depois disso",
    "The scan visits the candidates in order, so the first hit finishes the job.":
        "A passagem visita os candidatos por ordem, por isso o primeiro acerto conclui o trabalho.",
    "What is a common mistake when moving pointers on the same side?":
        "Qual é um erro comum ao mover ponteiros do mesmo lado?",
    "Moving the wrong pointer backwards": "Mover o ponteiro errado para trás",
    "Comparing the pointers to each other": "Comparar os ponteiros entre si",
    "Reading past the end of the array": "Ler para lá do fim do array",
    "Advancing past a valid answer because the condition was checked too late":
        "Passar por uma resposta válida porque a condição foi verificada demasiado tarde",
    "Check the condition after every move, not after a batch of moves.":
        "Verifica a condição depois de cada movimento, não depois de um lote de movimentos.",
    "What is the last step before declaring the solution finished?":
        "Qual é o último passo antes de declarar a solução terminada?",
    "Run it against the brute force on many random inputs and compare":
        "Corrê-la contra a força bruta em muitas entradas aleatórias e comparar",
    "Delete the brute force to keep the file clean": "Apagar a força bruta para manter o ficheiro limpo",
    "Rename the variables one last time": "Mudar os nomes das variáveis uma última vez",
    "Add comments to every line": "Acrescentar comentários a cada linha",
    "Random testing against the oracle is what catches the case nobody thought of.":
        "Testar ao acaso contra o oráculo é o que apanha o caso em que ninguém pensou.",
    "What do interview problems mainly measure?":
        "O que medem principalmente os problemas de entrevista?",
    "How many library functions you know": "Quantas funções de biblioteca conheces",
    "How you move from a vague request to a correct, tested, explained solution":
        "Como passas de um pedido vago a uma solução correta, testada e explicada",
    "How fast you can type": "Quão depressa escreves",
    "How few lines you can use": "Quão poucas linhas usas",
    "The technique is the smallest part; the method is the job.":
        "A técnica é a parte mais pequena; o método é o trabalho.",
}
