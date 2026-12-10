"""Traducoes do track de PHP nos niveis 10 a 12."""

STRINGS = {
    # ---- nivel 10: ordenacao e procura ----
    "Which function sorts an array in place, smallest first?":
        "Que função ordena um array no local, do menor para o maior?",
    "sort() changes the array itself and orders it by the values.":
        "O sort() muda o próprio array e ordena-o pelos valores.",
    "Which function sorts an array in place, largest first?":
        "Que função ordena um array no local, do maior para o menor?",
    "rsort() is the reverse of sort() and works on the values.":
        "O rsort() é o inverso do sort() e trabalha sobre os valores.",
    "How do you sort an associative array by its keys?":
        "Como ordenas um array associativo pelas chaves?",
    "ksort() keeps the key-value pairs and orders them by key.":
        "O ksort() mantém os pares chave-valor e ordena-os pela chave.",
    "How do you sort an associative array by its values, keeping the keys?":
        "Como ordenas um array associativo pelos valores, mantendo as chaves?",
    "asort() orders by value and keeps each key with its value.":
        "O asort() ordena pelo valor e mantém cada chave com o seu valor.",
    "What does sort() give back?": "O que devolve o sort()?",
    "sort() sorts the array you pass and returns a bool, so do not assign its result.":
        "O sort() ordena o array que recebes e devolve um bool, por isso não guardes o resultado.",
    "What happens to the keys after sort()?":
        "O que acontece às chaves depois do sort()?",
    "They stay as they were": "Ficam como estavam",
    "They become 0, 1, 2, ...": "Passam a 0, 1, 2, ...",
    "They become the values": "Passam a ser os valores",
    "sort() drops the old keys and numbers the values again.":
        "O sort() deita fora as chaves antigas e numera os valores outra vez.",
    "Which function gives the position of a value in an array?":
        "Que função dá a posição de um valor num array?",
    "array_search() returns the key of the first match, not a true or false.":
        "O array_search() devolve a chave da primeira coincidência, não um verdadeiro ou falso.",
    "What does array_search() give when the value is absent?":
        "O que dá o array_search() quando o valor falta?",
    "array_search() gives false when it finds nothing, so test with === false.":
        "O array_search() dá false quando não encontra nada, por isso testa com === false.",
    "Why test array_search() with === false and not ==?":
        "Porque testar o array_search() com === false e não com ==?",
    "A key of 0 is also falsy": "Uma chave 0 também é falsa",
    "It gives a number": "Dá um número",
    "With ==, the index 0 would look like a miss.":
        "Com ==, o índice 0 pareceria uma falha.",
    "sort() puts the values in order, and implode joins them with commas.":
        "O sort() põe os valores por ordem, e o implode junta-os com vírgulas.",
    "Which function joins array values with a separator?":
        "Que função junta valores de um array com um separador?",
    "implode() takes the separator first and the array second.":
        "O implode() recebe o separador primeiro e o array depois.",
    "What does implode(' ', [1, 2, 3]) give?":
        "O que dá implode(' ', [1, 2, 3])?",
    "The separator goes between the values, not after the last one.":
        "O separador vai entre os valores, não depois do último.",
    "What is binary search?": "O que é a procura binária?",
    "Repeatedly halving a sorted range": "Dividir ao meio um intervalo ordenado, repetidamente",
    "Trying every value in turn": "Experimentar cada valor por sua vez",
    "Sorting the array first": "Ordenar o array primeiro",
    "Each step drops half of the values, so it needs few steps even for a large array.":
        "Cada passo descarta metade dos valores, por isso precisa de poucos passos mesmo num array grande.",
    "What must the array be before binary search?":
        "Como tem de estar o array antes da procura binária?",
    "The halves only make sense when the values are in order.":
        "As metades só fazem sentido quando os valores estão por ordem.",
    "How many steps does binary search need for 1000 values?":
        "Quantos passos precisa a procura binária para 1000 valores?",
    "Halving 1000 about ten times leaves one value.":
        "Dividir 1000 ao meio cerca de dez vezes deixa um valor.",
    "The value 7 sits at index 3 in this array.":
        "O valor 7 está no índice 3 deste array.",
    "A missing value gives false, which var_export prints as false.":
        "Um valor em falta dá false, que o var_export imprime como false.",
    "What is the cost of a good sort?": "Qual é o custo de uma boa ordenação?",
    "PHP sorts with a fast algorithm that needs near n log n comparisons.":
        "O PHP ordena com um algoritmo rápido que precisa de perto de n log n comparações.",
    "Which sort would you use for a small array of 3 values?":
        "Que ordenação usarias para um array pequeno de 3 valores?",
    "A hand-written merge sort": "Um merge sort escrito à mão",
    "The built-in sort: it is fast enough": "O sort integrado: é rápido o suficiente",
    "No sort at all": "Nenhuma ordenação",
    "For a few values the built-in sort is short and fast.":
        "Para poucos valores o sort integrado é curto e rápido.",
    "rsort() puts the largest value first.":
        "O rsort() põe o maior valor primeiro.",
    "Why is a linear search slower than a binary search on a large sorted array?":
        "Porque é a procura linear mais lenta do que a binária num array grande e ordenado?",
    "It looks at many values, one by one": "Olha para muitos valores, um a um",
    "It uses no loop": "Não usa ciclo",
    "It changes the array": "Muda o array",
    "It needs a hash": "Precisa de um hash",
    "Linear search can check every value, while binary search halves the range.":
        "A procura linear pode verificar todos os valores, enquanto a binária divide o intervalo ao meio.",
    "sort() keeps duplicates, so both 3s stay, in order.":
        "O sort() mantém os duplicados, por isso os dois 3 ficam, por ordem.",
    "How do you remove duplicates before sorting?":
        "Como removes duplicados antes de ordenar?",
    "array_unique() drops repeats; sort() then puts the rest in order.":
        "O array_unique() descarta as repetições; o sort() põe depois o resto por ordem.",
    "After sorting, index 1 holds the second largest value, 4.":
        "Depois de ordenar, o índice 1 tem o segundo maior valor, 4.",
    "Which function counts the values in an array?":
        "Que função conta os valores de um array?",
    "count() gives the number of values; in PHP arrays it is the usual way.":
        "O count() dá o número de valores; nos arrays de PHP é a forma habitual.",
    "The value 2 is at index 0, and zero is not false when compared with ===.":
        "O valor 2 está no índice 0, e o zero não é falso quando comparado com ===.",
    "What is the middle index for lo = 0 and hi = 4?":
        "Qual é o índice do meio para lo = 0 e hi = 4?",
    "The integer division of (0 + 4) by 2 gives 2.":
        "A divisão inteira de (0 + 4) por 2 dá 2.",
    "What does binary search give when the value is absent?":
        "O que dá a procura binária quando o valor falta?",
    "-1 with the code of this level": "-1 com o código deste nível",
    "The loop ends without a match and the answer stays -1.":
        "O ciclo termina sem coincidência e a resposta fica -1.",
    "Why does sort() not return the sorted array?":
        "Porque não devolve o sort() o array ordenado?",
    "It works in place and returns a bool": "Trabalha no local e devolve um bool",
    "It is a bug": "É um erro",
    "It returns the count": "Devolve a contagem",
    "It copies the array": "Copia o array",
    "Assigning sort($n) to a variable would keep true, not the values.":
        "Guardar sort($n) numa variável ficaria com true, não com os valores.",
    "Which is the fastest way to find a value in a big sorted array?":
        "Qual é a forma mais rápida de encontrar um valor num array grande e ordenado?",
    "Halving the range finds or rules out a value in about log2 n steps.":
        "Dividir o intervalo ao meio encontra ou exclui um valor em cerca de log2 n passos.",

    # ---- nivel 11: classes e objetos ----
    "The constructor stores the two values in properties.":
        "O construtor guarda os dois valores em propriedades.",
    "The method multiplies the properties.":
        "O método multiplica as propriedades.",
    "increment() adds one to a property.":
        "O increment() soma um a uma propriedade.",
    "Which keyword starts a class?": "Que palavra-chave inicia uma classe?",
    "class Rectangle { } declares a class named Rectangle.":
        "class Rectangle { } declara uma classe chamada Rectangle.",
    "How do you create an object from class Rectangle?":
        "Como crias um objeto da classe Rectangle?",
    "new builds the object and runs the constructor.":
        "O new constrói o objeto e corre o construtor.",
    "How do you read a public property called name?":
        "Como lês uma propriedade pública chamada name?",
    "The arrow reaches into the object.": "A seta entra no objeto.",
    "How do you call a method called area()?":
        "Como chamas um método chamado area()?",
    "The arrow and then the parentheses call the method on that object.":
        "A seta e depois os parênteses chamam o método nesse objeto.",
    "Which method runs when an object is created?":
        "Que método corre quando um objeto é criado?",
    "PHP calls the constructor named __construct with the arguments of new.":
        "O PHP chama o construtor chamado __construct com os argumentos do new.",
    "How do you refer to the current object inside a method?":
        "Como te referes ao objeto atual dentro de um método?",
    "$this is the object the method was called on.":
        "O $this é o objeto em que o método foi chamado.",
    "How do you call another method of the same object?":
        "Como chamas outro método do mesmo objeto?",
    "The arrow on $this calls the method on the same object.":
        "A seta no $this chama o método no mesmo objeto.",
    "Why mark a property private?": "Porque marcar uma propriedade como private?",
    "So it is faster": "Para ser mais rápida",
    "So it is printed": "Para ser impressa",
    "So it is shared": "Para ser partilhada",
    "So only the class can change it": "Para só a classe a poder mudar",
    "Private keeps the data inside the class and the methods control it.":
        "O private mantém os dados dentro da classe e os métodos controlam-nos.",
    "What is a getter for?": "Para que serve um getter?",
    "To read a private property through a method":
        "Para ler uma propriedade privada através de um método",
    "To delete an object": "Para apagar um objeto",
    "To copy the class": "Para copiar a classe",
    "To start the constructor": "Para iniciar o construtor",
    "A getter returns the value and keeps the field private.":
        "Um getter devolve o valor e mantém o campo privado.",
    "Two objects of one class": "Dois objetos de uma classe",
    "A class that takes the members of another class":
        "Uma classe que recebe os membros de outra classe",
    "A class with no methods": "Uma classe sem métodos",
    "A copy of the file": "Uma cópia do ficheiro",
    "extends builds a child class on top of the parent class.":
        "O extends constrói uma classe filha sobre a classe pai.",
    "Which keyword makes class Dog inherit from Animal?":
        "Que palavra-chave faz a classe Dog herdar de Animal?",
    "class Dog extends Animal takes the parent members and can add its own.":
        "class Dog extends Animal recebe os membros do pai e pode acrescentar os seus.",
    "What does parent::method() do inside a child method?":
        "O que faz parent::method() dentro de um método do filho?",
    "Deletes the parent method": "Apaga o método do pai",
    "Creates a new class": "Cria uma classe nova",
    "Calls the child again": "Chama o filho outra vez",
    "Runs the parent version of the method": "Corre a versão do pai do método",
    "parent:: reaches the version written in the parent class.":
        "O parent:: chega à versão escrita na classe pai.",
    "What does protected allow?": "O que permite o protected?",
    "The class and its children can use the member":
        "A classe e os seus filhos podem usar o membro",
    "Only the class itself": "Só a própria classe",
    "Any code at all": "Qualquer código",
    "protected sits between private and public.":
        "O protected fica entre o private e o public.",
    "What does a static method belong to?":
        "A que pertence um método estático?",
    "The class, not an object": "À classe, não a um objeto",
    "Static members are called on the class name, without new.":
        "Os membros estáticos chamam-se pelo nome da classe, sem new.",
    "How do you call a static method of class Math?":
        "Como chamas um método estático da classe Math?",
    "The double colon calls a static member.":
        "Os dois pontos duplos chamam um membro estático.",
    "The constructor stores 7 in the property v, and echo prints it.":
        "O construtor guarda 7 na propriedade v, e o echo imprime-o.",
    "Each add() raises the same property by one, so two calls give 2.":
        "Cada add() sobe a mesma propriedade em um, por isso duas chamadas dão 2.",
    "B takes hi() from A, so the call gives the text from A.":
        "O B recebe o hi() do A, por isso a chamada dá o texto do A.",
    "What happens when a child class writes the same method as the parent?":
        "O que acontece quando uma classe filha escreve o mesmo método do pai?",
    "The parent version wins": "A versão do pai ganha",
    "The child version wins for child objects": "A versão do filho ganha nos objetos do filho",
    "PHP refuses the class": "O PHP recusa a classe",
    "This is overriding: the child method replaces the parent one for that class.":
        "Isto é sobreposição: o método do filho substitui o do pai nessa classe.",
    "Hiding the class file": "Esconder o ficheiro da classe",
    "Hiding data behind methods": "Esconder os dados atrás de métodos",
    "The class decides how its data is read and changed.":
        "A classe decide como os seus dados são lidos e mudados.",
    "The method multiplies the two stored values, so 3 times 4 is 12.":
        "O método multiplica os dois valores guardados, por isso 3 vezes 4 é 12.",
    "What does $best hold before it holds an object?":
        "O que tem o $best antes de ter um objeto?",
    "null means no object yet, and the code tests it with === null.":
        "null significa que ainda não há objeto, e o código testa com === null.",
    "Why check $best === null before reading $best->score?":
        "Porque verificar $best === null antes de ler $best->score?",
    "Reading a property of null is an error": "Ler uma propriedade de null é um erro",
    "It sorts the list": "Ordena a lista",
    "The first line has no best yet, so the check avoids an error on null.":
        "A primeira linha ainda não tem melhor, por isso a verificação evita um erro em null.",
    "What does count($objects) give?": "O que dá count($objects)?",
    "The number of objects in the array": "O número de objetos no array",
    "Objects can sit in an array like any other value.":
        "Os objetos podem estar num array como qualquer outro valor.",
    "Objects are handled by reference, so both names point to one object.":
        "Os objetos são tratados por referência, por isso os dois nomes apontam para um objeto.",
    "What does __toString() allow?": "O que permite o __toString()?",
    "Echoing the object as text": "Imprimir o objeto como texto",
    "echo calls __toString when the object has that method.":
        "O echo chama o __toString quando o objeto tem esse método.",
    "What is the difference between a class and an object?":
        "Qual é a diferença entre uma classe e um objeto?",
    "An object is a file": "Um objeto é um ficheiro",
    "A class is the plan; an object is one built from it":
        "Uma classe é o plano; um objeto é um construído a partir dele",
    "A class holds only text": "Uma classe só tem texto",
    "One class can build many objects, each with its own data.":
        "Uma classe pode construir muitos objetos, cada um com os seus dados.",
    "Which keyword stops a class from being extended?":
        "Que palavra-chave impede uma classe de ser estendida?",
    "final class Name cannot be a parent.": "final class Name não pode ser um pai.",
    "What does an interface describe?": "O que descreve uma interface?",
    "The methods a class must have": "Os métodos que uma classe tem de ter",
    "The data of a class": "Os dados de uma classe",
    "The order of the calls": "A ordem das chamadas",
    "A class that implements an interface must write all its methods.":
        "Uma classe que implementa uma interface tem de escrever todos os seus métodos.",
    "The constructor stores 5 and twice() doubles it, so the answer is 10.":
        "O construtor guarda 5 e o twice() duplica-o, por isso a resposta é 10.",

    # ---- nivel 12: erros e excecoes ----
    "Catch DivisionByZeroError or check the divisor first.":
        "Apanha o DivisionByZeroError ou verifica o divisor primeiro.",
    "PHP 8 throws on intdiv by zero, so try and catch work here.":
        "O PHP 8 lança no intdiv por zero, por isso o try e o catch funcionam aqui.",
    "Parsing can fail on bad text.": "A análise pode falhar com texto mau.",
    "filter_var with FILTER_VALIDATE_INT gives the number or false, with no exception.":
        "O filter_var com FILTER_VALIDATE_INT dá o número ou false, sem exceção.",
    "What is the parent class of most PHP exceptions?":
        "Qual é a classe pai da maioria das exceções de PHP?",
    "Custom and built-in exceptions extend Exception, which implements Throwable.":
        "As exceções próprias e as integradas estendem Exception, que implementa Throwable.",
    "Which keyword starts a block that may throw?":
        "Que palavra-chave inicia um bloco que pode lançar?",
    "Code inside try runs until an exception leaves it.":
        "O código dentro do try corre até uma exceção sair dele.",
    "Which keyword handles the exception?":
        "Que palavra-chave trata a exceção?",
    "catch names the exception type it can handle and receives the object.":
        "O catch nomeia o tipo de exceção que trata e recebe o objeto.",
    "Which keyword raises an exception in PHP?":
        "Que palavra-chave lança uma exceção em PHP?",
    "throw needs an object that is a Throwable, as in throw new Exception('bad').":
        "O throw precisa de um objeto que seja Throwable, como em throw new Exception('bad').",
    "Which block always runs, with or without an exception?":
        "Que bloco corre sempre, com ou sem exceção?",
    "finally runs after the try and catch blocks, even when an exception escapes.":
        "O finally corre depois dos blocos try e catch, mesmo quando uma exceção escapa.",
    "In PHP 8, what does intdiv(1, 0) do?":
        "No PHP 8, o que faz intdiv(1, 0)?",
    "Prints a warning and returns null": "Imprime um aviso e devolve null",
    "PHP 8 turns division by zero into a DivisionByZeroError.":
        "O PHP 8 transforma a divisão por zero num DivisionByZeroError.",
    "The division works, so the catch block does not run.":
        "A divisão funciona, por isso o bloco catch não corre.",
    "The throw jumps to the catch, which prints the text.":
        "O throw salta para o catch, que imprime o texto.",
    "What does an uncaught exception do?":
        "O que faz uma exceção não apanhada?",
    "Stops the script with a fatal error": "Para o script com um erro fatal",
    "Prints it and continues": "Imprime-a e continua",
    "PHP prints an error message and the script ends.":
        "O PHP imprime uma mensagem de erro e o script termina.",
    "Which function tests a text for a whole number without an exception?":
        "Que função testa se um texto é um número inteiro sem exceção?",
    "filter_var gives the number or false, so no exception is needed.":
        "O filter_var dá o número ou false, por isso não é precisa exceção.",
    "What does filter_var('abc', FILTER_VALIDATE_INT) give?":
        "O que dá filter_var('abc', FILTER_VALIDATE_INT)?",
    "The text is not a whole number, so the result is false.":
        "O texto não é um número inteiro, por isso o resultado é false.",
    "What does (int)'abc' give?": "O que dá (int)'abc'?",
    "A cast to int gives 0 for text that does not start with digits.":
        "Um cast para int dá 0 para texto que não começa com dígitos.",
    "What does $nums[5] do when the array has 3 values?":
        "O que faz $nums[5] quando o array tem 3 valores?",
    "Warns and gives null": "Avisa e dá null",
    "Returns the last value": "Devolve o último valor",
    "PHP 8 gives a warning for a missing key and the value is null.":
        "O PHP 8 dá um aviso para uma chave em falta e o valor é null.",
    "Why check the bounds before reading an index?":
        "Porque verificar os limites antes de ler um índice?",
    "It avoids a warning and an empty result": "Evita um aviso e um resultado vazio",
    "It sorts the array": "Ordena o array",
    "It changes the index": "Muda o índice",
    "A clear check gives out of range instead of a warning in the output.":
        "Uma verificação clara dá out of range em vez de um aviso na saída.",
    "Which code checks an index safely for 0 <= i < count?":
        "Que código verifica um índice em segurança para 0 <= i < count?",
    "Both limits are needed: a negative index is also invalid.":
        "Os dois limites são precisos: um índice negativo também é inválido.",
    "The throw jumps to the catch, which prints the message of the exception.":
        "O throw salta para o catch, que imprime a mensagem da exceção.",
    "How do you read the message of an exception object?":
        "Como lês a mensagem de um objeto de exceção?",
    "getMessage() returns the text given to the constructor.":
        "O getMessage() devolve o texto dado ao construtor.",
    "What does throw new InvalidArgumentException('bad') create?":
        "O que cria throw new InvalidArgumentException('bad')?",
    "An exception object that extends Exception":
        "Um objeto de exceção que estende Exception",
    "The class is one of the built-in exceptions and carries the text bad.":
        "A classe é uma das exceções integradas e leva o texto bad.",
    "When should you catch an exception?":
        "Quando deves apanhar uma exceção?",
    "Always, to hide errors": "Sempre, para esconder erros",
    "When you can do something useful about it": "Quando podes fazer algo útil com ela",
    "A catch that prints nothing hides bugs.":
        "Um catch que não imprime nada esconde erros.",
    "Why is catching a bare Exception a risk?":
        "Porque é um risco apanhar um Exception simples?",
    "It needs a finally": "Precisa de um finally",
    "It also catches errors you did not plan for":
        "Também apanha erros com que não contavas",
    "Name the type you expect, so other failures still show up.":
        "Nomeia o tipo que esperas, para as outras falhas continuarem a aparecer.",
    "The block runs before the function or script moves on":
        "O bloco corre antes de a função ou o script avançar",
    "The try block succeeds": "O bloco try tem sucesso",
    "The exception is caught": "A exceção é apanhada",
    "The value is returned": "O valor é devolvido",
    "finally is the place for cleanup, with or without a failure.":
        "O finally é o sítio para a limpeza, com ou sem falha.",
    "The throw skips the rest of try; catch and finally both run.":
        "O throw salta o resto do try; o catch e o finally correm os dois.",
    "What does exit(1) do?": "O que faz exit(1)?",
    "Returns 1 from the function": "Devolve 1 da função",
    "Ends the script with status 1": "Termina o script com estado 1",
    "The number is the exit status, which tools use to show a failure.":
        "O número é o estado de saída, que as ferramentas usam para mostrar uma falha.",
    "Which type can be caught in PHP 7 and later besides Exception?":
        "Que tipo se pode apanhar no PHP 7 e seguintes além de Exception?",
    "Catchable Error types, like DivisionByZeroError, extend Error; both implement Throwable.":
        "Os tipos Error apanháveis, como DivisionByZeroError, estendem Error; ambos implementam Throwable.",
    "Which exception should you throw for a wrong argument?":
        "Que exceção deves lançar para um argumento errado?",
    "The built-in name tells the reader what went wrong.":
        "O nome integrado diz ao leitor o que correu mal.",
    "The text is a whole number, so filter_var gives 7.":
        "O texto é um número inteiro, por isso o filter_var dá 7.",
    "A decimal point is not a whole number, so the test fails.":
        "Uma vírgula decimal não é um número inteiro, por isso o teste falha.",
    "Why is a bounds check better than a try block for $nums[5] on a 3-item array?":
        "Porque é uma verificação de limites melhor do que um try para $nums[5] num array de 3 itens?",
    "Warnings cannot be caught": "Os avisos não podem ser apanhados",
    "There is no warning": "Não há aviso",
    "A missing key is a warning, not an exception":
        "Uma chave em falta é um aviso, não uma exceção",
    "PHP does not throw for a missing key, so a clear check is better.":
        "O PHP não lança por uma chave em falta, por isso uma verificação clara é melhor.",
    "What does throw inside catch do?": "O que faz um throw dentro do catch?",
    "Passes a new exception up to the caller": "Passa uma exceção nova a quem chama",
    "Retries the try block": "Repete o bloco try",
    "Ends the catch quietly": "Termina o catch em silêncio",
    "Prints the old message": "Imprime a mensagem antiga",
    "You can wrap the error and throw a clearer one.":
        "Podes embrulhar o erro e lançar um mais claro.",
    "What should the program print for 1 divided by 0 in this level?":
        "O que deve o programa imprimir para 1 a dividir por 0 neste nível?",
    "A PHP fatal error": "Um erro fatal de PHP",
    "The task replaces the failure with the word error.":
        "A tarefa substitui a falha pela palavra error.",
}
