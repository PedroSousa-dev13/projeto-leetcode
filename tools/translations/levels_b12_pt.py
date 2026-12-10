"""Traducoes do nivel 12 (erros e excecoes) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 12: meta ----
    "Errors & Exceptions": "Erros e Exceções",
    "Handle failure properly: exceptions, try/catch/finally, throwing your own and knowing when not to catch.":
        "Trata as falhas como deve ser: exceções, try/catch/finally, lançar as tuas e saber quando não apanhar.",
    "Safe Divide": "Divisão Segura",
    "Read two integers. Print their integer division, or error if the second is zero.":
        "Lê dois inteiros. Imprime a divisão inteira, ou error se o segundo for zero.",
    "Check the divisor or catch the exception.":
        "Verifica o divisor ou apanha a exceção.",
    "C++ needs an explicit check: integer division by zero is undefined behaviour.":
        "O C++ precisa de uma verificação explícita: a divisão inteira por zero é comportamento indefinido.",
    "Parse Number": "Converter Número",
    "Read one line. Print it as an integer, or invalid if it is not a whole number.":
        "Lê uma linha. Imprime-a como inteiro, ou invalid se não for um número inteiro.",
    "Parsing throws on bad text.": "A conversão lança exceção em texto inválido.",
    "There is often a Try variant that returns a flag instead.":
        "Muitas vezes há uma variante Try que devolve um indicador em vez disso.",
    "Safe Index": "Índice Seguro",
    "Read a line of integers and then an index. Print the element at that index, or out of range.":
        "Lê uma linha de inteiros e depois um índice. Imprime o elemento nesse índice, ou out of range.",
    "A negative or too-large index is invalid.":
        "Um índice negativo ou demasiado grande é inválido.",
    "Prefer checking the bounds to catching the exception.":
        "Prefere verificar os limites a apanhar a exceção.",

    # ---- conceitos ----
    "What is an exception?": "O que é uma exceção?",
    "An object describing an error that interrupts normal flow":
        "Um objeto que descreve um erro e interrompe o fluxo normal",
    "A comment about an error": "Um comentário sobre um erro",
    "It is thrown and can be caught.": "É lançada e pode ser apanhada.",
    "What does a try block do?": "O que faz um bloco try?",
    "Ignores errors": "Ignora os erros",
    "Runs code that may fail, watched by the handlers":
        "Corre código que pode falhar, vigiado pelos tratadores",
    "Defines a function": "Define uma função",
    "Prints the error": "Imprime o erro",
    "try marks the region whose exceptions the handlers below it will catch; finally follows when present.":
        "O try marca a região cujas exceções os tratadores abaixo apanham; o finally vem a seguir, se existir.",
    "What does a catch block do?": "O que faz um bloco catch?",
    "Skips the try": "Salta o try",
    "Handles a matching exception": "Trata uma exceção correspondente",
    "Only matching types are handled.": "Só os tipos que correspondem são tratados.",
    "What does finally guarantee?": "O que garante o finally?",
    "It runs only on success": "Corre só em caso de sucesso",
    "It runs only on error": "Corre só em caso de erro",
    "It is skipped when the try block returns early": "É saltado quando o try retorna cedo",
    "Its code runs whatever happens - even after return":
        "O seu código corre aconteça o que acontecer — mesmo depois de return",
    "finally runs on every path out - success, exception and even return - which is what makes it the place for cleanup.":
        "O finally corre em todos os caminhos de saída — sucesso, exceção e até return — e é isso que o torna o sítio da limpeza.",
    "What does throw do?": "O que faz o throw?",
    "Raises an exception up the call stack":
        "Sobe uma exceção pela pilha de chamadas",
    "Catches one": "Apanha uma",
    "Prints one": "Imprime uma",
    "Logs one": "Regista uma",
    "The nearest matching catch handles it.":
        "O catch mais próximo que corresponda trata-a.",
    "What happens when no catch matches an exception?":
        "O que acontece quando nenhum catch corresponde à exceção?",
    "It is ignored": "É ignorada",
    "It propagates up; uncaught, it terminates the program":
        "Propaga-se para cima; sem ser apanhada, termina o programa",
    "It restarts the try block": "Reinicia o bloco try",
    "It becomes a warning": "Torna-se um aviso",
    "The runtime prints the stack trace.": "O runtime imprime a stack trace.",
    "Should you catch every exception?": "Deves apanhar todas as exceções?",
    "Yes, with a bare catch": "Sim, com um catch vazio",
    "No - only what you can actually handle":
        "Não — só aquilo que consegues mesmo tratar",
    "Catch only what you can actually handle: a wider catch hides the bug you wanted to see.":
        "Apanha só o que consegues tratar: um catch mais largo esconde o bug que querias ver.",
    "What is a stack trace?": "O que é uma stack trace?",
    "A list of errors": "Uma lista de erros",
    "The memory layout": "A disposição da memória",
    "The exception message": "A mensagem da exceção",
    "The chain of calls that led to the exception":
        "A cadeia de chamadas que levou à exceção",
    "It is the map for debugging.": "É o mapa para depurar.",
    "Does catching a base exception type catch derived ones?":
        "Apanhar um tipo base de exceção apanha os derivados?",
    "Yes - a handler for a base type matches subclasses":
        "Sim — um tratador de um tipo base corresponde às subclasses",
    "No, exact type only": "Não, só o tipo exato",
    "Only with rethrow": "Só com relançamento",
    "A handler for a base type also matches its subclasses, so catching the base catches them all.":
        "Um tratador de um tipo base também corresponde às suas subclasses, por isso apanhar a base apanha todas.",
    "What is a custom exception for?": "Para que serve uma exceção própria?",
    "Making code longer": "Tornar o código mais longo",
    "Representing a domain-specific error type":
        "Representar um tipo de erro específico do domínio",
    "Avoiding try": "Evitar o try",
    "Replacing return values": "Substituir valores de retorno",
    "It carries meaningful names and data.":
        "Traz nomes e dados com significado.",
    "What happens on integer division by zero in C#, Java and Python?":
        "O que acontece na divisão inteira por zero em C#, Java e Python?",
    "It returns infinity": "Devolve infinito",
    "An exception is thrown": "Lança-se uma exceção",
    "It returns NaN": "Devolve NaN",
    "C#, Java and Python throw on integer division by zero; C++ leaves it undefined behaviour instead.":
        "C#, Java e Python lançam exceção na divisão inteira por zero; o C++ deixa-a como comportamento indefinido.",
    "What happens on integer division by zero in C++?":
        "O que acontece na divisão inteira por zero em C++?",
    "std::overflow_error is thrown": "Lança-se std::overflow_error",
    "In C++ integer division by zero is undefined behaviour: nothing is thrown, so you must check the divisor yourself.":
        "Em C++ a divisão inteira por zero é comportamento indefinido: nada é lançado, por isso tens de verificar o divisor.",
    "What is a common exception when parsing text into a number?":
        "Que exceção é comum ao converter texto num número?",
    "A format error (ValueError, FormatException, NumberFormatException...)":
        "Um erro de formato (ValueError, FormatException, NumberFormatException...)",
    "Parsing text that is not a valid number raises a format error such as ValueError, FormatException or NumberFormatException, depending on the language.":
        "Converter texto que não é um número válido lança um erro de formato como ValueError, FormatException ou NumberFormatException, conforme a linguagem.",
    "What does v.at(i) throw when i is past the end?":
        "O que lança v.at(i) quando i passa do fim?",
    "A segmentation fault": "Uma falha de segmentação",
    "Nothing - the behaviour is undefined": "Nada — o comportamento é indefinido",
    "at checks the bound and throws std::out_of_range; operator[] does not check and is undefined behaviour.":
        "O at verifica o limite e lança std::out_of_range; o operador [] não verifica e é comportamento indefinido.",
    "What is often better than exceptions for an expected failure?":
        "O que é muitas vezes melhor do que exceções para uma falha esperada?",
    "Throwing deeper": "Lançar mais fundo",
    "Ignoring it": "Ignorá-la",
    "A return value: bool Try..., nullable, or an error result":
        "Um valor de retorno: bool Try..., anulável, ou um resultado de erro",
    "Catching and swallowing": "Apanhar e engolir",
    "Exceptions are for the exceptional.":
        "As exceções são para o excecional.",
    "What does int.TryParse return in C#?": "O que devolve int.TryParse em C#?",
    "The number or 0": "O número ou 0",
    "A nullable int": "Um int anulável",
    "The text length": "O comprimento do texto",
    "A bool, with the parsed value in an out parameter":
        "Um bool, com o valor convertido num parâmetro out",
    "No exception on bad input: the bool says whether the text parsed, and the parsed value arrives through the out parameter.":
        "Sem exceção em entrada inválida: o bool diz se o texto foi convertido e o valor chega pelo parâmetro out.",
    "Why not use exceptions for normal control flow?":
        "Porque não usar exceções para o fluxo normal?",
    "Throwing is expensive and hides the logic":
        "Lançar é caro e esconde a lógica",
    "They are too fast": "São demasiado rápidas",
    "They cannot be caught": "Não podem ser apanhadas",
    "They break loops": "Partem os ciclos",
    "They are for exceptional situations.": "Servem para situações excecionais.",
    "What happens to finally if try returns?":
        "O que acontece ao finally se o try retorna?",
    "finally is skipped": "O finally é saltado",
    "finally still runs before the method returns":
        "O finally corre na mesma antes de o método retornar",
    "The return is cancelled": "O retorno é cancelado",
    "The value may already be computed, though.":
        "No entanto, o valor pode já estar calculado.",
    "Can you rethrow an exception?": "Podes relançar uma exceção?",
    "No, once caught it is gone": "Não, depois de apanhada já não existe",
    "Yes - throw; keeps the original stack trace":
        "Sim — throw; mantém a stack trace original",
    "Only if you wrap it": "Só se a envolveres",
    "throw ex; resets the trace - avoid it.": "throw ex; reinicia a trace — evita-o.",
    "What usually causes a NullReferenceException?":
        "O que causa normalmente uma NullReferenceException?",
    "Dividing by zero": "Dividir por zero",
    "A bad index": "Um índice inválido",
    "Using a reference that is null as if it were an object":
        "Usar uma referência nula como se fosse um objeto",
    "Check for null (or use ?.).": "Verifica o null (ou usa ?.).",
    "What does catch (...) catch in C++?": "O que apanha catch (...) em C++?",
    "Any exception, without giving access to its object":
        "Qualquer exceção, sem dar acesso ao objeto",
    "Only exceptions derived from std::exception": "Só exceções derivadas de std::exception",
    "It is a placeholder and catches nothing": "É um marcador e não apanha nada",
    "Only exceptions declared with noexcept": "Só exceções declaradas com noexcept",
    "catch (...) is the catch-all: inside it the exception cannot be named, so the block usually ends with a bare throw; to rethrow after handling, use throw;.":
        "catch (...) apanha tudo: dentro dele a exceção não pode ser nomeada, por isso o bloco termina muitas vezes com throw; se quiseres relançar depois de tratar, usa throw;.",
    "What does fail fast mean?": "O que significa falhar depressa?",
    "Catch everything": "Apanhar tudo",
    "Detect and report errors as early as possible":
        "Detetar e comunicar erros o mais cedo possível",
    "Ignore small errors": "Ignorar erros pequenos",
    "Retry forever": "Tentar para sempre",
    "Early failures are easier to debug.": "Falhas cedo são mais fáceis de depurar.",
    "What is an exception filter (e.g. catch (X) when (...))?":
        "O que é um filtro de exceção (por exemplo catch (X) when (...))?",
    "A logging tool": "Uma ferramenta de registo",
    "A type cast": "Um cast de tipo",
    "A condition deciding whether the handler applies": "Uma condição que decide se o tratador se aplica",
    "C# and some others support it.": "O C# e algumas outras linguagens suportam-no.",
    "What should a catch usually do?": "O que deve fazer normalmente um catch?",
    "Print and continue blindly": "Imprimir e continuar às cegas",
    "Ignore the error": "Ignorar o erro",
    "Exit the app": "Sair da aplicação",
    "Handle, retry, wrap with context, or rethrow": "Tratar, repetir, envolver com contexto ou relançar",
    "Recovery or a clear propagation.": "Recuperação ou uma propagação clara.",

    # ---- C++ ----
    "Which C++ exceptions does std::stoi throw?":
        "Que exceções de C++ lança o std::stoi?",
    "std::invalid_argument or std::out_of_range": "std::invalid_argument ou std::out_of_range",
    "std::bad_alloc only": "Só std::bad_alloc",
    "None, it returns 0": "Nenhuma, devolve 0",
    "std::logic_error only": "Só std::logic_error",
    "std::stoi throws std::invalid_argument for bad text and std::out_of_range beyond the int limits.":
        "O std::stoi lança std::invalid_argument em texto inválido e std::out_of_range fora dos limites do int.",
    "Does C++ throw on integer division by zero?":
        "O C++ lança exceção na divisão inteira por zero?",
    "Yes, std::divide_error": "Sim, std::divide_error",
    "No - it is undefined behaviour": "Não — é comportamento indefinido",
    "Yes, int a = 1 / 0 is caught": "Sim, int a = 1 / 0 é apanhado",
    "C++ has no exception here: the standard says the behaviour is undefined, so check the divisor yourself.":
        "O C++ não tem exceção aqui: o standard diz que o comportamento é indefinido, por isso verifica o divisor.",
    "What is the syntax for a handler in C++?":
        "Qual é a sintaxe de um tratador em C++?",
    "try: ... except: ...": "try: ... except: ...",
    "try { } except { }": "try { } except { }",
    "try { ... } catch (const std::exception& e) { ... }": "try { ... } catch (const std::exception& e) { ... }",
    "catch { } try { }": "catch { } try { }",
    "C++ catches by const reference, which avoids slicing the exception object.":
        "O C++ apanha por referência constante, o que evita cortar o objeto da exceção.",
    "Does C++ have a finally block?": "O C++ tem bloco finally?",
    "Yes, as in Java": "Sim, como em Java",
    "Only with exceptions enabled": "Só com exceções ligadas",
    "No - use RAII (destructors) for cleanup": "Não — usa RAII (destrutores) para a limpeza",
    "Destructors run when leaving a scope.": "Os destrutores correm ao sair de um âmbito.",
    "What does throw; with no operand do inside a catch?":
        "O que faz throw; sem operando dentro de um catch?",
    "Rethrows the current exception": "Relança a exceção atual",
    "Throws nothing": "Não lança nada",
    "Throws a new default exception": "Lança uma nova exceção por omissão",
    "Exits the program": "Sai do programa",
    "Keeps the original object and type.": "Mantém o objeto e o tipo originais.",
    "Why catch by const reference?": "Porque apanhar por referência constante?",
    "It avoids slicing and copies": "Evita o corte e as cópias",
    "It is required for int": "É obrigatório para int",
    "It catches only base types": "Só apanha tipos base",
    "catch (Exception e) slices the derived exception.":
        "catch (Exception e) corta a exceção derivada.",

    # ---- C# ----
    "Which exception should a method throw when a required argument is null?":
        "Que exceção deve um método lançar quando um argumento obrigatório é nulo?",
    "A null argument is the caller's mistake, so the documented choice is ArgumentNullException; NullReferenceException shows up later, when the code dereferences the null.":
        "Um argumento nulo é erro de quem chama, por isso a escolha documentada é ArgumentNullException; a NullReferenceException aparece mais tarde, quando o código desreferencia o nulo.",
    "Which class does every .NET exception derive from?":
        "De que classe deriva todas as exceções do .NET?",
    "Every .NET exception derives from System.Exception. ApplicationException was once meant for custom exceptions but adds nothing, so it is no longer recommended.":
        "Todas as exceções do .NET derivam de System.Exception. A ApplicationException serviu para exceções próprias mas não acrescenta nada, por isso já não é recomendada.",
    "Which C# exception comes from dividing an int by zero?":
        "Que exceção de C# vem de dividir um int por zero?",
    "Floating point division gives infinity instead.":
        "A divisão em vírgula flutuante dá infinito.",
    "What does catch (Exception ex) catch?": "O que apanha catch (Exception ex)?",
    "Only nulls": "Só nulos",
    "Any exception type": "Qualquer tipo de exceção",
    "Only IO errors": "Só erros de I/O",
    "Only exceptions thrown inside the method": "Só exceções lançadas dentro do método",
    "More specific handlers should come first.":
        "Os tratadores mais específicos devem vir primeiro.",
    "What is the difference between throw; and throw ex;?":
        "Qual é a diferença entre throw; e throw ex;?",
    "None": "Nenhuma",
    "throw; is illegal": "throw; é ilegal",
    "throw; keeps the stack trace, throw ex; resets it":
        "throw; mantém a stack trace, throw ex; reinicia-a",
    "throw ex; is faster": "throw ex; é mais rápido",
    "Preserve the original trace when rethrowing.":
        "Preserva a trace original ao relançar.",
    "Which exception does int.Parse(\"abc\") throw?":
        "Que exceção lança int.Parse(\"abc\")?",
    "int.Parse throws FormatException on non-numeric text; TryParse reports the failure with a bool instead.":
        "O int.Parse lança FormatException em texto não numérico; o TryParse indica a falha com um bool.",
    "Which exception does nums[10] throw for a 3-element array?":
        "Que exceção lança nums[10] num array de 3 elementos?",
    "Indexing an array past its end throws IndexOutOfRangeException; List uses ArgumentOutOfRangeException instead.":
        "Indexar um array para lá do fim lança IndexOutOfRangeException; a List usa ArgumentOutOfRangeException.",
    "What does throw new ArgumentException(\"bad\"); do?":
        "O que faz throw new ArgumentException(\"bad\");?",
    "Logs it": "Regista-o",
    "Creates and raises an ArgumentException with a message":
        "Cria e lança uma ArgumentException com uma mensagem",
    "Returns it": "Devolve-a",
    "Catches it": "Apanha-a",
    "You can define your own exception classes too.":
        "Também podes definir as tuas classes de exceção.",

    # ---- Java ----
    "Which exception comes from nums[10] on a 3-element array?":
        "Que exceção vem de nums[10] num array de 3 elementos?",
    "Java calls this mistake ArrayIndexOutOfBoundsException: indexes run from 0 to length - 1.":
        "O Java chama a este erro ArrayIndexOutOfBoundsException: os índices vão de 0 a length - 1.",
    "What is the difference between an Error and an Exception in Java?":
        "Qual é a diferença entre um Error e uma Exception em Java?",
    "Error is usually unrecoverable (e.g. StackOverflowError), Exception is not":
        "O Error é normalmente irrecuperável (por exemplo StackOverflowError); a Exception não é",
    "Errors are checked": "Os Errors são verificados",
    "Exceptions are fatal": "As Exceptions são fatais",
    "Both extend Throwable; Error marks the problems a program should not try to recover from.":
        "Ambos estendem Throwable; o Error marca os problemas de que um programa não deve tentar recuperar.",
    "What is the syntax for a handler in Java?":
        "Qual é a sintaxe de um tratador em Java?",
    "Java catches are typed and braced, and finally closes the construct.":
        "Os catches de Java têm tipo e chavetas, e o finally fecha a construção.",
    "Which Java exception comes from integer division by zero?":
        "Que exceção de Java vem da divisão inteira por zero?",
    "Its message is typically / by zero.": "A mensagem é normalmente / by zero.",
    "Which Java exception does Integer.parseInt(\"abc\") throw?":
        "Que exceção de Java lança Integer.parseInt(\"abc\")?",
    "It is a subclass of IllegalArgumentException.":
        "É uma subclasse de IllegalArgumentException.",
    "What is a checked exception?": "O que é uma exceção verificada?",
    "One the compiler forces you to catch or declare with throws":
        "Uma que o compilador obriga a apanhar ou declarar com throws",
    "One thrown at runtime only": "Uma lançada só em execução",
    "A subclass of Error": "Uma subclasse de Error",
    "An exception in a check block": "Uma exceção num bloco de verificação",
    "IOException is checked, ArithmeticException is not.":
        "A IOException é verificada; a ArithmeticException não.",
    "What does finally do in Java?": "O que faz o finally em Java?",
    "Runs only on success": "Corre só em caso de sucesso",
    "Runs after try/catch whatever the outcome": "Corre depois do try/catch, seja qual for o resultado",
    "Runs only on error": "Corre só em caso de erro",
    "finally runs after try and catch whatever the outcome, which is where cleanup belongs.":
        "O finally corre depois do try e do catch, seja qual for o resultado, e é aí que pertence a limpeza.",

    # ---- Python ----
    "What is the common exception when reading past a list's end?":
        "Que exceção é comum ao ler para lá do fim de uma lista?",
    "KeyError": "KeyError",
    "IndexError": "IndexError",
    "StopIteration": "StopIteration",
    "AttributeError": "AttributeError",
    "Reading past the end of a list raises IndexError: valid indexes are 0 to len(xs) - 1.":
        "Ler para lá do fim de uma lista lança IndexError: os índices válidos vão de 0 a len(xs) - 1.",
    "In Python, which class do almost all catchable exceptions derive from?":
        "Em Python, de que classe derivam quase todas as exceções apanháveis?",
    "Exception is the base of the catchable hierarchy. SystemExit and KeyboardInterrupt sit under BaseException outside it, so 'except Exception' lets them through - the usual rule for a handler.":
        "A Exception é a base da hierarquia apanhável. SystemExit e KeyboardInterrupt ficam em BaseException, fora dela, por isso 'except Exception' deixa-as passar — a regra habitual num tratador.",
    "What is the syntax for a handler in Python?":
        "Qual é a sintaxe de um tratador em Python?",
    "try: ... except ValueError: ...": "try: ... except ValueError: ...",
    "try: ... catch: ...": "try: ... catch: ...",
    "catch: ...": "catch: ...",
    "try: ... error: ...": "try: ... error: ...",
    "except names the exception type it catches, and several handlers can chain after a single try.":
        "O except nomeia o tipo de exceção que apanha, e vários tratadores podem seguir um só try.",
    "What does a bare except: catch?": "O que apanha um except: vazio?",
    "Only ValueErrors": "Só ValueErrors",
    "Everything, including system exits - discouraged":
        "Tudo, incluindo as saídas do sistema — desaconselhado",
    "Only Exception subclasses, not BaseException":
        "Só subclasses de Exception, não BaseException",
    "Only zero division": "Só a divisão por zero",
    "Catch a specific type instead.": "Apanha antes um tipo específico.",
    "What does try/except/else do?": "O que faz try/except/else?",
    "else runs on error": "O else corre em caso de erro",
    "else replaces finally": "O else substitui o finally",
    "else runs when no exception occurred": "O else corre quando não houve exceção",
    "else runs after finally always": "O else corre sempre depois do finally",
    "finally still runs in both cases.": "O finally corre na mesma em ambos os casos.",
    "What exception does {'a': 1}['b'] raise?":
        "Que exceção lança {'a': 1}['b']?",
    "A missing dictionary key raises KeyError; get returns a default instead.":
        "Uma chave em falta num dicionário lança KeyError; o get devolve um valor por omissão.",
    "What does raise ValueError('bad') do?":
        "O que faz raise ValueError('bad')?",
    "Raises a new ValueError carrying the message": "Lança uma nova ValueError com a mensagem",
    "raise starts a new exception carrying the message you pass to it.":
        "O raise inicia uma nova exceção com a mensagem que lhe passas.",
    "When does finally run in try/except/finally?":
        "Quando corre o finally em try/except/finally?",
    "Always - success, error or return": "Sempre — sucesso, erro ou return",
    "It is the cleanup step.": "É o passo de limpeza.",

    # ---- Rust ----
    "Handling failure without exceptions: Option, Result, the ? operator, panics and custom errors.":
        "Tratar falhas sem exceções: Option, Result, o operador ?, pânicos e erros próprios.",
    "Check the divisor before dividing.": "Verifica o divisor antes de dividir.",
    "Integer division by zero would panic in Rust.":
        "A divisão inteira por zero entraria em pânico em Rust.",
    "parse returns a Result.": "O parse devolve um Result.",
    "match Ok and Err to choose what to print.":
        "Usa match em Ok e Err para escolher o que imprimir.",
    "Check both bounds before indexing.": "Verifica os dois limites antes de indexar.",
    "Which Rust type represents an operation that can fail?":
        "Que tipo de Rust representa uma operação que pode falhar?",
    "Result<T, E>": "Result<T, E>",
    "Result carries either a success value or an error value.":
        "O Result traz um valor de sucesso ou um valor de erro.",
    "Which type represents a value that may be absent?":
        "Que tipo representa um valor que pode faltar?",
    "Option is Some(value) or None and says nothing about why the value is absent.":
        "O Option é Some(valor) ou None e não diz por que motivo o valor falta.",
    "What does the Ok(value) variant mean?": "O que significa a variante Ok(value)?",
    "The operation failed": "A operação falhou",
    "The value is missing": "O valor falta",
    "The operation succeeded with value": "A operação teve sucesso com o valor",
    "The program panicked": "O programa entrou em pânico",
    "Ok wraps the successful result.": "O Ok envolve o resultado com sucesso.",
    "What does the Err(error) variant mean?": "O que significa a variante Err(error)?",
    "The operation succeeded": "A operação teve sucesso",
    "The value is optional": "O valor é opcional",
    "The result is empty": "O resultado está vazio",
    "The operation failed with error": "A operação falhou com o erro",
    "Err carries the reason the operation failed.":
        "O Err traz o motivo da falha da operação.",
    "What does the `?` operator do?": "O que faz o operador `?`?",
    "Returns the error to the caller on failure and unwraps on success":
        "Devolve o erro a quem chama em caso de falha e desembrulha em caso de sucesso",
    "Ignores the error": "Ignora o erro",
    "Panics on failure": "Entra em pânico em caso de falha",
    "Converts to a String": "Converte para String",
    "? is early return for fallible operations, keeping the happy path flat.":
        "O ? é um retorno antecipado para operações falíveis, o que mantém o caminho feliz sem desvios.",
    "What does unwrap() do on an Err?": "O que faz o unwrap() num Err?",
    "Returns the error": "Devolve o erro",
    "Panics": "Entra em pânico",
    "Returns None": "Devolve None",
    "Retries": "Tenta outra vez",
    "unwrap assumes success; on failure it panics with the error's Debug output.":
        "O unwrap assume sucesso; em caso de falha entra em pânico com a saída Debug do erro.",
    "How does expect() differ from unwrap()?":
        "Como difere o expect() do unwrap()?",
    "It never panics": "Nunca entra em pânico",
    "It returns an Option": "Devolve um Option",
    "It panics with a custom message": "Entra em pânico com uma mensagem própria",
    "It logs and continues": "Regista e continua",
    "expect adds your context to the panic message, which makes debugging easier.":
        "O expect acrescenta o teu contexto à mensagem de pânico, o que facilita a depuração.",
    "What does unwrap_or(default) do?": "O que faz unwrap_or(default)?",
    "Returns an error": "Devolve um erro",
    "Returns the value or the default on failure":
        "Devolve o valor ou o valor por omissão em caso de falha",
    "It replaces the error or absence with a fallback value.":
        "Substitui o erro ou a ausência por um valor de recurso.",
    "What does unwrap_or_else take?": "O que recebe o unwrap_or_else?",
    "A closure that builds the fallback": "Uma closure que constrói o valor de recurso",
    "A default value": "Um valor por omissão",
    "An error type": "Um tipo de erro",
    "The closure runs only when the value is absent or the result is an error.":
        "A closure só corre quando o valor falta ou o resultado é um erro.",
    "How do you handle both arms of a Result explicitly?":
        "Como tratas explicitamente os dois lados de um Result?",
    "if let": "if let",
    "match": "match",
    "match requires an arm for Ok and an arm for Err.":
        "O match exige um braço para Ok e outro para Err.",
    "What does `if let Some(x) = option` do?":
        "O que faz `if let Some(x) = option`?",
    "Converts to Result": "Converte para Result",
    "Runs the block only when the value is Some": "Corre o bloco só quando o valor é Some",
    "if let handles one variant and ignores the other.":
        "O if let trata uma variante e ignora a outra.",
    "Can a panic be recovered like an exception?":
        "Um pânico pode ser recuperado como uma exceção?",
    "Yes, with catch": "Sim, com catch",
    "Only with Result": "Só com Result",
    "No, panics are for unrecoverable failures":
        "Não, os pânicos são para falhas irrecuperáveis",
    "Rust's panic is not a general control-flow mechanism; use Result for expected failures.":
        "O pânico do Rust não é um mecanismo geral de fluxo; usa Result para falhas esperadas.",
    "When is panic! appropriate?": "Quando é que o panic! é apropriado?",
    "For a broken invariant or a programming bug":
        "Para um invariante quebrado ou um bug de programação",
    "For invalid user input": "Para entrada inválida do utilizador",
    "For a missing file": "Para um ficheiro em falta",
    "For every error": "Para todos os erros",
    "Expected failures belong in Result; panic signals that the program cannot continue correctly.":
        "As falhas esperadas pertencem ao Result; o pânico indica que o programa não pode continuar corretamente.",
    "What does `str::parse` return?": "O que devolve `str::parse`?",
    "The parsed value": "O valor convertido",
    "Result with a parse error": "Um Result com erro de conversão",
    "Option": "Option",
    "Parsing can fail, so it returns Result<T, ParseIntError> or the matching error type.":
        "A conversão pode falhar, por isso devolve Result<T, ParseIntError> ou o tipo de erro correspondente.",
    "What does \"42\".parse::<i32>() produce?":
        "O que produz \"42\".parse::<i32>()?",
    "Ok(42)": "Ok(42)",
    "Valid text parses into an Ok containing the number.":
        "Texto válido converte-se num Ok com o número.",
    "What does \"x\".parse::<i32>() produce?":
        "O que produz \"x\".parse::<i32>()?",
    "Invalid text produces an Err that describes the parse failure.":
        "Texto inválido produz um Err que descreve a falha da conversão.",
    "How do you turn an Option into a Result?":
        "Como transformas um Option num Result?",
    "ok_or supplies the error to use when the Option is None.":
        "O ok_or fornece o erro a usar quando o Option é None.",
    "What does map_err do?": "O que faz o map_err?",
    "Transforms the success value": "Transforma o valor de sucesso",
    "Transforms the error value": "Transforma o valor de erro",
    "Discards the error": "Descarta o erro",
    "map_err changes the error type while leaving Ok untouched.":
        "O map_err muda o tipo de erro e deixa o Ok intacto.",
    "What does and_then do on a Result?": "O que faz o and_then num Result?",
    "Unwraps the value": "Desembrulha o valor",
    "Converts to Option": "Converte para Option",
    "Chains another fallible operation": "Encadeia outra operação falível",
    "and_then runs a closure that itself returns a Result, flattening the two.":
        "O and_then corre uma closure que devolve um Result, achatando os dois.",
    "What must a function's return type be to use `?` on a Result?":
        "Qual tem de ser o tipo de retorno de uma função para usar `?` num Result?",
    "Option always": "Option sempre",
    "Result with a compatible error": "Result com um erro compatível",
    "? returns early with the error, so the function must return a compatible Result.":
        "O ? retorna cedo com o erro, por isso a função tem de devolver um Result compatível.",
    "Can main return a Result?": "O main pode devolver um Result?",
    "Yes, main can return Result<(), E>": "Sim, o main pode devolver Result<(), E>",
    "No, main must return ()": "Não, o main tem de devolver ()",
    "A Result from main prints the error and exits with a failure code.":
        "Um Result do main imprime o erro e sai com código de falha.",
    "What happens when you index a Vec out of bounds?":
        "O que acontece quando indexas um Vec fora dos limites?",
    "The index operator treats an invalid index as a bug and panics.":
        "O operador de índice trata um índice inválido como bug e entra em pânico.",
    "Which is safer for an index that may be invalid?":
        "O que é mais seguro para um índice que pode ser inválido?",
    "get returns Option and turns the invalid index into None.":
        "O get devolve Option e transforma o índice inválido em None.",
    "What is a custom error type usually built from?":
        "De que é normalmente feito um tipo de erro próprio?",
    "A String only": "Só uma String",
    "A Vec": "Um Vec",
    "An enum with one variant per failure": "Um enum com uma variante por falha",
    "An enum names each failure and can carry the data needed to describe it.":
        "Um enum nomeia cada falha e pode trazer os dados para a descrever.",
    "What does implementing From<E> for MyError enable?":
        "O que permite implementar From<E> para MyError?",
    "Using ? to convert E into MyError": "Usar ? para converter E em MyError",
    "Printing MyError": "Imprimir MyError",
    "Comparing errors": "Comparar erros",
    "Cloning errors": "Clonar erros",
    "? converts the error with From when the types differ.":
        "O ? converte o erro com o From quando os tipos diferem.",
    "What is `Box<dyn Error>` used for?": "Para que serve `Box<dyn Error>`?",
    "A boxed integer": "Um inteiro em caixa",
    "A type-erased error that can hold many error types":
        "Um erro com o tipo apagado que pode ter muitos tipos de erro",
    "A panic handler": "Um tratador de pânicos",
    "A result with no error": "Um resultado sem erro",
    "Boxing a trait object lets a function return different error types behind one type.":
        "Envolver um objeto de trait deixa uma função devolver tipos de erro diferentes atrás de um só tipo.",
    "Does Rust have try/catch?": "O Rust tem try/catch?",
    "Yes, like Java": "Sim, como Java",
    "Only for panics": "Só para pânicos",
    "No, it uses Result and ?": "Não, usa Result e ?",
    "Only in async code": "Só em código async",
    "Rust models expected failure as values instead of exceptions.":
        "O Rust modela as falhas esperadas como valores em vez de exceções.",
    "What does Option::None mean?": "O que significa Option::None?",
    "An error occurred": "Ocorreu um erro",
    "The value is zero": "O valor é zero",
    "The value is absent": "O valor falta",
    "None says there is no value; it does not explain why.":
        "O None diz que não há valor; não explica porquê.",
    "What does result.ok() do?": "O que faz o result.ok()?",
    "Converts to Option, discarding the error": "Converte para Option, descartando o erro",
    "Panics on Err": "Entra em pânico num Err",
    "ok keeps Some(value) on success and None on failure.":
        "O ok mantém Some(valor) em caso de sucesso e None em caso de falha.",
    "What does `?` do inside a function returning Option?":
        "O que faz o `?` dentro de uma função que devolve Option?",
    "Returns None early when the value is absent":
        "Devolve None cedo quando o valor falta",
    "In an Option-returning function, ? propagates None.":
        "Numa função que devolve Option, o ? propaga o None.",
}
