"""Piloto do formato "qual destas NAO e..." (eixo 5 do plano de pratica).

O eixo 5 pedia duas camadas: uma gratis (feedback em dois tempos, teclas 1-4) e
uma que exige conteudo — perguntas de negacao ("qual destas nao e...") e "onde
esta o erro neste codigo". A camada gratis foi feita com a dinamica do quiz; esta
e a outra, num **so modulo**, para medir antes de alargar as 2 760 perguntas.

Cada pergunta tem tres opcoes que *pertencem* ao grupo e uma que nao. A resposta
certa e sempre a intrusa — e por isso que o formato obriga a ler as quatro em vez
de reconhecer a certa.
"""

MODULE = {
    "key": "oddone",
    "title": "Spot the Odd One Out",
    "description": (
        "Um modulo piloto do formato \"qual destas nao e...\": em cada pergunta tres opcoes "
        "pertencem ao mesmo grupo e uma nao. Ler as quatro alternativas e o exercicio."
    ),
    "theory": [
        ("Which of these is not a linear data structure?",
         "A binary tree",
         ["A stack", "A queue", "A linked list"],
         "A tree branches: one node leads to two, so the elements stop forming a single line."),

        ("Which of these is not a comparison operator?",
         "=",
         ["==", "<", ">="],
         "A single equals sign assigns a value; comparing two values needs the double sign."),

        ("Which of these is not a primitive type?",
         "Array",
         ["Integer", "Boolean", "Character"],
         "An array is built from primitives and holds several values, which makes it a composite type."),

        ("Which of these is not a valid index in an array of five elements?",
         "5",
         ["0", "4", "2"],
         "With zero-based indexing the last valid position is four, so five already falls outside."),

        ("Which of these is not a property of a stack?",
         "The oldest element leaves first",
         ["The newest element leaves first", "It supports push and pop", "It can be built on an array"],
         "A stack removes whatever arrived most recently; serving the oldest first is a queue."),

        ("Which of these is not a property of a queue?",
         "The newest element leaves first",
         ["The oldest element leaves first", "It supports enqueue and dequeue", "It can be built on a linked list"],
         "A queue serves whoever arrived first, so the newest element waits at the back."),

        ("Which of these is not a reason to split code into functions?",
         "It makes the compiler skip type checks",
         ["It removes duplication", "It gives a name to an idea", "It makes testing easier"],
         "Splitting code organises it for people; the compiler still checks every type."),

        ("Which of these is not a sorting algorithm?",
         "Breadth-first search",
         ["Bubble sort", "Merge sort", "Insertion sort"],
         "Breadth-first search walks the edges of a graph and never orders a collection."),

        ("Which of these is not a search algorithm?",
         "Selection sort",
         ["Linear search", "Binary search", "Depth-first search"],
         "Selection sort arranges values in order; the other three look for one value."),

        ("Which of these is not required for binary search to work?",
         "A linked list",
         ["Sorted data", "Random access by index", "A way to compare elements"],
         "Binary search has to jump straight to the middle, which an array allows and a list does not."),

        ("Which of these is not part of a while loop?",
         "A return value",
         ["A condition", "A body", "A way to end"],
         "A loop repeats work until the condition fails; it does not produce a value of its own."),

        ("Which of these is not a common cause of an infinite loop?",
         "Updating the loop variable inside the body",
         ["A condition that never becomes false", "Forgetting to update the counter", "Comparing the wrong variable"],
         "Updating the variable is exactly what lets the loop finish; the other three keep it running."),

        ("Which of these is not a way to handle an error?",
         "Ignoring it and hoping",
         ["Returning an error value", "Raising an exception", "Logging it and stopping"],
         "An ignored error still happened; the other three make it visible to someone."),

        ("Which of these is not a property of a hash table?",
         "Keys are kept in sorted order",
         ["Lookup is constant on average", "It uses a hash function", "Two keys can collide"],
         "A hash table scatters keys by their hash, so keeping them ordered is not part of the deal."),

        ("Which of these is not true of a linked list?",
         "Reading the element at position n is constant time",
         ["Inserting at the front is constant time", "Each node points to the next", "It grows without copying everything"],
         "Reaching position n means walking n links, which makes access linear."),

        ("Which of these is not a graph traversal?",
         "Binary search",
         ["Depth-first search", "Breadth-first search", "A topological sort"],
         "Binary search assumes order and halves a range; it never walks an edge."),

        ("Which of these is not a growth class?",
         "O(1/n)",
         ["O(1)", "O(n log n)", "O(2^n)"],
         "Work cannot shrink as the input grows, so dividing by n is not a class of its own."),

        ("Which of these is not true of recursion?",
         "It always uses less memory than a loop",
         ["It needs a base case", "Each call keeps its own state", "It can overflow the stack"],
         "Every pending call sits on the stack, so recursion usually costs more memory."),

        ("Which of these is not a benefit of a clear variable name?",
         "It makes the program compile faster",
         ["It explains the intent", "It makes review easier", "It reduces the comments needed"],
         "Names are read by people; the compiler treats every name the same way."),

        ("Which of these is not a test case worth writing?",
         "Only the input that already works",
         ["The empty input", "The largest allowed input", "An input at the boundary"],
         "A test that repeats a path already known to pass proves nothing new."),

        ("Which of these is not a reason a program crashes?",
         "The code has no comments",
         ["Reading past the end of an array", "Dividing by zero", "Dereferencing a missing value"],
         "Comments disappear at compile time, so they cannot make a running program fail."),

        ("Which of these is not a boolean operator?",
         "maybe",
         ["and", "or", "not"],
         "A boolean operator has to answer true or false, and maybe answers neither."),

        ("Which of these is not a string operation?",
         "Rounding to the nearest integer",
         ["Taking the length", "Joining two strings", "Extracting a substring"],
         "Rounding turns one number into another and never touches text."),

        ("Which of these is not an integer?",
         "3.5",
         ["-7", "0", "1000000"],
         "An integer has no fractional part, and 3.5 has one."),

        ("Which of these is not a scope?",
         "The colour of the terminal",
         ["A function body", "A loop body", "A block of code"],
         "A scope is a region where a name is visible, not a setting of the window."),

        ("Which of these is not a way to avoid duplicating code?",
         "Pasting the block a second time",
         ["Extracting a function", "Using a loop", "Passing a parameter"],
         "Pasting is the duplication itself; the other three remove it."),

        ("Which of these is not a characteristic of a good function?",
         "It does several unrelated things",
         ["It has one job", "Its name says what it does", "It is easy to test"],
         "A function with many jobs is hard to name, hard to test and hard to reuse."),

        ("Which of these is not a reason to prefer an array over a linked list?",
         "You insert in the middle very often",
         ["You read by index very often", "You want the values close in memory", "You know the size up front"],
         "Inserting in the middle shifts elements in an array, which is exactly where a list wins."),

        ("Which of these is not a step of the debugging loop?",
         "Guessing until it works",
         ["Reproducing the fault", "Forming a hypothesis", "Confirming the fix"],
         "Guessing skips the evidence; the other three are how the evidence gets built."),

        ("Which of these is not true about the size of a problem?",
         "Bigger input always means slower code",
         ["Some work does not depend on the input", "Reading the input already costs something", "Doubling the input can double the work"],
         "Constant work ignores the input size, so growth is not automatic."),
    ],
}
