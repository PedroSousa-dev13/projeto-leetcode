"""Traducoes do nivel 28 (memoria e tempos de vida): Java, Python e Rust."""

STRINGS = {
    # ---- Java ----
    "What does == compare between two object variables in Java?":
        "O que compara o == entre duas variáveis de objeto em Java?",
    "Their references": "As suas referências",
    "Their content": "O seu conteúdo",
    "Their sizes": "Os seus tamanhos",
    "For objects, == asks whether both variables point to one object; content needs equals.":
        "Nos objetos, o == pergunta se as duas variáveis apontam para um objeto; o conteúdo precisa do equals.",
    "What does equals compare for a well-written class?":
        "O que compara o equals numa classe bem escrita?",
    "The content of the objects": "O conteúdo dos objetos",
    "Their class loaders": "Os seus carregadores de classes",
    "equals is the method a class defines to say when two objects mean the same value.":
        "O equals é o método que uma classe define para dizer quando dois objetos valem o mesmo.",
    "Why can new String(\"a\") == \"a\" be false?":
        "Porque pode new String(\"a\") == \"a\" ser falso?",
    "Strings cannot be compared": "As strings não podem ser comparadas",
    "The literal is null": "O literal é nulo",
    "The literal is pooled and new builds another object":
        "O literal vem do pool e o new constrói outro objeto",
    "new always fails": "O new falha sempre",
    "The literal comes from the string pool while new creates a separate object with the same text.":
        "O literal vem do pool de strings, enquanto o new cria um objeto separado com o mesmo texto.",
    "What does String.intern() return?": "O que devolve o String.intern()?",
    "A copy on the heap": "Uma cópia no heap",
    "A new empty string": "Uma string vazia nova",
    "The pooled instance with the same text": "A instância do pool com o mesmo texto",
    "intern looks the text up in the pool and returns the shared instance, so identity comparisons work.":
        "O intern procura o texto no pool e devolve a instância partilhada, por isso as comparações de identidade funcionam.",
    "What makes Java strings safe to share between threads?":
        "O que torna as strings de Java seguras de partilhar entre threads?",
    "They are immutable": "São imutáveis",
    "They are synchronized": "São sincronizadas",
    "They live on the stack": "Vivem na pilha",
    "They are copied on read": "São copiadas na leitura",
    "No method can change a string, so every thread that reads one sees the same characters.":
        "Nenhum método pode mudar uma string, por isso todas as threads que a leem vêem os mesmos caracteres.",
    "Why does StringBuilder exist?": "Porque existe o StringBuilder?",
    "To make strings immutable": "Para tornar as strings imutáveis",
    "To build text with a mutable buffer": "Para construir texto com um buffer mutável",
    "To compare strings faster": "Para comparar strings mais depressa",
    "To pool string literals": "Para juntar literais de string num pool",
    "Concatenating in a loop creates a new string per step; StringBuilder appends into one buffer.":
        "Concatenar num ciclo cria uma string por passo; o StringBuilder acrescenta num só buffer.",
    "Why does Integer a = 100; Integer b = 100; a == b give true?":
        "Porque é que Integer a = 100; Integer b = 100; a == b dá true?",
    "Integer overrides ==": "O Integer sobrecarrega o ==",
    "The compiler merges the variables": "O compilador junta as variáveis",
    "Small wrapper values are cached": "Os valores pequenos dos wrappers estão em cache",
    "The values are primitives": "Os valores são primitivos",
    "The wrapper cache covers -128 to 127, so both names point at the same cached object.":
        "A cache dos wrappers cobre -128 a 127, por isso os dois nomes apontam para o mesmo objeto em cache.",
    "Why can Integer a = 1000; Integer b = 1000; a == b be false?":
        "Porque pode Integer a = 1000; Integer b = 1000; a == b ser falso?",
    "Integer cannot hold 1000": "O Integer não pode guardar 1000",
    "The cache is empty at run time": "A cache está vazia em execução",
    "1000 is outside the wrapper cache, so two objects exist":
        "1000 está fora da cache dos wrappers, por isso existem dois objetos",
    "Outside the cached range each boxing creates a separate object, and == compares references.":
        "Fora do intervalo em cache cada boxing cria um objeto separado, e o == compara referências.",
    "How does Java pass an object to a method?":
        "Como passa o Java um objeto a um método?",
    "The reference is passed by value": "A referência é passada por valor",
    "The object is passed by reference": "O objeto é passado por referência",
    "The object is moved": "O objeto é movido",
    "The method receives a copy of the reference, so it can change the object but not the caller's variable.":
        "O método recebe uma cópia da referência, por isso pode mudar o objeto mas não a variável de quem chama.",
    "A method reassigns its parameter to a new object. What does the caller see?":
        "Um método reatribui o seu parâmetro a um objeto novo. O que vê quem chama?",
    "The new object": "O objeto novo",
    "The original object, unchanged": "O objeto original, sem mudanças",
    "A null reference": "Uma referência nula",
    "Rebinding the parameter only changes the local copy of the reference.":
        "Religar o parâmetro só muda a cópia local da referência.",
    "A method calls a setter on the object it received. What does the caller see?":
        "Um método chama um setter no objeto que recebeu. O que vê quem chama?",
    "Nothing, the object was copied": "Nada, o objeto foi copiado",
    "The change, because both references reach one object":
        "A mudança, porque as duas referências chegam ao mesmo objeto",
    "A new object": "Um objeto novo",
    "The caller's reference and the parameter point at the same object, so mutations are shared.":
        "A referência de quem chama e o parâmetro apontam para o mesmo objeto, por isso as mutações são partilhadas.",
    "Are arrays in Java objects?": "Os arrays em Java são objetos?",
    "No, they are primitives": "Não, são primitivos",
    "Only object arrays are": "Só os arrays de objetos são",
    "Only after cloning": "Só depois de clonados",
    "Yes, they live on the heap and have fields such as length":
        "Sim, vivem no heap e têm campos como o length",
    "An array is a reference type with its own identity and a length field.":
        "Um array é um tipo de referência com identidade própria e um campo de comprimento.",
    "Does final stop an object from changing?":
        "O final impede um objeto de mudar?",
    "No, it stops the reference from being reassigned":
        "Não, impede que a referência seja reatribuída",
    "Yes, all fields become read-only": "Sim, todos os campos ficam só de leitura",
    "Only inside methods": "Só dentro de métodos",
    "final fixes which object a variable points at; the object itself may still be mutable.":
        "O final fixa o objeto para que a variável aponta; o objeto em si pode continuar mutável.",
    "What does the garbage collector free?":
        "O que liberta o coletor de lixo?",
    "Every object at program exit": "Todos os objetos na saída do programa",
    "Objects that can no longer be reached": "Os objetos que já não podem ser alcançados",
    "Objects still in use": "Os objetos ainda em uso",
    "Only arrays": "Só arrays",
    "Reachability decides: if no live reference leads to an object, its memory can be reclaimed.":
        "A alcançabilidade decide: se nenhuma referência viva leva a um objeto, a sua memória pode ser recuperada.",
    "What does System.gc() do?": "O que faz o System.gc()?",
    "Forces a collection before returning": "Força uma recolha antes de retornar",
    "Frees the stack": "Liberta a pilha",
    "Suggests that the JVM run a collection": "Sugere à JVM que faça uma recolha",
    "Clears the string pool": "Limpa o pool de strings",
    "The call is a hint; the JVM may ignore it because it chooses its own collection times.":
        "A chamada é uma sugestão; a JVM pode ignorá-la porque escolhe os seus próprios momentos de recolha.",
    "How can a static collection cause a memory leak?":
        "Como pode uma coleção estática causar uma fuga de memória?",
    "It frees objects too early": "Liberta objetos cedo demais",
    "It blocks the collector": "Bloqueia o coletor",
    "It duplicates the heap": "Duplica o heap",
    "It keeps objects reachable for the life of the program":
        "Mantém objetos alcançáveis durante toda a vida do programa",
    "A static field is a root, so anything it references stays reachable even when unused.":
        "Um campo estático é uma raiz, por isso tudo o que ele referencia fica alcançável mesmo sem uso.",
    "What must equals and hashCode agree on?":
        "Em que têm de concordar o equals e o hashCode?",
    "Equal objects must have the same hash code":
        "Objetos iguais têm de ter o mesmo código de hash",
    "Every object needs a unique hash": "Cada objeto precisa de um hash único",
    "hashCode must change over time": "O hashCode tem de mudar com o tempo",
    "equals must use hash codes": "O equals tem de usar códigos de hash",
    "Hash-based collections rely on that contract; breaking it makes lookups miss the stored entry.":
        "As coleções com hash dependem desse contrato; quebrá-lo faz as procuras falharem a entrada guardada.",
    "What happens if you change a key after storing it in a HashMap?":
        "O que acontece se mudares uma chave depois de a guardar num HashMap?",
    "The map rehashes itself": "O mapa refaz o seu hash",
    "The entry may become unreachable through lookups":
        "A entrada pode ficar inalcançável nas procuras",
    "The key is copied": "A chave é copiada",
    "The map throws immediately": "O mapa lança uma exceção de imediato",
    "The entry sits in the bucket for the old hash, so a lookup with the new hash looks elsewhere.":
        "A entrada fica no balde do hash antigo, por isso uma procura com o hash novo olha para outro lado.",
    "Why is string concatenation in a loop expensive?":
        "Porque é caro concatenar strings num ciclo?",
    "It locks the heap": "Bloqueia o heap",
    "Each step builds a new string": "Cada passo constrói uma string nova",
    "It clears the pool": "Limpa o pool",
    "Strings are immutable, so every concatenation allocates a fresh string and copies both parts.":
        "As strings são imutáveis, por isso cada concatenação aloca uma string nova e copia as duas partes.",
    "How deep does Arrays.copyOf go?": "Até que profundidade copia o Arrays.copyOf?",
    "Only primitives are copied": "Só os primitivos são copiados",
    "It returns the same array": "Devolve o mesmo array",
    "One level: the elements are shared": "Um nível: os elementos são partilhados",
    "The new array has the same element references, so nested objects are still shared.":
        "O array novo tem as mesmas referências de elementos, por isso os objetos aninhados continuam partilhados.",
    "What does Object.clone() do by default?":
        "O que faz o Object.clone() por omissão?",
    "A shallow copy of the fields": "Uma cópia rasa dos campos",
    "A deep copy": "Uma cópia profunda",
    "A copy on the stack": "Uma cópia na pilha",
    "The default clone copies field values, which for references means the same objects are shared.":
        "O clone por omissão copia os valores dos campos, o que nas referências significa partilhar os mesmos objetos.",
    "How does a primitive array such as int[] store its values?":
        "Como guarda os valores um array de primitivos como int[]?",
    "As wrapper objects": "Como objetos wrapper",
    "Inline, without boxing": "Em linha, sem boxing",
    "On the stack only": "Só na pilha",
    "In the string pool": "No pool de strings",
    "An int[] holds raw ints contiguously, so it avoids one object per element.":
        "Um int[] guarda ints crus de forma contígua, por isso evita um objeto por elemento.",
    "What does a List<Integer> do with each element?":
        "O que faz uma List<Integer> com cada elemento?",
    "Stores it as an int": "Guarda-o como int",
    "Stores it as a string": "Guarda-o como string",
    "Boxes it as an Integer object": "Encaixa-o num objeto Integer",
    "Leaves it unboxed": "Deixa-o sem boxing",
    "Generics cannot hold primitives, so each element becomes an Integer on the heap.":
        "Os genéricos não podem ter primitivos, por isso cada elemento passa a Integer no heap.",
    "What does try-with-resources guarantee?":
        "O que garante o try-with-resources?",
    "The block runs twice": "O bloco corre duas vezes",
    "The exception is ignored": "A exceção é ignorada",
    "The resource is closed when the block ends": "O recurso é fechado quando o bloco termina",
    "The declared resource is closed even when the block throws, which is why it replaced the finally pattern.":
        "O recurso declarado é fechado mesmo quando o bloco lança, e é por isso que substituiu o padrão do finally.",
    "What can a weak reference do that a strong one cannot?":
        "O que pode uma referência fraca fazer que uma forte não pode?",
    "Let the object be collected while the reference exists":
        "Deixar o objeto ser recolhido enquanto a referência existe",
    "Prevent collection": "Impedir a recolha",
    "Copy the object": "Copiar o objeto",
    "Synchronize access": "Sincronizar o acesso",
    "The collector may clear a weak reference once no strong reference remains.":
        "O coletor pode limpar uma referência fraca quando já não resta nenhuma forte.",
    "What is the status of Object.finalize() today?":
        "Qual é o estado do Object.finalize() hoje?",
    "The recommended cleanup hook": "A forma recomendada de limpar",
    "Deprecated and unreliable for cleanup": "Obsoleto e pouco fiável para limpar",
    "Run exactly when unused": "Corre exatamente quando deixa de ser usado",
    "Called by close()": "Chamado pelo close()",
    "The JVM does not promise when or whether finalizers run, so try-with-resources is the tool to use.":
        "A JVM não promete quando nem se os finalizadores correm, por isso a ferramenta a usar é o try-with-resources.",
    "What does the var keyword do?": "O que faz a palavra-chave var?",
    "Makes the variable dynamic": "Torna a variável dinâmica",
    "Removes the type check": "Remove a verificação de tipo",
    "Infers the local variable's type at compile time":
        "Deduz o tipo da variável local na compilação",
    "Creates a global": "Cria uma global",
    "The compiler fixes the type from the initializer; the variable is still statically typed.":
        "O compilador fixa o tipo a partir do inicializador; a variável continua a ter tipo estático.",
    "What does Objects.equals(a, b) add over a.equals(b)?":
        "O que acrescenta Objects.equals(a, b) a a.equals(b)?",
    "It compares references": "Compara referências",
    "It is faster for arrays": "É mais rápido com arrays",
    "It ignores hashCode": "Ignora o hashCode",
    "It also handles null safely": "Também trata null com segurança",
    "The helper returns true when both are null and false when only one is, without a NullPointerException.":
        "O auxiliar devolve true quando os dois são null e false quando só um é, sem NullPointerException.",
    "Where do Java objects live?": "Onde vivem os objetos de Java?",
    "In the constant pool": "No pool de constantes",
    "In registers": "Nos registos",
    "Objects are allocated on the heap; a local variable only holds a reference to one.":
        "Os objetos são alocados no heap; uma variável local só guarda uma referência a um deles.",
    "What happens to an object that an exception skips over?":
        "O que acontece a um objeto que uma exceção salta?",
    "It is freed before the catch": "É libertado antes do catch",
    "It becomes collectable once nothing references it":
        "Fica recolhível quando nada o referencia",
    "It stays forever": "Fica para sempre",
    "It is moved to the pool": "É movido para o pool",
    "The stack unwind drops the references on the way out, and the collector frees the object later.":
        "O desenrolar da pilha larga as referências à saída, e o coletor liberta o objeto mais tarde.",

    # ---- Python ----
    "What happens when you write b = a and a is a list?":
        "O que acontece quando escreves b = a e a é uma lista?",
    "b points to the same list as a": "O b aponta para a mesma lista que o a",
    "b gets a copy of the list": "O b recebe uma cópia da lista",
    "Python makes b an empty list": "O Python torna o b numa lista vazia",
    "The list is marked as shared": "A lista é marcada como partilhada",
    "Assignment only copies the reference, so both names still reach one list.":
        "A atribuição só copia a referência, por isso os dois nomes continuam a chegar à mesma lista.",
    "After a = [1, 2] and b = a, what does b.append(3) change in a?":
        "Depois de a = [1, 2] e b = a, o que muda b.append(3) no a?",
    "Nothing, a stays with two elements": "Nada, o a fica com dois elementos",
    "a gains a third element": "O a ganha um terceiro elemento",
    "a becomes [3, 2, 1]": "O a fica [3, 2, 1]",
    "Python raises an error": "O Python dá um erro",
    "Because b and a hold the same reference, the append is visible through both names.":
        "Como o b e o a têm a mesma referência, o append vê-se pelos dois nomes.",
    "What does b = a[:] create for a list a?":
        "O que cria b = a[:] para uma lista a?",
    "The same list": "A mesma lista",
    "A deep copy of every nested list": "Uma cópia profunda de cada lista aninhada",
    "A shallow copy": "Uma cópia rasa",
    "A read-only view": "Uma vista só de leitura",
    "Slicing builds a new list, but the objects inside it are still shared.":
        "A fatia constrói uma lista nova, mas os objetos lá dentro continuam partilhados.",
    "A shallow copy of a list of lists shares what with the original?":
        "O que partilha com a original uma cópia rasa de uma lista de listas?",
    "Only the integers": "Só os inteiros",
    "The length only": "Só o comprimento",
    "The inner lists": "As listas interiores",
    "The outer list is new, but each inner list is the same object in both lists.":
        "A lista exterior é nova, mas cada lista interior é o mesmo objeto nas duas listas.",
    "Which function copies nested lists all the way down?":
        "Que função copia listas aninhadas até ao fundo?",
    "deepcopy follows every nested object and copies it; copy.copy only copies the outer level.":
        "O deepcopy segue cada objeto aninhado e copia-o; o copy.copy só copia o nível exterior.",
    "What is the difference between is and == in Python?":
        "Qual é a diferença entre is e == em Python?",
    "is compares equality, == compares identity": "O is compara igualdade, o == compara identidade",
    "is compares identity, == compares equality": "O is compara identidade, o == compara igualdade",
    "They are the same for lists": "São iguais para listas",
    "is only works on numbers": "O is só funciona com números",
    "is asks whether the two names reach one object; == asks whether the values match.":
        "O is pergunta se os dois nomes chegam ao mesmo objeto; o == pergunta se os valores coincidem.",
    "What does [1, 2] == [1, 2] evaluate to?":
        "A que dá [1, 2] == [1, 2]?",
    "A TypeError": "Um TypeError",
    "The two lists hold equal values, and == compares values element by element.":
        "As duas listas têm valores iguais, e o == compara valores elemento a elemento.",
    "What does [1, 2] is [1, 2] evaluate to?":
        "A que dá [1, 2] is [1, 2]?",
    "Each literal builds a separate list, so the two identities differ.":
        "Cada literal constrói uma lista separada, por isso as duas identidades diferem.",
    "Why is a mutable default argument like def add(x, items=[]) a problem?":
        "Porque é um problema um argumento por omissão mutável como def add(x, items=[])?",
    "The same list is reused on every call": "A mesma lista é reutilizada em cada chamada",
    "Python copies it on every call": "O Python copia-a em cada chamada",
    "It raises a SyntaxError": "Dá um SyntaxError",
    "It becomes a tuple": "Passa a tuplo",
    "The default is evaluated once, so appends from one call survive into the next.":
        "O valor por omissão é avaliado uma vez, por isso os appends de uma chamada passam para a seguinte.",
    "What happens when you assign to an element of a tuple, as in t[0] = 1?":
        "O que acontece quando atribuis a um elemento de um tuplo, como em t[0] = 1?",
    "The tuple is rebuilt": "O tuplo é reconstruído",
    "A TypeError, because tuples are immutable": "Um TypeError, porque os tuplos são imutáveis",
    "The element is replaced in place": "O elemento é substituído no local",
    "Nothing happens": "Nada acontece",
    "Tuples do not support item assignment; a new tuple has to be built instead.":
        "Os tuplos não permitem atribuir a itens; é preciso construir um tuplo novo.",
    "A tuple holds one list. Can that list still change?":
        "Um tuplo tem uma lista. Essa lista pode mudar?",
    "No, everything inside a tuple is frozen": "Não, tudo dentro de um tuplo está congelado",
    "Only with the tuple() function": "Só com a função tuple()",
    "Yes, the tuple is immutable but the list inside is not":
        "Sim, o tuplo é imutável mas a lista lá dentro não é",
    "Only if the tuple has length one": "Só se o tuplo tiver comprimento um",
    "Immutability covers the tuple's own references, not the objects they point to.":
        "A imutabilidade cobre as referências do próprio tuplo, não os objetos para que apontam.",
    "What happens when you write s = \"abc\" and then s[0] = \"A\"?":
        "O que acontece quando escreves s = \"abc\" e depois s[0] = \"A\"?",
    "The string becomes \"Abc\"": "A string fica \"Abc\"",
    "The change is ignored": "A mudança é ignorada",
    "A new string is returned": "É devolvida uma string nova",
    "A TypeError, because strings are immutable": "Um TypeError, porque as strings são imutáveis",
    "Strings cannot be changed in place, so the assignment fails; build a new string instead.":
        "As strings não podem ser mudadas no local, por isso a atribuição falha; constrói uma string nova.",
    "A function appends to a list received as an argument. What does the caller see?":
        "Uma função faz append a uma lista recebida como argumento. O que vê quem chama?",
    "The list has the new element": "A lista tem o elemento novo",
    "The list is unchanged": "A lista fica igual",
    "A copy of the list": "Uma cópia da lista",
    "The argument is a reference to the caller's list, so in-place changes are visible outside.":
        "O argumento é uma referência à lista de quem chama, por isso as mudanças no local vêem-se fora.",
    "A function reassigns its parameter, as in items = []. What happens to the caller's list?":
        "Uma função reatribui o seu parâmetro, como em items = []. O que acontece à lista de quem chama?",
    "It becomes empty": "Fica vazia",
    "It stays unchanged": "Fica igual",
    "It is deleted": "É apagada",
    "It is copied back": "É copiada de volta",
    "Rebinding the name only affects the local parameter; the caller still holds the original list.":
        "Religar o nome só afeta o parâmetro local; quem chama continua com a lista original.",
    "What does a += [3] do to a list a?": "O que faz a += [3] a uma lista a?",
    "Creates a new list": "Cria uma lista nova",
    "Raises a TypeError": "Dá um TypeError",
    "Changes the list in place": "Muda a lista no local",
    "Appends three lists": "Acrescenta três listas",
    "The += operator on a list calls the in-place extend, so the same object grows.":
        "O operador += numa lista chama o extend no local, por isso o mesmo objeto cresce.",
    "What does a = a + [3] do?": "O que faz a = a + [3]?",
    "Creates a new list and rebinds a": "Cria uma lista nova e religa o a",
    "The + operator builds a new list; a now points at the new object and the old one may still be shared.":
        "O operador + constrói uma lista nova; o a passa a apontar para o objeto novo e o antigo pode continuar partilhado.",
    "Why can a list not be used as a dictionary key?":
        "Porque não se pode usar uma lista como chave de dicionário?",
    "Lists are unhashable": "As listas não têm hash",
    "Lists are too long": "As listas são compridas demais",
    "Dictionaries reject sequences": "Os dicionários recusam sequências",
    "Keys must be strings": "As chaves têm de ser strings",
    "A key has to be hashable, and a list can change after it is stored, which would break the hash.":
        "Uma chave tem de ter hash, e uma lista pode mudar depois de guardada, o que quebraria o hash.",
    "What does the del statement do to a name?":
        "O que faz a instrução del a um nome?",
    "Frees the object immediately": "Liberta o objeto de imediato",
    "Removes one reference, and the object goes when the last one is gone":
        "Remove uma referência, e o objeto desaparece quando a última se vai",
    "Marks the object as read-only": "Marca o objeto como só de leitura",
    "Clears the whole heap": "Limpa o heap todo",
    "Python counts references; the memory returns only when no name or container still points at the object.":
        "O Python conta referências; a memória só volta quando nenhum nome ou contentor aponta para o objeto.",
    "Why does Python need a cycle collector on top of reference counting?":
        "Porque precisa o Python de um coletor de ciclos além da contagem de referências?",
    "Reference counting is too fast": "A contagem de referências é rápida demais",
    "It compiles the code": "Compila o código",
    "Objects that point to each other keep a count above zero":
        "Os objetos que apontam uns para os outros mantêm a contagem acima de zero",
    "It replaces the stack": "Substitui a pilha",
    "A cycle of references keeps every member alive forever under plain counting, so the collector finds and frees it.":
        "Um ciclo de referências mantém todos os membros vivos para sempre com a contagem simples, por isso o coletor o encontra e liberta.",
    "What does id(a) return?": "O que devolve id(a)?",
    "The size of the object": "O tamanho do objeto",
    "The number of references": "O número de referências",
    "The address of the name": "O endereço do nome",
    "An integer that identifies the object while it lives":
        "Um inteiro que identifica o objeto enquanto ele vive",
    "The id is stable for the object's lifetime; a new object may reuse the number after the old one is freed.":
        "O id é estável durante a vida do objeto; um objeto novo pode reutilizar o número depois de o antigo ser libertado.",
    "How deep does copy.copy go?": "Até que profundidade vai o copy.copy?",
    "One level: it copies the container, not the objects inside":
        "Um nível: copia o contentor, não os objetos lá dentro",
    "Zero levels: it returns the same object": "Zero níveis: devolve o mesmo objeto",
    "copy.copy builds a new outer container whose elements are the same objects as before.":
        "O copy.copy constrói um contentor exterior novo cujos elementos são os mesmos objetos de antes.",
    "What is wrong with [[0] * 3] * 3 for a grid?":
        "O que está errado em [[0] * 3] * 3 para uma grelha?",
    "It has the wrong length": "Tem o comprimento errado",
    "All three rows are the same list": "As três linhas são a mesma lista",
    "It cannot hold integers": "Não pode ter inteiros",
    "The multiplication repeats the reference, so changing one row changes all of them.":
        "A multiplicação repete a referência, por isso mudar uma linha muda todas.",
    "A closure reads a loop variable. Which value does it see?":
        "Uma closure lê uma variável de ciclo. Que valor vê?",
    "The value it had when the closure was created": "O valor que tinha quando a closure foi criada",
    "The value the variable has when the closure runs": "O valor que a variável tem quando a closure corre",
    "A copy of the first value": "Uma cópia do primeiro valor",
    "Closures capture the variable itself, so late calls see the latest assignment.":
        "As closures capturam a própria variável, por isso as chamadas tardias vêem a última atribuição.",
    "What does the nonlocal keyword allow inside a nested function?":
        "O que permite a palavra-chave nonlocal dentro de uma função aninhada?",
    "Creating a global": "Criar uma global",
    "Copying a list": "Copiar uma lista",
    "Freeing memory": "Libertar memória",
    "Rebinding a variable of the enclosing function":
        "Religar uma variável da função que a contém",
    "Without nonlocal, an assignment creates a new local name instead of changing the outer one.":
        "Sem o nonlocal, uma atribuição cria um nome local novo em vez de mudar o de fora.",
    "Which test is recommended to check for None?":
        "Que teste é recomendado para verificar None?",
    "a is not 0": "a is not 0",
    "bool(a) is None": "bool(a) is None",
    "None is a single object, so the identity test is direct and cannot be fooled by a custom __eq__.":
        "O None é um só objeto, por isso o teste de identidade é direto e não se deixa enganar por um __eq__ próprio.",
    "What does sys.getsizeof report for a list?":
        "O que indica o sys.getsizeof para uma lista?",
    "The total size of every element": "O tamanho total de todos os elementos",
    "The size of the list object, not of the objects it points to":
        "O tamanho do objeto lista, não dos objetos para que aponta",
    "The size of the interpreter": "O tamanho do interpretador",
    "getsizeof is shallow: it counts the container's own memory, so nested objects are not included.":
        "O getsizeof é raso: conta a memória do próprio contentor, por isso os objetos aninhados não entram.",
    "What does a weak reference do?": "O que faz uma referência fraca?",
    "It copies the object": "Copia o objeto",
    "It locks the object": "Bloqueia o objeto",
    "It points at an object without keeping it alive": "Aponta para um objeto sem o manter vivo",
    "It doubles the reference count": "Duplica a contagem de referências",
    "When the last strong reference is gone, the object is freed and the weak reference stops resolving.":
        "Quando a última referência forte desaparece, o objeto é libertado e a referência fraca deixa de resolver.",
    "What does a Python list store for each element?":
        "O que guarda uma lista de Python para cada elemento?",
    "The raw bytes of the value": "Os bytes crus do valor",
    "A copy of the value": "Uma cópia do valor",
    "A hash of the value": "Um hash do valor",
    "A reference to an object": "Uma referência a um objeto",
    "The list is an array of references, which is why one list can mix integers, strings and other lists.":
        "A lista é um array de referências, e é por isso que uma lista pode misturar inteiros, strings e outras listas.",
    "After a = b = [], how many lists exist?":
        "Depois de a = b = [], quantas listas existem?",
    "None until the first append": "Nenhuma até ao primeiro append",
    "The right-hand side is evaluated once, and both names receive that same list.":
        "O lado direito é avaliado uma vez, e os dois nomes recebem essa mesma lista.",
    "What happens to an object when its reference count reaches zero?":
        "O que acontece a um objeto quando a contagem de referências chega a zero?",
    "It waits for the next garbage collection": "Espera pela próxima recolha de lixo",
    "CPython frees it right away": "O CPython liberta-o logo",
    "It is moved to disk": "É movido para o disco",
    "It stays until the program ends": "Fica até o programa terminar",
    "Reference counting frees the object immediately, unless a reference cycle keeps the count above zero.":
        "A contagem de referências liberta o objeto de imediato, a não ser que um ciclo de referências mantenha a contagem acima de zero.",

    # ---- Rust ----
    "What happens when you assign a String to another variable?":
        "O que acontece quando atribuis uma String a outra variável?",
    "The value is moved and the old name stops working":
        "O valor é movido e o nome antigo deixa de funcionar",
    "The string is copied": "A string é copiada",
    "Both names share the buffer safely": "Os dois nomes partilham o buffer com segurança",
    "String owns its buffer, and Rust transfers that ownership on assignment instead of copying it.":
        "A String é dona do seu buffer, e o Rust transfere essa posse na atribuição em vez de a copiar.",
    "Which values are copied instead of moved on assignment?":
        "Que valores são copiados em vez de movidos na atribuição?",
    "Every type with a destructor": "Todos os tipos com destrutor",
    "Types that implement Copy, such as integers": "Os tipos que implementam Copy, como os inteiros",
    "Strings and vectors": "Strings e vetores",
    "Only references to functions": "Só referências a funções",
    "Copy types are simple bit patterns, so the compiler duplicates them and keeps both names usable.":
        "Os tipos Copy são padrões de bits simples, por isso o compilador duplica-os e mantém os dois nomes utilizáveis.",
    "What does using a String after moving it cause?":
        "O que causa usar uma String depois de a mover?",
    "A panic at run time": "Um panic em execução",
    "A silent copy": "Uma cópia silenciosa",
    "The borrow checker sees the move and refuses to use the old binding afterwards.":
        "O verificador de empréstimos vê o movimento e recusa usar a ligação antiga depois.",
    "What is &str?": "O que é &str?",
    "A mutable buffer": "Um buffer mutável",
    "A borrowed view over UTF-8 text": "Uma vista emprestada sobre texto UTF-8",
    "It does not own the characters; it points at text that lives somewhere else.":
        "Não é dona dos caracteres; aponta para texto que vive noutro sítio.",
    "How many immutable borrows can exist at once?":
        "Quantos empréstimos imutáveis podem existir ao mesmo tempo?",
    "Only one": "Só um",
    "Two at most": "Dois no máximo",
    "Read-only borrows do not conflict, so many can point at the same value.":
        "Os empréstimos só de leitura não entram em conflito, por isso muitos podem apontar para o mesmo valor.",
    "What happens when you take a mutable borrow while another borrow exists?":
        "O que acontece quando tomas um empréstimo mutável enquanto existe outro empréstimo?",
    "Both get access": "Os dois têm acesso",
    "The compiler rejects the second borrow": "O compilador recusa o segundo empréstimo",
    "The first borrow ends at run time": "O primeiro empréstimo acaba em execução",
    "Exclusive access is the rule: a &mut cannot coexist with any other borrow of the same value.":
        "O acesso exclusivo é a regra: um &mut não pode coexistir com outro empréstimo do mesmo valor.",
    "What does a lifetime annotation such as 'a describe?":
        "O que descreve uma anotação de tempo de vida como 'a?",
    "How long the value lives at run time": "Quanto tempo o valor vive em execução",
    "The size of the type": "O tamanho do tipo",
    "How long a borrow is valid, for the compiler to check":
        "Quanto tempo um empréstimo é válido, para o compilador verificar",
    "The thread it belongs to": "A thread a que pertence",
    "Annotations connect inputs and outputs; they do not change when anything is dropped.":
        "As anotações ligam entradas e saídas; não mudam quando algo é libertado.",
    "What does Rust do with a function that returns a reference to a local value?":
        "O que faz o Rust com uma função que devolve uma referência a um valor local?",
    "Returns a dangling reference": "Devolve uma referência pendente",
    "Copies the value": "Copia o valor",
    "Leaks the memory": "Deixa a memória perdida",
    "Rejects it at compile time": "Recusa-a na compilação",
    "The local is destroyed at the end of the call, so the compiler refuses the reference.":
        "O local é destruído no fim da chamada, por isso o compilador recusa a referência.",
    "What does Rc<T> provide?": "O que oferece o Rc<T>?",
    "Shared ownership on one thread": "Posse partilhada numa só thread",
    "Thread-safe sharing": "Partilha segura entre threads",
    "A mutable reference": "Uma referência mutável",
    "Stack allocation": "Alocação na pilha",
    "Rc counts owners on a single thread; the count is not atomic, so it cannot cross threads.":
        "O Rc conta donos numa só thread; a contagem não é atómica, por isso não atravessa threads.",
    "When is Arc<T> needed instead of Rc<T>?":
        "Quando é preciso Arc<T> em vez de Rc<T>?",
    "When the value is large": "Quando o valor é grande",
    "When sharing across threads": "Quando se partilha entre threads",
    "When the value is mutable": "Quando o valor é mutável",
    "When there are many owners": "Quando há muitos donos",
    "Arc uses an atomic count, which costs a little more but is safe between threads.":
        "O Arc usa uma contagem atómica, que custa um pouco mais mas é segura entre threads.",
    "What does RefCell<T> move to run time?":
        "O que move o RefCell<T> para a execução?",
    "The garbage collection": "A recolha de lixo",
    "The ownership transfer": "A transferência de posse",
    "The borrow rules": "As regras de empréstimo",
    "The lifetime check": "A verificação de tempos de vida",
    "It checks borrows when the program runs and panics on a violation instead of refusing to compile.":
        "Verifica os empréstimos quando o programa corre e dá panic numa violação, em vez de recusar compilar.",
    "What does Mutex<T> protect?": "O que protege o Mutex<T>?",
    "The stack": "A pilha",
    "The reference count": "A contagem de referências",
    "The data inside it, through a guard": "Os dados lá dentro, através de um guard",
    "Locking gives one thread at a time access to the value, and the guard unlocks when dropped.":
        "O bloqueio dá acesso ao valor a uma thread de cada vez, e o guard desbloqueia quando é libertado.",
    "Where does Box<T> put its value?": "Onde põe o Box<T> o seu valor?",
    "In a register": "Num registo",
    "In the static area": "Na área estática",
    "Box owns a heap allocation and frees it when the box goes out of scope.":
        "O Box é dono de uma alocação no heap e liberta-a quando sai do âmbito.",
    "When are the values of a scope dropped?":
        "Quando são libertados os valores de um âmbito?",
    "At program exit": "Na saída do programa",
    "When the scope ends, usually in reverse order": "Quando o âmbito termina, normalmente pela ordem inversa",
    "When cloned": "Quando são clonados",
    "Never, until collected": "Nunca, até serem recolhidos",
    "Rust calls drop as the scope unwinds, which frees every owned resource deterministically.":
        "O Rust chama o drop ao desenrolar o âmbito, o que liberta cada recurso possuído de forma determinística.",
    "What does a move closure do?": "O que faz uma closure move?",
    "Copies every captured value": "Copia cada valor capturado",
    "Borrows everything mutably": "Empresta tudo de forma mutável",
    "Takes ownership of the values it captures": "Toma posse dos valores que captura",
    "Runs on another thread": "Corre noutra thread",
    "The move keyword transfers the captured variables into the closure.":
        "A palavra-chave move transfere as variáveis capturadas para dentro da closure.",
    "What does clone() do that a move does not?":
        "O que faz o clone() que um movimento não faz?",
    "Transfers ownership": "Transfere a posse",
    "Borrows the value": "Empresta o valor",
    "Frees the original": "Liberta o original",
    "Builds a new copy and keeps the original usable":
        "Constrói uma cópia nova e mantém o original utilizável",
    "Clone is explicit; after it, both values own their own data.":
        "O clone é explícito; depois dele, os dois valores têm os seus próprios dados.",
    "What does &mut guarantee?": "O que garante o &mut?",
    "Exclusive access for the length of the borrow":
        "Acesso exclusivo durante o empréstimo",
    "Shared read access": "Acesso de leitura partilhado",
    "Ownership transfer": "Transferência de posse",
    "That the value is Copy": "Que o valor é Copy",
    "Only one mutable borrow can exist, so no other code reads the value while it changes.":
        "Só pode existir um empréstimo mutável, por isso nenhum outro código lê o valor enquanto ele muda.",
    "What does 'static mean for a reference?":
        "O que significa 'static numa referência?",
    "It can live for the whole program": "Pode viver durante todo o programa",
    "It is read-only": "É só de leitura",
    "It is owned by the function": "É possuída pela função",
    "'static is the longest lifetime; string literals have it because they live in the binary.":
        "'static é o tempo de vida mais longo; os literais de string têm-no porque vivem no binário.",
    "A struct holds a reference. What does the struct need?":
        "Uma struct tem uma referência. De que precisa a struct?",
    "A Box": "Um Box",
    "A clone": "Um clone",
    "A lifetime parameter": "Um parâmetro de tempo de vida",
    "A mutex": "Um mutex",
    "The compiler needs to know how long the reference must stay valid, which the lifetime parameter states.":
        "O compilador precisa de saber quanto tempo a referência tem de ser válida, e é isso que o parâmetro de tempo de vida diz.",
    "What happens when a Vec grows past its capacity?":
        "O que acontece quando um Vec cresce além da sua capacidade?",
    "It fails to compile": "Falha a compilação",
    "It drops the first element": "Liberta o primeiro elemento",
    "It allocates a bigger buffer and moves the elements":
        "Aloca um buffer maior e move os elementos",
    "Growth copies the elements to a new allocation, which is why pointers into a vector do not survive it.":
        "O crescimento copia os elementos para uma alocação nova, e é por isso que os ponteiros para um vetor não sobrevivem.",
    "What does String::from(\"hi\") do?": "O que faz String::from(\"hi\")?",
    "Allocates an owned string on the heap": "Aloca uma string possuída no heap",
    "Creates a borrow of the literal": "Cria um empréstimo do literal",
    "Creates a slice": "Cria uma fatia",
    "The function copies the text into a new, growable buffer that the String owns.":
        "A função copia o texto para um buffer novo e expansível que a String possui.",
    "What does to_owned() do on a &str?": "O que faz o to_owned() num &str?",
    "Borrows the text for longer": "Empresta o texto por mais tempo",
    "Builds an owned String with the same text": "Constrói uma String possuída com o mesmo texto",
    "Frees the text": "Liberta o texto",
    "It copies the characters into a new owned value, which is what allows returning it from a function.":
        "Copia os caracteres para um valor possuído novo, e é isso que permite devolvê-lo de uma função.",
    "What is a slice such as &v[1..3]?": "O que é uma fatia como &v[1..3]?",
    "A new vector with two elements": "Um vetor novo com dois elementos",
    "A copy of the elements": "Uma cópia dos elementos",
    "A borrowed view of part of the collection": "Uma vista emprestada de parte da coleção",
    "A mutable pointer": "Um ponteiro mutável",
    "The slice refers to existing elements and does not copy them.":
        "A fatia refere elementos existentes e não os copia.",
    "Why does Rust not need a garbage collector?":
        "Porque não precisa o Rust de um coletor de lixo?",
    "It collects memory in the background": "Recolhe memória em segundo plano",
    "It never frees memory": "Nunca liberta memória",
    "It uses reference counting only": "Usa só contagem de referências",
    "Ownership frees values at the end of their scope": "A posse liberta os valores no fim do seu âmbito",
    "The compiler knows when each owner dies, so drop runs at a fixed point with no tracing.":
        "O compilador sabe quando cada dono morre, por isso o drop corre num ponto fixo, sem rastreio.",
    "What does Option<T> replace from other languages?":
        "O que substitui o Option<T> de outras linguagens?",
    "Null references": "Referências nulas",
    "Exceptions": "Exceções",
    "Threads": "Threads",
    "Generics": "Genéricos",
    "Option makes absence part of the type, so the compiler forces the code to handle None.":
        "O Option torna a ausência parte do tipo, por isso o compilador obriga o código a tratar o None.",
    "What does unwrap() do on a None?": "O que faz o unwrap() num None?",
    "Returns a default": "Devolve um valor por omissão",
    "Panics and ends the thread": "Dá panic e termina a thread",
    "Compiles to a warning": "Compila com um aviso",
    "unwrap is for cases where the value must exist; match or ? are the safe alternatives.":
        "O unwrap serve para casos em que o valor tem de existir; o match ou o ? são as alternativas seguras.",
    "What is Rc<RefCell<T>> used for?": "Para que serve Rc<RefCell<T>>?",
    "Shared data across threads": "Dados partilhados entre threads",
    "Immutable global data": "Dados globais imutáveis",
    "Shared mutable data on one thread": "Dados mutáveis partilhados numa só thread",
    "Stack-only values": "Valores só na pilha",
    "Rc shares ownership and RefCell allows mutation, both checked at run time.":
        "O Rc partilha a posse e o RefCell permite mutação, ambos verificados em execução.",
    "What does the borrow checker allow with two & references and no mutation?":
        "O que permite o verificador de empréstimos com duas referências & e sem mutação?",
    "Only the first borrow": "Só o primeiro empréstimo",
    "Neither borrow": "Nenhum dos empréstimos",
    "Both borrows at the same time": "Os dois empréstimos ao mesmo tempo",
    "Shared borrows are compatible; the rule only forbids mixing them with a mutable borrow.":
        "Os empréstimos partilhados são compatíveis; a regra só proíbe misturá-los com um empréstimo mutável.",
    "How are the elements of a Vec stored?":
        "Como são guardados os elementos de um Vec?",
    "Contiguously on the heap": "De forma contígua no heap",
    "As separate boxes": "Como caixas separadas",
    "In a linked list": "Numa lista ligada",
    "A Vec owns one heap buffer, so its elements can be indexed and passed as a slice.":
        "Um Vec é dono de um só buffer no heap, por isso os seus elementos podem ser indexados e passados como fatia.",
    "What does the Drop trait add to a type?":
        "O que acrescenta o trait Drop a um tipo?",
    "A copy method": "Um método de cópia",
    "A destructor that runs when the value goes out of scope":
        "Um destrutor que corre quando o valor sai do âmbito",
    "A lifetime bound": "Um limite de tempo de vida",
    "A thread guard": "Um guard de thread",
    "Drop::drop releases whatever the value owns, and the compiler calls it automatically.":
        "O Drop::drop liberta o que o valor possui, e o compilador chama-o automaticamente.",
}
