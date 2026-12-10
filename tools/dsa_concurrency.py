"""Modulo de Concorrencia: 30 questoes de teoria, sem problemas executaveis.

O nivel e teorico de proposito: exercicios de threads e async exigiriam um
runtime concorrente no judge, que a app offline nao tem. Nasce com a lista de
problemas vazia, caso que o LevelProgress ja trata (RequiredForQuiz e
RequiredForCompletion devolvem 0 sem problemas).

Formato de cada questao: (enunciado, resposta certa, [3 distratores],
explicacao).
"""

THEORY = [
    ("What is a thread?",
     "A path of execution that shares the memory of its process",
     ["A separate program running on the machine",
      "A copy of the whole process in memory",
      "A file the operating system opens"],
     "Threads share the heap and the globals, which is what makes them cheap and dangerous at once."),

    ("What is a race condition?",
     "The result depends on the unpredictable order of concurrent operations",
     ["A loop that never terminates",
      "A program that uses too much memory",
      "A crash caused by a null pointer"],
     "The same inputs can give different outputs because the interleaving is not fixed."),

    ("What is a critical section?",
     "The region of code that touches shared state and must not run concurrently",
     ["The slowest function in the program",
      "The region where a thread waits for input",
      "The first function the program calls"],
     "Marking the region is the first step: everything inside it needs protection."),

    ("What does a mutex guarantee?",
     "Only one thread at a time executes the protected section",
     ["Every thread gets the same share of the processor",
      "Threads run in the order they were created",
      "Shared state is copied for each thread"],
     "Mutual exclusion turns a crowd into a queue, with one holder at a time."),

    ("What is a deadlock?",
     "Two or more threads wait forever, each holding what the next one needs",
     ["A thread that runs too long and is killed",
      "A lock that is released twice",
      "A queue that processes items out of order"],
     "With nobody willing to let go, the circular wait never resolves."),

    ("What is starvation?",
     "A thread never gets its turn because other threads keep going first",
     ["A thread crashes with an unhandled error",
      "A lock is held forever by its owner",
      "A thread runs twice as slow as the others"],
     "The scheduler is not blocked; it simply never picks the unlucky thread."),

    ("What does atomic mean for an operation?",
     "It happens completely or not at all, with no observable middle state",
     ["It is the fastest possible operation",
      "It runs on its own thread",
      "It cannot be interrupted by the user"],
     "Without atomicity, a reader can catch a half-finished write."),

    ("What does thread-safe mean?",
     "The code behaves correctly when called from several threads at once",
     ["The code runs faster with several threads",
      "The code creates its own threads internally",
      "The code refuses to run on more than one thread"],
     "Safety is about correctness under interleaving, not about speed."),

    ("What does an await point in an async function mark?",
     "The place where execution may suspend until something else finishes",
     ["A point where the function starts a new thread",
      "A point where errors are caught",
      "A point where the result is cached"],
     "Suspending frees the thread to do other work while the operation completes."),

    ("What is a coroutine?",
     "A function that can pause and resume, keeping its state between pauses",
     ["A function that runs to completion without stopping",
      "A function that always runs on a background thread",
      "A function that cannot take arguments"],
     "Pausing is the point: the function yields control and picks up exactly where it stopped."),

    ("What is the difference between preemptive and cooperative multitasking?",
     "The system decides when to switch, versus the tasks yielding on their own",
     ["Preemptive tasks are faster and cooperative tasks are safer",
      "Cooperative tasks cannot share memory",
      "Preemptive tasks run one at a time"],
     "Preemption protects the system from a greedy task; cooperation needs the tasks to behave."),

    ("What is a thread pool?",
     "A fixed set of worker threads reused for many short tasks",
     ["A collection of threads spawned per request",
      "A lock that protects several sections at once",
      "A buffer that stores tasks forever"],
     "Reusing threads avoids paying the creation cost for every small job."),

    ("What is a future, a promise, or a task?",
     "A placeholder for a result that does not exist yet",
     ["A thread that runs forever in the background",
      "A lock held until the result is ready",
      "A queue of completed results"],
     "The caller keeps the handle and asks for the value when it needs it."),

    ("Why can a language runtime keep threads from using several cores at once?",
     "A single global lock serialises the parts of the runtime that are not thread-safe",
     ["The operating system forbids the use of several cores",
      "Threads always share one processor by design",
      "The compiler refuses to emit parallel code"],
     "Simpler runtimes buy safety with parallelism; that trade is a language decision."),

    ("What does a semaphore limit?",
     "How many threads may hold a resource at the same time",
     ["How long a thread may hold a lock",
      "How many threads the process may create",
      "How many values a queue may store"],
     "A counting semaphore with N permits lets N threads pass and parks the rest."),

    ("What is a condition variable for?",
     "Letting a thread sleep until some shared state becomes true",
     ["Making a section of code atomic",
      "Copying shared state for each thread",
      "Scheduling threads by priority"],
     "Waiting on a condition beats polling, because the sleeper costs nothing until it is woken."),

    ("What is a context switch?",
     "Saving one thread's state and restoring another's",
     ["Copying data between two threads",
      "Moving a thread from one core to the same core",
      "Releasing a lock early"],
     "The switch itself is pure overhead, which is why too many threads slow a program down."),

    ("What is the difference between a race condition and a data race?",
     "A data race is unsynchronised access to the same memory; a race condition is the wrong outcome that can follow",
     ["A race condition is always a crash and a data race never is",
      "They are two names for the same thing",
      "A data race only happens between processes"],
     "The data race is the mechanism; the race condition is the bug it can produce."),

    ("Why does immutability help concurrent code?",
     "Values that never change cannot be observed half-written",
     ["It makes threads run in a fixed order",
      "It removes the need for any synchronisation at all",
      "It lets threads share the same stack"],
     "Sharing read-only data is safe, which removes whole categories of locks."),

    ("What is message passing between threads?",
     "Sending values through a channel instead of sharing memory",
     ["Writing to a global variable under a lock",
      "Copying the whole heap to each thread",
      "Signalling with shared flags"],
     "The channel owns the handoff, so sender and receiver never touch the same memory."),

    ("What problem does the producer-consumer pattern describe?",
     "One side creates work items and the other processes them, at different speeds",
     ["Two threads writing to the same variable at once",
      "A thread waiting forever for a lock",
      "A worker pool with too few threads"],
     "A bounded queue decouples the two rates and blocks whoever gets too far ahead."),

    ("What is a barrier in concurrent code?",
     "A point where every thread must arrive before any of them continues",
     ["A lock that only one thread may hold",
      "A queue that holds at most one item",
      "A signal that wakes every waiting thread"],
     "Phased algorithms need all participants to finish a phase before the next one starts."),

    ("What does a read-write lock allow?",
     "Many readers at once, but a writer only when alone",
     ["Only one reader at a time",
      "Readers and writers together",
      "Writers always before readers"],
     "Reads dominate most workloads, so sharing them pays off while writes stay exclusive."),

    ("Why is shared mutable state the root of most concurrency bugs?",
     "Every reader must know about every writer, and that knowledge spreads",
     ["Shared memory is slower than message passing",
      "Mutable state cannot be copied safely",
      "Locks cannot protect shared memory"],
     "Remove the sharing or remove the mutation, and most locks disappear with them."),

    ("What does an async operation free the calling thread to do?",
     "Serve other work while the operation completes elsewhere",
     ["Run the same function twice in parallel",
      "Skip the result when it arrives",
      "Block until the operation finishes"],
     "Async is about not idling a thread, not about raw speed."),

    ("What is an event loop?",
     "A single thread that dispatches events and callbacks as they arrive",
     ["A loop that spins until a flag changes",
      "A thread pool with a single worker",
      "A timer that fires at fixed intervals"],
     "One loop, one thread: handlers run one at a time, which keeps their own state simple."),

    ("Why can deeply nested callbacks become hard to maintain?",
     "The control flow is scattered across functions that cannot be read top to bottom",
     ["Each callback needs its own thread",
      "Callbacks cannot return values",
      "The compiler refuses to optimise them"],
     "Async functions keep the steps in one place, in the order they read."),

    ("What is cancellation in concurrent code?",
     "A cooperative signal telling an operation to stop and unwind",
     ["A thread killed instantly by the system",
      "A lock released without notice",
      "A queue emptied by force"],
     "Cooperative cancellation lets the operation clean up, instead of dying mid-write."),

    ("What makes a collection thread-safe?",
     "Its operations keep their invariants when called from several threads at once",
     ["It stores its elements on the heap",
      "It sorts its elements under a lock",
      "It refuses to grow while in use"],
     "Safety is per operation: a safe list keeps two list operations from interleaving badly."),

    ("What is the first rule of concurrent design?",
     "Share as little mutable state as possible, and document what remains",
     ["Always prefer many threads over few",
      "Lock every shared object twice",
      "Never let two threads read the same value"],
     "Every lock is a promise someone must keep; the best design keeps few promises."),
]

LEVEL = {
    "key": "concurrency",
    "title": "Concurrency",
    "description": (
        "Threads, async, and the problems that only appear when two things run at "
        "once: races, deadlocks, and lost updates. A theory level by design - the "
        "judge runs one program at a time, so the ideas come first here and the "
        "practice waits for a runtime that can keep up."
    ),
    "theory": THEORY,
}