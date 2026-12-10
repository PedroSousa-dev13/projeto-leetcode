"""Traducoes do track de PHP no nivel 9 (recursao)."""

STRINGS = {
    "Which Java exception comes from nums[10] on a 3-element array?":
        "Que exceção de Java vem de nums[10] num array de 3 elementos?",
    "Java calls it ArrayIndexOutOfBoundsException; the C# name for the same mistake is IndexOutOfRangeException.":
        "O Java chama-lhe ArrayIndexOutOfBoundsException; o nome em C# para o mesmo erro é IndexOutOfRangeException.",
    "What does every recursive function need to stop?":
        "De que precisa cada função recursiva para parar?",
    "The base case is the input that returns without calling the function again.":
        "O caso base é a entrada que retorna sem chamar a função outra vez.",
    "What happens without a base case?": "O que acontece sem caso base?",
    "The calls pile up until PHP runs out of memory or time":
        "As chamadas acumulam-se até o PHP ficar sem memória ou tempo",
    "It stops after 100 calls": "Para depois de 100 chamadas",
    "It skips the body": "Salta o corpo",
    "Nothing ends the chain, so PHP stops the script with an error.":
        "Nada termina a cadeia, por isso o PHP para o script com um erro.",
    "4 times 3 times 2 times 1 gives 24.": "4 vezes 3 vezes 2 vezes 1 dá 24.",
    "What does fact(0) return with that function?":
        "O que devolve fact(0) com essa função?",
    "Zero hits the base case, so the answer is 1.":
        "O zero chega ao caso base, por isso a resposta é 1.",
    "The list of calls still waiting to return":
        "A lista de chamadas ainda à espera de retornar",
    "The list of variables": "A lista de variáveis",
    "Every call waits on the stack until the call it made returns.":
        "Cada chamada espera na pilha até a chamada que fez retornar.",
    "Which part of a recursive function makes the problem smaller?":
        "Que parte de uma função recursiva torna o problema menor?",
    "The recursive call with a smaller argument":
        "A chamada recursiva com um argumento menor",
    "Each call must move closer to the base case, or it never ends.":
        "Cada chamada tem de se aproximar do caso base, senão nunca termina.",
    "3 plus 2 plus 1 plus 0 gives 6.": "3 mais 2 mais 1 mais 0 dá 6.",
    "Why is the base case checked first?": "Porque se verifica o caso base primeiro?",
    "To print the answer": "Para imprimir a resposta",
    "To change the argument": "Para mudar o argumento",
    "So the function stops before it calls itself again":
        "Para a função parar antes de se chamar outra vez",
    "The check ends the chain of calls as soon as the smallest input arrives.":
        "A verificação termina a cadeia de chamadas logo que chega a menor entrada.",
    "The sequence is 0, 1, 1, 2, 3, 5, 8, so step six gives 8.":
        "A sequência é 0, 1, 1, 2, 3, 5, 8, por isso o passo seis dá 8.",
    "How many base cases does this Fibonacci need?":
        "Quantos casos base precisa este Fibonacci?",
    "Two, for 0 and 1": "Dois, para 0 e 1",
    "fib(0) and fib(1) are given, and every other value is built from them.":
        "fib(0) e fib(1) são dados, e todos os outros valores são construídos a partir deles.",
    "What is a recursive case?": "O que é um caso recursivo?",
    "The step that calls the function with a smaller input":
        "O passo que chama a função com uma entrada menor",
    "The recursive case describes the answer using a smaller copy of the same problem.":
        "O caso recursivo descreve a resposta usando uma cópia menor do mesmo problema.",
    "What does deep recursion risk in PHP?": "Que risco corre a recursão profunda em PHP?",
    "A wrong answer with no error": "Uma resposta errada sem erro",
    "A stack overflow or a memory limit": "Um estouro da pilha ou um limite de memória",
    "Each waiting call takes memory, so very deep chains fail.":
        "Cada chamada à espera ocupa memória, por isso cadeias muito profundas falham.",
    "Which input is the safest base case for a sum from 1 to n?":
        "Que entrada é o caso base mais seguro para uma soma de 1 a n?",
    "n = -5 only": "Só n = -5",
    "Zero is the smallest valid input and has a known answer.":
        "O zero é a menor entrada válida e tem resposta conhecida.",
    "The echo comes before the call, so the numbers fall from 3 to 1.":
        "O echo vem antes da chamada, por isso os números caem de 3 até 1.",
    "What does the same function print if echo comes after the call?":
        "O que imprime a mesma função se o echo vier depois da chamada?",
    "The calls go down first, so the printing happens on the way back up.":
        "As chamadas descem primeiro, por isso a impressão acontece na subida.",
    "No, a loop is often faster and uses less memory":
        "Não, um ciclo é muitas vezes mais rápido e usa menos memória",
    "Recursion trades memory for simpler code.":
        "A recursão troca memória por código mais simples.",
    "Two multiplied five times gives 32.": "Dois multiplicado cinco vezes dá 32.",
    "What stops the calls in power(2, 5)?":
        "O que para as chamadas em power(2, 5)?",
    "The call with exponent 5": "A chamada com expoente 5",
    "The call with exponent 0": "A chamada com expoente 0",
    "Each call lowers the exponent by one until it reaches the base case.":
        "Cada chamada baixa o expoente em um até chegar ao caso base.",
    "A function with no return": "Uma função sem return",
    "A function with two names": "Uma função com dois nomes",
    "A loop written as a string": "Um ciclo escrito como texto",
    "The call inside the body repeats the same work on a smaller input.":
        "A chamada dentro do corpo repete o mesmo trabalho numa entrada menor.",
    "Which mistake makes a recursive function run forever?":
        "Que erro faz uma função recursiva correr para sempre?",
    "The base case returns a value": "O caso base devolve um valor",
    "The function has two parameters": "A função tem dois parâmetros",
    "The return uses a variable": "O return usa uma variável",
    "The argument does not get smaller": "O argumento não fica menor",
    "If the input never reaches the base case, the calls never stop.":
        "Se a entrada nunca chega ao caso base, as chamadas nunca param.",
    "fact(1) is 1 and fact(2) is 2, so the sum is 3.":
        "fact(1) é 1 e fact(2) é 2, por isso a soma é 3.",
    "What is a tree of recursive calls?":
        "O que é uma árvore de chamadas recursivas?",
    "The calls the function makes, drawn as branches":
        "As chamadas que a função faz, desenhadas como ramos",
    "Fibonacci draws two branches per call, which explains why it slows down.":
        "O Fibonacci desenha dois ramos por chamada, o que explica porque abranda.",
    "Why is plain recursive Fibonacci slow for big n?":
        "Porque é lento o Fibonacci recursivo simples para n grande?",
    "It uses no variables": "Não usa variáveis",
    "It cannot be called twice": "Não pode ser chamado duas vezes",
    "It repeats the same work many times": "Repete o mesmo trabalho muitas vezes",
    "It prints too much": "Imprime demasiado",
    "fib(n-2) is computed again inside fib(n-1), and the repeats grow fast.":
        "fib(n-2) é calculado outra vez dentro de fib(n-1), e as repetições crescem depressa.",
    "What helps a slow recursive function that repeats work?":
        "O que ajuda uma função recursiva lenta que repete trabalho?",
    "Add more echo calls": "Acrescentar mais chamadas ao echo",
    "Remove the base case": "Remover o caso base",
    "Use a longer name": "Usar um nome mais comprido",
    "Remember the answers already computed": "Guardar as respostas já calculadas",
    "A cache, or memo, gives each answer once and reads it later.":
        "Uma cache, ou memo, dá cada resposta uma vez e lê-a depois.",
    "What does return inside the base case do?":
        "O que faz o return dentro do caso base?",
    "Ends that call and hands back a value": "Termina essa chamada e devolve um valor",
    "Ends the whole program": "Termina o programa todo",
    "Calls the function again": "Chama a função outra vez",
    "The waiting caller receives the value and continues its own step.":
        "Quem espera recebe o valor e continua o seu próprio passo.",
    "Zero is the base case, so it returns 0 at once.":
        "O zero é o caso base, por isso devolve 0 de imediato.",
    "Which problem is a natural fit for recursion?":
        "Que problema serve naturalmente para recursão?",
    "Printing a fixed text": "Imprimir um texto fixo",
    "Walking a nested structure": "Percorrer uma estrutura aninhada",
    "A nested structure has the same shape inside, so the function can call itself on each part.":
        "Uma estrutura aninhada tem a mesma forma lá dentro, por isso a função pode chamar-se em cada parte.",
    "What does each waiting call keep?":
        "O que guarda cada chamada à espera?",
    "The base case only": "Só o caso base",
    "Its own parameters and place to return to":
        "Os seus próprios parâmetros e o sítio para onde voltar",
    "Each frame holds its own values, which is why recursion works on smaller copies.":
        "Cada quadro tem os seus valores, e é por isso que a recursão trabalha em cópias menores.",
    "The function strips one digit per call: 482, 48, 4, so three calls.":
        "A função tira um dígito por chamada: 482, 48, 4, por isso três chamadas.",
    "When should you pick a loop instead?":
        "Quando escolher um ciclo em vez disso?",
    "When the work is a simple repeat with no smaller copy":
        "Quando o trabalho é uma repetição simples sem cópia menor",
    "Only with two base cases": "Só com dois casos base",
    "A loop is shorter and cheaper when there is no nested structure to follow.":
        "Um ciclo é mais curto e mais barato quando não há estrutura aninhada a seguir.",
}
