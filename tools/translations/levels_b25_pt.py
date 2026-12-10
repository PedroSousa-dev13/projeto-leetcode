"""Traducoes do nivel 25 (concorrencia) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 25: meta ----
    "Concurrency": "Concorrência",
    "Threads, async, and the problems that only appear when two things run at once: races, deadlocks, and lost updates. A theory level by design - the judge runs one program at a time, so the ideas come first here and the practice waits for a runtime that can keep up.":
        "Threads, async e os problemas que só aparecem quando duas coisas correm ao mesmo tempo: corridas, deadlocks e atualizações perdidas. É um nível de teoria por desenho — o juiz corre um programa de cada vez, por isso as ideias vêm primeiro e a prática espera por um runtime que acompanhe.",

    # ---- conceitos ----
    "What is a thread?": "O que é uma thread?",
    "A path of execution that shares the memory of its process":
        "Um caminho de execução que partilha a memória do seu processo",
    "A separate program running on the machine": "Um programa separado a correr na máquina",
    "A copy of the whole process in memory": "Uma cópia do processo todo em memória",
    "A file the operating system opens": "Um ficheiro que o sistema operativo abre",
    "Threads share the heap and the globals, which is what makes them cheap and dangerous at once.":
        "As threads partilham o heap e as globais, e é isso que as torna baratas e perigosas ao mesmo tempo.",
    "What is a race condition?": "O que é uma condição de corrida?",
    "A loop that never terminates": "Um ciclo que nunca termina",
    "The result depends on the unpredictable order of concurrent operations":
        "O resultado depende da ordem imprevisível das operações concorrentes",
    "A program that uses too much memory": "Um programa que usa memória a mais",
    "A crash caused by a null pointer": "Um crash causado por um ponteiro nulo",
    "The same inputs can give different outputs because the interleaving is not fixed.":
        "As mesmas entradas podem dar saídas diferentes porque o intercalar não é fixo.",
    "What is a critical section?": "O que é uma secção crítica?",
    "The slowest function in the program": "A função mais lenta do programa",
    "The region where a thread waits for input": "A região onde uma thread espera por entrada",
    "The region of code that touches shared state and must not run concurrently":
        "A região de código que toca em estado partilhado e não pode correr em simultâneo",
    "The first function the program calls": "A primeira função que o programa chama",
    "Marking the region is the first step: everything inside it needs protection.":
        "Marcar a região é o primeiro passo: tudo dentro dela precisa de proteção.",
    "What does a mutex guarantee?": "O que garante um mutex?",
    "Every thread gets the same share of the processor":
        "Cada thread recebe a mesma parte do processador",
    "Threads run in the order they were created": "As threads correm pela ordem em que foram criadas",
    "Shared state is copied for each thread": "O estado partilhado é copiado para cada thread",
    "Only one thread at a time executes the protected section":
        "Só uma thread de cada vez executa a secção protegida",
    "Mutual exclusion turns a crowd into a queue, with one holder at a time.":
        "A exclusão mútua transforma uma multidão numa fila, com um detentor de cada vez.",
    "What is a deadlock?": "O que é um deadlock?",
    "Two or more threads wait forever, each holding what the next one needs":
        "Duas ou mais threads esperam para sempre, cada uma com o que a seguinte precisa",
    "A thread that runs too long and is killed": "Uma thread que corre demasiado e é morta",
    "A lock that is released twice": "Um lock libertado duas vezes",
    "A queue that processes items out of order": "Uma fila que processa itens fora de ordem",
    "With nobody willing to let go, the circular wait never resolves.":
        "Sem ninguém disposto a largar, a espera circular nunca se resolve.",
    "What is starvation?": "O que é inanição (starvation)?",
    "A thread crashes with an unhandled error": "Uma thread rebenta com um erro não tratado",
    "A thread never gets its turn because other threads keep going first":
        "Uma thread nunca tem a sua vez porque outras passam sempre primeiro",
    "A lock is held forever by its owner": "Um lock fica preso para sempre pelo dono",
    "A thread runs twice as slow as the others": "Uma thread corre a metade da velocidade das outras",
    "The scheduler is not blocked; it simply never picks the unlucky thread.":
        "O escalonador não está bloqueado; simplesmente nunca escolhe a thread azarada.",
    "What does atomic mean for an operation?":
        "O que significa atómico numa operação?",
    "It is the fastest possible operation": "É a operação mais rápida possível",
    "It runs on its own thread": "Corre na sua própria thread",
    "It happens completely or not at all, with no observable middle state":
        "Acontece por completo ou não acontece, sem estado intermédio observável",
    "It cannot be interrupted by the user": "Não pode ser interrompida pelo utilizador",
    "Without atomicity, a reader can catch a half-finished write.":
        "Sem atomicidade, um leitor pode apanhar uma escrita a meio.",
    "What does thread-safe mean?": "O que significa thread-safe?",
    "The code runs faster with several threads": "O código corre mais depressa com várias threads",
    "The code creates its own threads internally": "O código cria as suas próprias threads",
    "The code refuses to run on more than one thread": "O código recusa correr em mais de uma thread",
    "The code behaves correctly when called from several threads at once":
        "O código comporta-se corretamente quando é chamado de várias threads ao mesmo tempo",
    "Safety is about correctness under interleaving, not about speed.":
        "A segurança é sobre correção sob intercalar, não sobre velocidade.",
    "What does an await point in an async function mark?":
        "O que marca um ponto await numa função async?",
    "The place where execution may suspend until something else finishes":
        "O local onde a execução pode suspender até outra coisa terminar",
    "A point where the function starts a new thread": "Um ponto onde a função arranca uma nova thread",
    "A point where errors are caught": "Um ponto onde os erros são apanhados",
    "A point where the result is cached": "Um ponto onde o resultado é guardado em cache",
    "Suspending frees the thread to do other work while the operation completes.":
        "Suspender liberta a thread para outro trabalho enquanto a operação termina.",
    "What is a coroutine?": "O que é uma corrotina?",
    "A function that runs to completion without stopping":
        "Uma função que corre até ao fim sem parar",
    "A function that can pause and resume, keeping its state between pauses":
        "Uma função que pode pausar e retomar, guardando o estado entre pausas",
    "A function that always runs on a background thread":
        "Uma função que corre sempre numa thread em segundo plano",
    "A function that cannot take arguments": "Uma função que não recebe argumentos",
    "Pausing is the point: the function yields control and picks up exactly where it stopped.":
        "Pausar é o ponto: a função cede o controlo e retoma exatamente onde parou.",
    "What is the difference between preemptive and cooperative multitasking?":
        "Qual é a diferença entre multitarefa preemptiva e cooperativa?",
    "Preemptive tasks are faster and cooperative tasks are safer":
        "As tarefas preemptivas são mais rápidas e as cooperativas mais seguras",
    "Cooperative tasks cannot share memory": "As tarefas cooperativas não podem partilhar memória",
    "The system decides when to switch, versus the tasks yielding on their own":
        "O sistema decide quando trocar, em vez de as tarefas cederem por si",
    "Preemptive tasks run one at a time": "As tarefas preemptivas correm uma de cada vez",
    "Preemption protects the system from a greedy task; cooperation needs the tasks to behave.":
        "A preempção protege o sistema de uma tarefa gulosa; a cooperação precisa que as tarefas se portem bem.",
    "What is a thread pool?": "O que é um pool de threads?",
    "A collection of threads spawned per request": "Uma coleção de threads criadas por pedido",
    "A lock that protects several sections at once": "Um lock que protege várias secções de uma vez",
    "A buffer that stores tasks forever": "Um buffer que guarda tarefas para sempre",
    "A fixed set of worker threads reused for many short tasks":
        "Um conjunto fixo de threads trabalhadoras reutilizadas em muitas tarefas curtas",
    "Reusing threads avoids paying the creation cost for every small job.":
        "Reutilizar threads evita pagar o custo de criação em cada tarefa pequena.",
    "What is a future, a promise, or a task?":
        "O que é um future, uma promise ou uma task?",
    "A placeholder for a result that does not exist yet":
        "Um marcador para um resultado que ainda não existe",
    "A thread that runs forever in the background": "Uma thread que corre para sempre em segundo plano",
    "A lock held until the result is ready": "Um lock preso até o resultado estar pronto",
    "A queue of completed results": "Uma fila de resultados concluídos",
    "The caller keeps the handle and asks for the value when it needs it.":
        "Quem chama guarda o handle e pede o valor quando precisa.",
    "Why can a language runtime keep threads from using several cores at once?":
        "Porque é que um runtime de linguagem pode impedir as threads de usar vários núcleos ao mesmo tempo?",
    "The operating system forbids the use of several cores":
        "O sistema operativo proíbe o uso de vários núcleos",
    "A single global lock serialises the parts of the runtime that are not thread-safe":
        "Um só lock global serializa as partes do runtime que não são thread-safe",
    "Threads always share one processor by design": "As threads partilham sempre um processador por desenho",
    "The compiler refuses to emit parallel code": "O compilador recusa gerar código paralelo",
    "Simpler runtimes buy safety with parallelism; that trade is a language decision.":
        "Os runtimes mais simples trocam paralelismo por segurança; essa troca é uma decisão da linguagem.",
    "What does a semaphore limit?": "O que limita um semáforo?",
    "How long a thread may hold a lock": "Quanto tempo uma thread pode ter um lock",
    "How many threads the process may create": "Quantas threads o processo pode criar",
    "How many threads may hold a resource at the same time":
        "Quantas threads podem ter um recurso ao mesmo tempo",
    "How many values a queue may store": "Quantos valores uma fila pode guardar",
    "A counting semaphore with N permits lets N threads pass and parks the rest.":
        "Um semáforo de contagem com N licenças deixa passar N threads e estaciona as restantes.",
    "What is a condition variable for?": "Para que serve uma variável de condição?",
    "Making a section of code atomic": "Tornar uma secção de código atómica",
    "Copying shared state for each thread": "Copiar o estado partilhado para cada thread",
    "Scheduling threads by priority": "Escalonar threads por prioridade",
    "Letting a thread sleep until some shared state becomes true":
        "Deixar uma thread dormir até um estado partilhado ficar verdadeiro",
    "Waiting on a condition beats polling, because the sleeper costs nothing until it is woken.":
        "Esperar por uma condição é melhor do que sondar, porque quem dorme não custa nada até ser acordado.",
    "What is a context switch?": "O que é uma troca de contexto?",
    "Saving one thread's state and restoring another's":
        "Guardar o estado de uma thread e restaurar o de outra",
    "Copying data between two threads": "Copiar dados entre duas threads",
    "Moving a thread from one core to the same core": "Mover uma thread de um núcleo para o mesmo núcleo",
    "Releasing a lock early": "Libertar um lock cedo",
    "The switch itself is pure overhead, which is why too many threads slow a program down.":
        "A troca em si é custo puro, e é por isso que demasiadas threads abrandam um programa.",
    "What is the difference between a race condition and a data race?":
        "Qual é a diferença entre condição de corrida e data race?",
    "A race condition is always a crash and a data race never is":
        "Uma condição de corrida é sempre um crash e uma data race nunca é",
    "A data race is unsynchronised access to the same memory; a race condition is the wrong outcome that can follow":
        "Uma data race é acesso não sincronizado à mesma memória; uma condição de corrida é o resultado errado que pode seguir-se",
    "They are two names for the same thing": "São dois nomes para a mesma coisa",
    "A data race only happens between processes": "Uma data race só acontece entre processos",
    "The data race is the mechanism; the race condition is the bug it can produce.":
        "A data race é o mecanismo; a condição de corrida é o bug que ele pode produzir.",
    "Why does immutability help concurrent code?":
        "Porque é que a imutabilidade ajuda o código concorrente?",
    "It makes threads run in a fixed order": "Faz as threads correrem numa ordem fixa",
    "It removes the need for any synchronisation at all": "Remove a necessidade de qualquer sincronização",
    "Values that never change cannot be observed half-written":
        "Valores que nunca mudam não podem ser vistos a meio de uma escrita",
    "It lets threads share the same stack": "Deixa as threads partilhar a mesma pilha",
    "Sharing read-only data is safe, which removes whole categories of locks.":
        "Partilhar dados só de leitura é seguro, o que remove categorias inteiras de locks.",
    "What is message passing between threads?":
        "O que é passagem de mensagens entre threads?",
    "Writing to a global variable under a lock": "Escrever numa variável global sob um lock",
    "Copying the whole heap to each thread": "Copiar o heap todo para cada thread",
    "Signalling with shared flags": "Sinalizar com indicadores partilhados",
    "Sending values through a channel instead of sharing memory":
        "Enviar valores por um canal em vez de partilhar memória",
    "The channel owns the handoff, so sender and receiver never touch the same memory.":
        "O canal é dono da entrega, por isso emissor e recetor nunca tocam na mesma memória.",
    "What problem does the producer-consumer pattern describe?":
        "Que problema descreve o padrão produtor-consumidor?",
    "One side creates work items and the other processes them, at different speeds":
        "Um lado cria itens de trabalho e o outro processa-os, a velocidades diferentes",
    "Two threads writing to the same variable at once": "Duas threads a escrever na mesma variável ao mesmo tempo",
    "A thread waiting forever for a lock": "Uma thread a esperar para sempre por um lock",
    "A worker pool with too few threads": "Um pool de trabalhadores com poucas threads",
    "A bounded queue decouples the two rates and blocks whoever gets too far ahead.":
        "Uma fila limitada desacopla as duas velocidades e bloqueia quem se adiantar demasiado.",
    "What is a barrier in concurrent code?":
        "O que é uma barreira em código concorrente?",
    "A lock that only one thread may hold": "Um lock que só uma thread pode ter",
    "A point where every thread must arrive before any of them continues":
        "Um ponto onde todas as threads têm de chegar antes de alguma continuar",
    "A queue that holds at most one item": "Uma fila que guarda no máximo um item",
    "A signal that wakes every waiting thread": "Um sinal que acorda todas as threads à espera",
    "Phased algorithms need all participants to finish a phase before the next one starts.":
        "Os algoritmos por fases precisam que todos os participantes acabem uma fase antes de a seguinte começar.",
    "What does a read-write lock allow?":
        "O que permite um lock de leitura-escrita?",
    "Only one reader at a time": "Só um leitor de cada vez",
    "Readers and writers together": "Leitores e escritores juntos",
    "Many readers at once, but a writer only when alone":
        "Muitos leitores ao mesmo tempo, mas um escritor só quando está sozinho",
    "Writers always before readers": "Os escritores sempre antes dos leitores",
    "Reads dominate most workloads, so sharing them pays off while writes stay exclusive.":
        "As leituras dominam a maioria das cargas, por isso partilhá-las compensa enquanto as escritas ficam exclusivas.",
    "Why is shared mutable state the root of most concurrency bugs?":
        "Porque é que o estado mutável partilhado é a raiz da maioria dos bugs de concorrência?",
    "Shared memory is slower than message passing": "A memória partilhada é mais lenta do que a passagem de mensagens",
    "Mutable state cannot be copied safely": "O estado mutável não pode ser copiado com segurança",
    "Locks cannot protect shared memory": "Os locks não protegem a memória partilhada",
    "Every reader must know about every writer, and that knowledge spreads":
        "Cada leitor tem de saber de cada escritor, e esse conhecimento espalha-se",
    "Remove the sharing or remove the mutation, and most locks disappear with them.":
        "Remove a partilha ou remove a mutação, e a maioria dos locks desaparece com elas.",
    "What does an async operation free the calling thread to do?":
        "O que liberta uma operação async a thread que a chamou?",
    "Serve other work while the operation completes elsewhere":
        "Servir outro trabalho enquanto a operação termina noutro lado",
    "Run the same function twice in parallel": "Correr a mesma função duas vezes em paralelo",
    "Skip the result when it arrives": "Saltar o resultado quando chega",
    "Block until the operation finishes": "Bloquear até a operação terminar",
    "Async is about not idling a thread, not about raw speed.":
        "O async é sobre não deixar uma thread parada, não sobre velocidade bruta.",
    "What is an event loop?": "O que é um ciclo de eventos?",
    "A loop that spins until a flag changes": "Um ciclo que gira até um indicador mudar",
    "A single thread that dispatches events and callbacks as they arrive":
        "Uma só thread que despacha eventos e callbacks à chegada",
    "A thread pool with a single worker": "Um pool de threads com um só trabalhador",
    "A timer that fires at fixed intervals": "Um temporizador que dispara em intervalos fixos",
    "One loop, one thread: handlers run one at a time, which keeps their own state simple.":
        "Um ciclo, uma thread: os tratadores correm um de cada vez, o que mantém o estado deles simples.",
    "Why can deeply nested callbacks become hard to maintain?":
        "Porque é que callbacks muito encadeados se tornam difíceis de manter?",
    "Each callback needs its own thread": "Cada callback precisa da sua própria thread",
    "Callbacks cannot return values": "Os callbacks não podem devolver valores",
    "The control flow is scattered across functions that cannot be read top to bottom":
        "O fluxo de controlo espalha-se por funções que não se lêem de cima para baixo",
    "The compiler refuses to optimise them": "O compilador recusa otimizá-los",
    "Async functions keep the steps in one place, in the order they read.":
        "As funções async mantêm os passos num só lugar, pela ordem em que se lêem.",
    "What is cancellation in concurrent code?":
        "O que é cancelamento em código concorrente?",
    "A thread killed instantly by the system": "Uma thread morta de imediato pelo sistema",
    "A lock released without notice": "Um lock libertado sem aviso",
    "A queue emptied by force": "Uma fila esvaziada à força",
    "A cooperative signal telling an operation to stop and unwind":
        "Um sinal cooperativo a dizer a uma operação para parar e desenrolar",
    "Cooperative cancellation lets the operation clean up, instead of dying mid-write.":
        "O cancelamento cooperativo deixa a operação limpar, em vez de morrer a meio de uma escrita.",
    "What makes a collection thread-safe?":
        "O que torna uma coleção thread-safe?",
    "Its operations keep their invariants when called from several threads at once":
        "As suas operações mantêm os invariantes quando chamadas de várias threads ao mesmo tempo",
    "It stores its elements on the heap": "Guarda os elementos no heap",
    "It sorts its elements under a lock": "Ordena os elementos sob um lock",
    "It refuses to grow while in use": "Recusa crescer enquanto está em uso",
    "Safety is per operation: a safe list keeps two list operations from interleaving badly.":
        "A segurança é por operação: uma lista segura evita que duas operações se intercalem mal.",
    "What is the first rule of concurrent design?":
        "Qual é a primeira regra do desenho concorrente?",
    "Always prefer many threads over few": "Preferir sempre muitas threads a poucas",
    "Share as little mutable state as possible, and document what remains":
        "Partilhar o mínimo de estado mutável possível e documentar o que resta",
    "Lock every shared object twice": "Bloquear cada objeto partilhado duas vezes",
    "Never let two threads read the same value": "Nunca deixar duas threads ler o mesmo valor",
    "Every lock is a promise someone must keep; the best design keeps few promises.":
        "Cada lock é uma promessa que alguém tem de cumprir; o melhor desenho faz poucas promessas.",
}
