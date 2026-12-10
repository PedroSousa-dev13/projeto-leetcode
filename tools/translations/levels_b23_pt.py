"""Traducoes do nivel 23 (depuracao e testes) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 23: meta ----
    "Debugging & Tests": "Depuração e Testes",
    "More time goes into fixing code than writing it. This level teaches the method - reproduce, isolate, hypothesise, confirm - and the tests that keep a fix in place. Every problem is a defect to find: the starter compiles and runs, but it is wrong.":
        "Passa-se mais tempo a corrigir código do que a escrevê-lo. Este nível ensina o método — reproduzir, isolar, formular hipótese, confirmar — e os testes que mantêm a correção no lugar. Cada problema é um defeito para encontrar: o código inicial compila e corre, mas está errado.",
    "This loop should print every number from 1 to n, inclusive, but the last value never appears. Find the defect and repair it without changing what the loop prints.":
        "Este ciclo devia imprimir todos os números de 1 a n, inclusive, mas o último valor nunca aparece. Encontra o defeito e corrige-o sem mudar o que o ciclo imprime.",
    "Look closely at where the range or the loop condition ends.":
        "Olha com atenção para onde acaba o intervalo ou a condição do ciclo.",
    "An inclusive bound needs <= or ..=; the exclusive form stops one value early.":
        "Um limite inclusivo precisa de <= ou ..=; a forma exclusiva pára um valor antes.",
    "The labels are swapped: even numbers are reported as odd and the other way round. Repair the condition so every number gets its true label.":
        "Os rótulos estão trocados: os números pares são dados como ímpares e vice-versa. Corrige a condição para cada número receber o rótulo verdadeiro.",
    "What does the remainder of an even number equal?":
        "A quanto é igual o resto de um número par?",
    "Check which comparison the Even branch uses.":
        "Verifica que comparação usa o ramo dos pares.",
    "The program reports 0 whenever every number on the line is negative. Repair the accumulator so it starts below every possible input.":
        "O programa indica 0 sempre que todos os números da linha são negativos. Corrige o acumulador para começar abaixo de qualquer entrada possível.",
    "The countdown should print n down to 1, inclusive, but it starts at n - 1. Find the defect and repair the range.":
        "A contagem decrescente devia imprimir de n até 1, inclusive, mas começa em n - 1. Encontra o defeito e corrige o intervalo.",
    "Rust ranges are half-open at the top unless they carry the =":
        "Os intervalos de Rust são semiabertos no topo, a não ser que levem o =",
    "The total is always one more than the correct answer. Find where the extra one enters.":
        "O total é sempre um a mais do que a resposta correta. Encontra por onde entra o um a mais.",
    "Print the total before the loop and after it.":
        "Imprime o total antes do ciclo e depois dele.",
    "Check the initial value of the accumulator.":
        "Verifica o valor inicial do acumulador.",

    # ---- conceitos ----
    "What is the first step when a program gives the wrong answer?":
        "Qual é o primeiro passo quando um programa dá a resposta errada?",
    "Reproduce the failure with the smallest input that still fails":
        "Reproduzir a falha com a menor entrada que ainda falha",
    "Rewrite the program from scratch": "Reescrever o programa de raiz",
    "Change code at random until the output looks right":
        "Mudar código ao acaso até a saída parecer certa",
    "Ask someone else to run the program for you":
        "Pedir a outra pessoa para correr o programa",
    "A small failing input makes the defect visible and keeps every later step cheap.":
        "Uma entrada pequena que falha torna o defeito visível e mantém todos os passos seguintes baratos.",
    "What does it mean to isolate a defect?":
        "O que significa isolar um defeito?",
    "Delete the parts of the program that look suspicious":
        "Apagar as partes do programa que parecem suspeitas",
    "Narrow down the part of the program where the wrong value appears":
        "Reduzir a parte do programa onde o valor errado aparece",
    "Run the program on a bigger input to see the pattern":
        "Correr o programa com uma entrada maior para ver o padrão",
    "Move the suspicious code to another file":
        "Mover o código suspeito para outro ficheiro",
    "Isolating turns a whole program into a few lines worth reading closely.":
        "Isolar transforma um programa inteiro em poucas linhas que vale a pena ler com atenção.",
    "What is a hypothesis in debugging?":
        "O que é uma hipótese na depuração?",
    "A guess with no way to check it": "Um palpite sem forma de o verificar",
    "The first error message the program prints": "A primeira mensagem de erro que o programa imprime",
    "A named suspect: the specific line or assumption believed to be wrong":
        "Um suspeito com nome: a linha ou suposição concreta que se acredita estar errada",
    "A rewritten version of the program": "Uma versão reescrita do programa",
    "A hypothesis can be tested; a vague feeling cannot.":
        "Uma hipótese pode ser testada; uma sensação vaga não.",
    "What confirms a hypothesis about a defect?":
        "O que confirma uma hipótese sobre um defeito?",
    "The program compiles without warnings": "O programa compila sem avisos",
    "The output changed after any edit": "A saída mudou depois de qualquer edição",
    "A colleague agrees the code reads well": "Um colega concorda que o código se lê bem",
    "A printout or a test that shows the suspect value is indeed wrong":
        "Uma impressão ou um teste que mostra que o valor suspeito está mesmo errado",
    "Confirmation means seeing the wrong value, not just any change in behaviour.":
        "Confirmar significa ver o valor errado, não apenas uma mudança qualquer de comportamento.",
    "Why fix one defect at a time?": "Porque corrigir um defeito de cada vez?",
    "Two changes at once hide which one actually fixed the failure":
        "Duas mudanças ao mesmo tempo escondem qual delas corrigiu a falha",
    "The compiler only accepts one edit per run": "O compilador só aceita uma edição por execução",
    "Fixes interfere with each other in memory": "As correções interferem entre si na memória",
    "It is faster to edit many lines at once": "É mais rápido editar muitas linhas de uma vez",
    "If everything changes together, a new failure has no obvious cause.":
        "Se tudo muda ao mesmo tempo, uma nova falha não tem causa óbvia.",
    "After a fix passes, what should you check before moving on?":
        "Depois de uma correção passar, o que deves verificar antes de seguir?",
    "That the program is shorter than before": "Que o programa é mais curto do que antes",
    "That the cases which already passed still pass": "Que os casos que já passavam continuam a passar",
    "That the fix works on inputs it never saw": "Que a correção funciona em entradas que nunca viu",
    "That the comments describe the change": "Que os comentários descrevem a mudança",
    "A fix that breaks a working case has moved the defect, not removed it.":
        "Uma correção que quebra um caso que funcionava mudou o defeito de sítio, não o removeu.",
    "What is a regression?": "O que é uma regressão?",
    "A case that fails for the first time": "Um caso que falha pela primeira vez",
    "A case with unusually large input": "Um caso com entrada invulgarmente grande",
    "A case that used to pass and fails after a change":
        "Um caso que passava e falha depois de uma mudança",
    "A test that runs slower than expected": "Um teste que corre mais devagar do que o esperado",
    "Regression means going backwards: the change cost something that already worked.":
        "Regressão significa andar para trás: a mudança custou algo que já funcionava.",
    "Why keep tests for defects you already fixed?":
        "Porque manter testes para defeitos já corrigidos?",
    "They make the program run faster": "Fazem o programa correr mais depressa",
    "They replace the need to read the code": "Substituem a necessidade de ler o código",
    "They are required by the compiler": "São exigidos pelo compilador",
    "They stop the same defect from coming back unnoticed":
        "Impedem o mesmo defeito de voltar sem ser notado",
    "A fixed defect that returns is caught the moment the test runs again.":
        "Um defeito corrigido que volta é apanhado no momento em que o teste corre outra vez.",
    "What does a stack trace show?": "O que mostra uma stack trace?",
    "The chain of calls that led to the failure, innermost first":
        "A cadeia de chamadas que levou à falha, da mais interior para fora",
    "Every line the program executed, in order": "Todas as linhas que o programa executou, por ordem",
    "The values of all variables at the end": "Os valores de todas as variáveis no fim",
    "Reading it bottom-up tells the story; the top frame is where it broke.":
        "Ler de baixo para cima conta a história; o frame do topo é onde rebentou.",
    "Which frame of a stack trace usually names the defect?":
        "Que frame de uma stack trace indica normalmente o defeito?",
    "The bottom frame, where the entry point is": "O frame de baixo, onde está o ponto de entrada",
    "The topmost frame in your own code": "O frame mais alto no teu próprio código",
    "Any frame coming from a library": "Qualquer frame vindo de uma biblioteca",
    "The frame with the largest line number": "O frame com o maior número de linha",
    "The topmost frame is the deepest point reached; the defect sits at the boundary with the libraries.":
        "O frame do topo é o ponto mais fundo alcançado; o defeito está na fronteira com as bibliotecas.",
    "What is an assertion in a test?": "O que é uma asserção num teste?",
    "A message printed when the test passes": "Uma mensagem impressa quando o teste passa",
    "A comment describing the expected value": "Um comentário que descreve o valor esperado",
    "A statement that must hold, or the test fails":
        "Uma afirmação que tem de ser verdadeira, senão o teste falha",
    "A variable that holds the test input": "Uma variável que guarda a entrada do teste",
    "The assertion is the test: everything around it is arrangement.":
        "A asserção é o teste: tudo à volta é preparação.",
    "What does arrange, act, assert describe?":
        "O que descreve preparar, agir, verificar?",
    "Write the code, compile it, ship it": "Escrever o código, compilá-lo, entregá-lo",
    "Read the input, print it, exit": "Ler a entrada, imprimi-la, sair",
    "Plan the work, code the work, review the work": "Planear o trabalho, codificá-lo, revê-lo",
    "Set up the input, run the code, check the result":
        "Preparar a entrada, correr o código, verificar o resultado",
    "The three phases keep a test short and readable from top to bottom.":
        "As três fases mantêm um teste curto e legível de cima para baixo.",
    "What makes a good unit test?": "O que faz um bom teste unitário?",
    "It checks one behaviour and fails for one reason":
        "Verifica um só comportamento e falha por uma só razão",
    "It runs every function in the program": "Corre todas as funções do programa",
    "It uses the largest input available": "Usa a maior entrada disponível",
    "It depends on the order the tests run in": "Depende da ordem em que os testes correm",
    "A test that checks one thing points straight at the defect when it fails.":
        "Um teste que verifica uma só coisa aponta diretamente para o defeito quando falha.",
    "What does a failing test tell you before you read any code?":
        "O que te diz um teste que falha antes de leres código?",
    "The program will crash for the user": "O programa vai rebentar para o utilizador",
    "Something that used to work changed, or a new case is wrong":
        "Algo que funcionava mudou, ou um caso novo está errado",
    "The compiler rejected the build": "O compilador rejeitou a compilação",
    "The test itself is outdated": "O próprio teste está desatualizado",
    "The failure is a fact about behaviour; the cause still has to be found.":
        "A falha é um facto sobre o comportamento; a causa ainda tem de ser encontrada.",
    "Why test boundary values like 0, 1 and the last element?":
        "Porque testar valores limite como 0, 1 e o último elemento?",
    "They are the easiest values to type": "São os valores mais fáceis de escrever",
    "The judge only uses boundaries": "O juiz só usa limites",
    "Defects cluster where a range or a loop turns a corner":
        "Os defeitos juntam-se onde um intervalo ou um ciclo faz uma curva",
    "Boundary values run faster than other values": "Os valores limite correm mais depressa do que os outros",
    "Off-by-one and empty-range defects live exactly at those corners.":
        "Os defeitos de erro de um e de intervalo vazio vivem exatamente nessas curvas.",
    "What is the empty input case?": "O que é o caso de entrada vazia?",
    "An input made only of zeroes": "Uma entrada feita só de zeros",
    "An input with a single item": "Uma entrada com um só item",
    "An input that ends without a newline": "Uma entrada que acaba sem mudança de linha",
    "The input with no items, where a loop body never runs":
        "A entrada sem itens, em que o corpo de um ciclo nunca corre",
    "Code that assumes one item often breaks precisely when there are none.":
        "O código que assume um item quebra muitas vezes precisamente quando não há nenhum.",
    "What does print debugging add that reading the code does not?":
        "O que acrescenta a depuração com impressões que ler o código não acrescenta?",
    "The actual values at a chosen moment of the run":
        "Os valores reais num momento escolhido da execução",
    "A permanent record of every failure": "Um registo permanente de todas as falhas",
    "A guarantee the bug is in that function": "A garantia de que o bug está naquela função",
    "The correct answer for the failing input": "A resposta correta para a entrada que falha",
    "Reading shows what should happen; printing shows what does happen.":
        "Ler mostra o que devia acontecer; imprimir mostra o que acontece.",
    "When is a debugger better than prints?":
        "Quando é um depurador melhor do que impressões?",
    "When the bug is a wrong final answer": "Quando o bug é uma resposta final errada",
    "When you need to stop and inspect many values without editing the code":
        "Quando precisas de parar e inspecionar muitos valores sem editar o código",
    "When the program reads standard input": "Quando o programa lê a entrada padrão",
    "When the program never compiles": "Quando o programa nunca compila",
    "A breakpoint inspects without touching the program; prints need an edit and a rerun.":
        "Um ponto de paragem inspeciona sem tocar no programa; as impressões precisam de edição e nova execução.",
    "What is the rubber duck technique?": "O que é a técnica do pato de borracha?",
    "Deleting code until the program is small enough to read":
        "Apagar código até o programa ser pequeno o suficiente para ler",
    "Asking a colleague to fix the bug": "Pedir a um colega para corrigir o bug",
    "Explaining the code out loud, line by line, to an inanimate listener":
        "Explicar o código em voz alta, linha a linha, a um ouvinte inanimado",
    "Running the program with different inputs": "Correr o programa com entradas diferentes",
    "Explaining forces the assumptions into words, and the contradiction becomes audible.":
        "Explicar obriga as suposições a passar a palavras, e a contradição fica audível.",
    "What is bisection when debugging?": "O que é bisseção na depuração?",
    "Running the program twice and comparing outputs": "Correr o programa duas vezes e comparar saídas",
    "Sorting the test cases by size": "Ordenar os casos de teste por tamanho",
    "Deleting every comment and blank line": "Apagar todos os comentários e linhas em branco",
    "Cutting the program or the input in half to find the half that fails":
        "Cortar o programa ou a entrada a meio para encontrar a metade que falha",
    "Each half-step discards half of the remaining suspects.":
        "Cada meio passo descarta metade dos suspeitos restantes.",
    "A program works for small inputs and fails for large ones. What is the first suspect?":
        "Um programa funciona com entradas pequenas e falha com grandes. Qual é o primeiro suspeito?",
    "Assumptions about size: fixed buffers, overflow, or quadratic loops":
        "Suposições sobre o tamanho: buffers fixos, transbordo ou ciclos quadráticos",
    "The input parser, which is wrong for every size":
        "O conversor de entrada, que está errado para todos os tamanhos",
    "The output format, which the judge rejects": "O formato de saída, que o juiz rejeita",
    "The compiler, which optimises large runs differently":
        "O compilador, que otimiza execuções grandes de forma diferente",
    "Behaviour that changes with scale points at limits, not at logic.":
        "O comportamento que muda com a escala aponta para limites, não para a lógica.",
    "What does it mean to check your assumptions?":
        "O que significa verificar as tuas suposições?",
    "Read the documentation again": "Ler a documentação outra vez",
    "Verify the values you believed were true, with a printout or a test":
        "Verificar os valores que acreditavas serem verdadeiros, com uma impressão ou um teste",
    "Rename the variables to clearer names": "Mudar os nomes das variáveis para nomes mais claros",
    "Add comments to the suspicious lines": "Acrescentar comentários às linhas suspeitas",
    "Most defects live in a belief nobody tested: the input arrives, the list is not empty.":
        "A maioria dos defeitos vive numa crença que ninguém testou: a entrada chega, a lista não está vazia.",
    "What is a minimal failing example?":
        "O que é um exemplo mínimo que falha?",
    "The first input that ever failed": "A primeira entrada que alguma vez falhou",
    "An input copied from the statement": "Uma entrada copiada do enunciado",
    "The smallest input that still produces the wrong output":
        "A menor entrada que ainda produz a saída errada",
    "The largest input the program accepts": "A maior entrada que o programa aceita",
    "Smaller is better: fewer values to trace and a faster rerun.":
        "Menor é melhor: menos valores para seguir e uma nova execução mais rápida.",
    "Why does a defect often appear far from its cause?":
        "Porque é que um defeito aparece muitas vezes longe da sua causa?",
    "Functions run in a random order": "As funções correm por ordem aleatória",
    "The compiler moves code between functions": "O compilador move código entre funções",
    "Printing changes where errors appear": "Imprimir muda onde os erros aparecem",
    "The wrong value travels through calls until something finally breaks":
        "O valor errado viaja pelas chamadas até algo rebentar",
    "The stack trace is long because the journey of the bad value was long.":
        "A stack trace é longa porque a viagem do valor errado foi longa.",
    "What should you do when a fix makes the failure smaller but not gone?":
        "O que deves fazer quando uma correção torna a falha menor mas não a elimina?",
    "Treat it as progress and isolate what remains":
        "Tratá-la como progresso e isolar o que resta",
    "Revert the change, since it did not help": "Reverter a mudança, porque não ajudou",
    "Change something else at random": "Mudar outra coisa ao acaso",
    "Declare the program fixed": "Declarar o programa corrigido",
    "A smaller failure is a narrower failure; keep narrowing.":
        "Uma falha menor é uma falha mais estreita; continua a estreitar.",
    "What is the role of a unit test as documentation?":
        "Qual é o papel de um teste unitário como documentação?",
    "It replaces the need for comments entirely": "Substitui por completo a necessidade de comentários",
    "It shows, in runnable form, how the code is meant to be used":
        "Mostra, de forma executável, como o código deve ser usado",
    "It explains the algorithm to the compiler": "Explica o algoritmo ao compilador",
    "It records the author and the date": "Regista o autor e a data",
    "A test is an example that cannot go stale silently: it fails when the code drifts.":
        "Um teste é um exemplo que não fica desatualizado em silêncio: falha quando o código se afasta.",
    "What does a red test mean in the red-green cycle?":
        "O que significa um teste vermelho no ciclo vermelho-verde?",
    "A test that fails because of a syntax error": "Um teste que falha por um erro de sintaxe",
    "A test that fails only on the judge machine": "Um teste que falha só na máquina do juiz",
    "A test written first that fails because the feature does not exist yet":
        "Um teste escrito primeiro que falha porque a funcionalidade ainda não existe",
    "A test that was disabled deliberately": "Um teste desativado de propósito",
    "Red proves the test can fail; green proves the code satisfies it.":
        "O vermelho prova que o teste pode falhar; o verde prova que o código o satisfaz.",
    "Why write the failing test before the fix, when a bug is reported?":
        "Porque escrever o teste que falha antes da correção, quando um bug é reportado?",
    "It is faster than reading the code": "É mais rápido do que ler o código",
    "The test runner rejects fixes without tests": "O executor de testes rejeita correções sem testes",
    "The judge requires a test first": "O juiz exige um teste primeiro",
    "The failing test proves you understood the report":
        "O teste que falha prova que entendeste o relatório",
    "A test that fails for the reported reason captures the defect exactly.":
        "Um teste que falha pela razão reportada captura o defeito exatamente.",
    "What is flakiness in a test?": "O que é instabilidade num teste?",
    "The same code and input sometimes pass and sometimes fail":
        "O mesmo código e a mesma entrada às vezes passam e às vezes falham",
    "A test that always fails immediately": "Um teste que falha sempre de imediato",
    "A test that runs longer each time": "Um teste que demora mais de cada vez",
    "A test with a very long name": "Um teste com um nome muito longo",
    "Flaky tests usually touch time, order, or randomness; a deterministic test does not.":
        "Os testes instáveis mexem normalmente com tempo, ordem ou aleatoriedade; um teste determinístico não.",
    "What is the final step of the debugging method, after confirm?":
        "Qual é o último passo do método de depuração, depois de confirmar?",
    "Delete the prints and close the file": "Apagar as impressões e fechar o ficheiro",
    "Make the regression test permanent and rerun everything":
        "Tornar o teste de regressão permanente e correr tudo outra vez",
    "Rewrite the fixed function more cleanly": "Reescrever a função corrigida de forma mais limpa",
    "Move on to the next defect at once": "Passar já para o defeito seguinte",
    "The lesson is kept by the test; without it the same defect can walk back in.":
        "É o teste que guarda a lição; sem ele o mesmo defeito pode voltar a entrar.",
}
