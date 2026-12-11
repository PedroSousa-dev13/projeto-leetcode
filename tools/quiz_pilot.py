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


MODULE_2 = {
    "key": "oddone2",
    "title": "Odd One Out, Round Two",
    "description": (
        "Segundo modulo do formato \"qual destas nao e...\": mais trinta perguntas em que "
        "tres opcoes pertencem ao mesmo grupo e uma nao. A intrusa e sempre a resposta."
    ),
    "theory": [
        ("Which of these is not a sorting algorithm?",
         "A cache",
         ["Bubble sort", "Merge sort", "Quick sort"],
         "A cache stores results so work is skipped; the other three reorder elements into sorted order."),

        ("Which of these is not a primitive data type in most languages?",
         "An array",
         ["An integer", "A boolean", "A character"],
         "An array is composite: it holds many values under one name, while the other three each hold a single value."),

        ("Which of these is not an HTTP method?",
         "SQL",
         ["GET", "POST", "DELETE"],
         "SQL is a query language for databases; the other three are request methods defined by HTTP."),

        ("Which of these is not a principle of object-oriented programming?",
         "Loop unrolling",
         ["Encapsulation", "Inheritance", "Polymorphism"],
         "Loop unrolling is a compiler optimisation; the other three describe how objects expose behaviour and state."),

        ("Which of these is not a valid variable name in most languages?",
         "2total",
         ["total", "_total", "total2"],
         "A name cannot start with a digit: the leading 2 turns this one into an expression, not an identifier."),

        ("Which of these is not a relational database?",
         "Redis",
         ["PostgreSQL", "SQLite", "MySQL"],
         "Redis is an in-memory key-value store; the other three keep tables and answer SQL."),

        ("Which of these is not a Big-O complexity?",
         "O(and)",
         ["O(1)", "O(n)", "O(n log n)"],
         "'O(and)' names no growth behaviour; the other three describe constant, linear and near-linear growth."),

        ("Which of these is not a loop?",
         "yield",
         ["for", "while", "do-while"],
         "yield hands a value back to the caller; the other three repeat a block until a condition changes."),

        ("Which of these is not a version control concept?",
         "A table",
         ["A commit", "A branch", "A merge"],
         "A table stores rows in a database; the other three are how version control tracks and combines history."),

        ("Which of these is not immutable in Python?",
         "A list",
         ["A tuple", "A string", "A frozenset"],
         "A list can change in place; the other three only produce new values when they are 'modified'."),

        ("Which of these is not a git command?",
         "compile",
         ["clone", "fetch", "rebase"],
         "compile builds a program; the other three move history between or within repositories."),

        ("Which of these is not a Boolean operator?",
         "sqrt",
         ["and", "or", "not"],
         "sqrt computes a square root; the other three combine truth values into one."),

        ("Which of these is not a type of software testing?",
         "A loop",
         ["Unit", "Integration", "Regression"],
         "A loop repeats a block; the other three name what a test targets and when it runs."),

        ("Which of these is not a design pattern?",
         "sort()",
         ["Singleton", "Observer", "Factory"],
         "sort() is a library call; the other three are named solutions to recurring design problems."),

        ("Which of these is not a string method in most languages?",
         "index() on a set",
         ["upper()", "split()", "trim()"],
         "A set has no order, so it has no index to read; the other three transform or cut strings."),

        ("Which of these is not a numeric type?",
         "A character",
         ["An integer", "A float", "A decimal"],
         "A character holds a symbol, not a quantity; the other three hold numbers that can be added."),

        ("Which of these is not a way to handle errors?",
         "A loop",
         ["An exception", "A return code", "A result type"],
         "A loop repeats work; the other three signal and carry a failure to whoever can handle it."),

        ("Which of these is not a programming paradigm?",
         "A queue",
         ["Imperative", "Functional", "Logic"],
         "A queue is a data structure; the other three are styles of structuring a whole program."),

        ("Which of these is not a data structure operation?",
         "A prompt",
         ["push", "peek", "poll"],
         "A prompt asks the user something; the other three add or read elements in stacks and queues."),

        ("Which of these is not a memory area in a process?",
         "The browser",
         ["The stack", "The heap", "The static segment"],
         "The browser is a program; the other three are regions where one process keeps its data."),

        ("Which of these is not a property of a sort?",
         "A hash table",
         ["Stable", "In-place", "Adaptive"],
         "A hash table stores values by key; the other three describe how a sort behaves on its input."),

        ("Which of these is not a keyword that opens a function?",
         "func_table",
         ["def", "fn", "function"],
         "func_table is a name choice, not a keyword; the other three introduce a function definition."),

        ("Which of these is not a cloud service model?",
         "A stack trace",
         ["IaaS", "PaaS", "SaaS"],
         "A stack trace is a debugging aid; the other three describe what a provider operates for you."),

        ("Which of these is not a prefix for a numeric literal?",
         "A quote mark",
         ["0x", "0b", "0o"],
         "A quote delimits text; the other three introduce hexadecimal, binary and octal literals."),

        ("Which of these is not a scheduling policy?",
         "A merge sort",
         ["Round-robin", "First-come", "Priority"],
         "Merge sort orders data; the other three choose which task gets the machine next."),

        ("Which of these is not a kind of primary key?",
         "A loop index",
         ["Surrogate", "Natural", "Composite"],
         "A loop index exists only while the program runs; the other three identify rows in a table."),

        ("Which of these is not a JSON value type?",
         "A function",
         ["A string", "An array", "null"],
         "JSON carries data, not code; the other three are values any JSON document can hold."),

        ("Which of these is not a way to repeat code?",
         "A comment",
         ["Recursion", "A for loop", "A while loop"],
         "A comment explains code; the other three make it run again with new values."),

        ("Which of these is not a common cause of a null value?",
         "A sorted list",
         ["An uninitialised variable", "A missing key", "An empty lookup"],
         "Sorting a list keeps its values; the other three are where 'no value' usually comes from."),

        ("Which of these is not part of the HTTP request line?",
         "A cookie jar",
         ["A method", "A path", "A version"],
         "A cookie jar keeps cookies between requests; the other three form the request line itself."),
    ],
}
