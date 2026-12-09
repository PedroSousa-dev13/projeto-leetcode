"""Modulo de Depuracao & Testes: 30 questoes de teoria (5 linguagens).

O eixo do nivel e o metodo de depuracao — reproduzir, isolar, hipotese,
confirmar — mais os testes unitarios que impedem um defeito corrigido de
voltar. Os problemas (todas tarefas `Kind = Fix`, uma por familia de defeito)
vivem em tools/build-debug-level.py, porque copiam casos e referencia de
problemas ja verificados no catalogo.

Formato de cada questao: (enunciado, resposta certa, [3 distratores],
explicacao). O gerador roda a posicao da resposta certa por 0,1,2,3.
"""

THEORY = [
    ("What is the first step when a program gives the wrong answer?",
     "Reproduce the failure with the smallest input that still fails",
     ["Rewrite the program from scratch", "Change code at random until the output looks right",
      "Ask someone else to run the program for you"],
     "A small failing input makes the defect visible and keeps every later step cheap."),

    ("What does it mean to isolate a defect?",
     "Narrow down the part of the program where the wrong value appears",
     ["Delete the parts of the program that look suspicious",
      "Run the program on a bigger input to see the pattern",
      "Move the suspicious code to another file"],
     "Isolating turns a whole program into a few lines worth reading closely."),

    ("What is a hypothesis in debugging?",
     "A named suspect: the specific line or assumption believed to be wrong",
     ["A guess with no way to check it", "The first error message the program prints",
      "A rewritten version of the program"],
     "A hypothesis can be tested; a vague feeling cannot."),

    ("What confirms a hypothesis about a defect?",
     "A printout or a test that shows the suspect value is indeed wrong",
     ["The program compiles without warnings", "The output changed after any edit",
      "A colleague agrees the code reads well"],
     "Confirmation means seeing the wrong value, not just any change in behaviour."),

    ("Why fix one defect at a time?",
     "Two changes at once hide which one actually fixed the failure",
     ["The compiler only accepts one edit per run", "Fixes interfere with each other in memory",
      "It is faster to edit many lines at once"],
     "If everything changes together, a new failure has no obvious cause."),

    ("After a fix passes, what should you check before moving on?",
     "That the cases which already passed still pass",
     ["That the program is shorter than before", "That the fix works on inputs it never saw",
      "That the comments describe the change"],
     "A fix that breaks a working case has moved the defect, not removed it."),

    ("What is a regression?",
     "A case that used to pass and fails after a change",
     ["A case that fails for the first time", "A case with unusually large input",
      "A test that runs slower than expected"],
     "Regression means going backwards: the change cost something that already worked."),

    ("Why keep tests for defects you already fixed?",
     "They stop the same defect from coming back unnoticed",
     ["They make the program run faster", "They replace the need to read the code",
      "They are required by the compiler"],
     "A fixed defect that returns is caught the moment the test runs again."),

    ("What does a stack trace show?",
     "The chain of calls that led to the failure, innermost first",
     ["Every line the program executed, in order", "The values of all variables at the end",
      "The line where the program started"],
     "Reading it bottom-up tells the story; the top frame is where it broke."),

    ("Which frame of a stack trace usually names the defect?",
     "The topmost frame in your own code",
     ["The bottom frame, where the entry point is", "Any frame coming from a library",
      "The frame with the largest line number"],
     "The topmost frame is the deepest point reached; the defect sits at the boundary with the libraries."),

    ("What is an assertion in a test?",
     "A statement that must hold, or the test fails",
     ["A message printed when the test passes", "A comment describing the expected value",
      "A variable that holds the test input"],
     "The assertion is the test: everything around it is arrangement."),

    ("What does arrange, act, assert describe?",
     "Set up the input, run the code, check the result",
     ["Write the code, compile it, ship it", "Read the input, print it, exit",
      "Plan the work, code the work, review the work"],
     "The three phases keep a test short and readable from top to bottom."),

    ("What makes a good unit test?",
     "It checks one behaviour and fails for one reason",
     ["It runs every function in the program", "It uses the largest input available",
      "It depends on the order the tests run in"],
     "A test that checks one thing points straight at the defect when it fails."),

    ("What does a failing test tell you before you read any code?",
     "Something that used to work changed, or a new case is wrong",
     ["The program will crash for the user", "The compiler rejected the build",
      "The test itself is outdated"],
     "The failure is a fact about behaviour; the cause still has to be found."),

    ("Why test boundary values like 0, 1 and the last element?",
     "Defects cluster where a range or a loop turns a corner",
     ["They are the easiest values to type", "The judge only uses boundaries",
      "Boundary values run faster than other values"],
     "Off-by-one and empty-range defects live exactly at those corners."),

    ("What is the empty input case?",
     "The input with no items, where a loop body never runs",
     ["An input made only of zeroes", "An input with a single item",
      "An input that ends without a newline"],
     "Code that assumes one item often breaks precisely when there are none."),

    ("What does print debugging add that reading the code does not?",
     "The actual values at a chosen moment of the run",
     ["A permanent record of every failure", "A guarantee the bug is in that function",
      "The correct answer for the failing input"],
     "Reading shows what should happen; printing shows what does happen."),

    ("When is a debugger better than prints?",
     "When you need to stop and inspect many values without editing the code",
     ["When the bug is a wrong final answer", "When the program reads standard input",
      "When the program never compiles"],
     "A breakpoint inspects without touching the program; prints need an edit and a rerun."),

    ("What is the rubber duck technique?",
     "Explaining the code out loud, line by line, to an inanimate listener",
     ["Deleting code until the program is small enough to read",
      "Asking a colleague to fix the bug", "Running the program with different inputs"],
     "Explaining forces the assumptions into words, and the contradiction becomes audible."),

    ("What is bisection when debugging?",
     "Cutting the program or the input in half to find the half that fails",
     ["Running the program twice and comparing outputs", "Sorting the test cases by size",
      "Deleting every comment and blank line"],
     "Each half-step discards half of the remaining suspects."),

    ("A program works for small inputs and fails for large ones. What is the first suspect?",
     "Assumptions about size: fixed buffers, overflow, or quadratic loops",
     ["The input parser, which is wrong for every size", "The output format, which the judge rejects",
      "The compiler, which optimises large runs differently"],
     "Behaviour that changes with scale points at limits, not at logic."),

    ("What does it mean to check your assumptions?",
     "Verify the values you believed were true, with a printout or a test",
     ["Read the documentation again", "Rename the variables to clearer names",
      "Add comments to the suspicious lines"],
     "Most defects live in a belief nobody tested: the input arrives, the list is not empty."),

    ("What is a minimal failing example?",
     "The smallest input that still produces the wrong output",
     ["The first input that ever failed", "An input copied from the statement",
      "The largest input the program accepts"],
     "Smaller is better: fewer values to trace and a faster rerun."),

    ("Why does a defect often appear far from its cause?",
     "The wrong value travels through calls until something finally breaks",
     ["Functions run in a random order", "The compiler moves code between functions",
      "Printing changes where errors appear"],
     "The stack trace is long because the journey of the bad value was long."),

    ("What should you do when a fix makes the failure smaller but not gone?",
     "Treat it as progress and isolate what remains",
     ["Revert the change, since it did not help", "Change something else at random",
      "Declare the program fixed"],
     "A smaller failure is a narrower failure; keep narrowing."),

    ("What is the role of a unit test as documentation?",
     "It shows, in runnable form, how the code is meant to be used",
     ["It replaces the need for comments entirely", "It explains the algorithm to the compiler",
      "It records the author and the date"],
     "A test is an example that cannot go stale silently: it fails when the code drifts."),

    ("What does a red test mean in the red-green cycle?",
     "A test written first that fails because the feature does not exist yet",
     ["A test that fails because of a syntax error", "A test that fails only on the judge machine",
      "A test that was disabled deliberately"],
     "Red proves the test can fail; green proves the code satisfies it."),

    ("Why write the failing test before the fix, when a bug is reported?",
     "The failing test proves you understood the report",
     ["It is faster than reading the code", "The test runner rejects fixes without tests",
      "The judge requires a test first"],
     "A test that fails for the reported reason captures the defect exactly."),

    ("What is flakiness in a test?",
     "The same code and input sometimes pass and sometimes fail",
     ["A test that always fails immediately", "A test that runs longer each time",
      "A test with a very long name"],
     "Flaky tests usually touch time, order, or randomness; a deterministic test does not."),

    ("What is the final step of the debugging method, after confirm?",
     "Make the regression test permanent and rerun everything",
     ["Delete the prints and close the file", "Rewrite the fixed function more cleanly",
      "Move on to the next defect at once"],
     "The lesson is kept by the test; without it the same defect can walk back in."),
]

LEVEL = {
    "key": "debug",
    "title": "Debugging & Tests",
    "description": (
        "More time goes into fixing code than writing it. This level teaches the "
        "method - reproduce, isolate, hypothesise, confirm - and the tests that "
        "keep a fix in place. Every problem is a defect to find: the starter "
        "compiles and runs, but it is wrong."
    ),
}