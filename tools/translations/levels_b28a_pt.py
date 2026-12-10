"""Traducoes do nivel 28 (memoria e tempos de vida): meta, C++ e C#."""

STRINGS = {
    # ---- nivel 28: meta ----
    "Memory & Lifetimes": "Memória e Tempos de Vida",
    "How values live in memory: references, copies, ownership and lifetime. The questions are written for each language, because the same idea has different rules in Python, C#, Java, C++ and Rust. A theory level by design: the judge runs one program at a time, so the ideas come first here.":
        "Como os valores vivem na memória: referências, cópias, posse e tempo de vida. As perguntas estão escritas por linguagem, porque a mesma ideia tem regras diferentes em Python, C#, Java, C++ e Rust. É um nível de teoria por desenho: o juiz corre um programa de cada vez, por isso as ideias vêm primeiro.",

    # ---- C++ ----
    "What does assigning one object to another do in C++ by default?":
        "O que faz atribuir um objeto a outro em C++, por omissão?",
    "Copies the value, member by member": "Copia o valor, membro a membro",
    "Shares the same object": "Partilha o mesmo objeto",
    "Moves the object": "Move o objeto",
    "Raises an error": "Dá um erro",
    "C++ gives value semantics: the target receives its own copy built by the copy assignment.":
        "O C++ dá semântica de valor: o destino recebe a sua própria cópia, construída pela atribuição de cópia.",
    "When is the copy constructor called?":
        "Quando é chamado o construtor de cópia?",
    "On every assignment": "Em todas as atribuições",
    "When a new object is built from another of the same type":
        "Quando um novo objeto é construído a partir de outro do mesmo tipo",
    "Only with new": "Só com new",
    "Only for arrays": "Só para arrays",
    "Passing by value or initialising from another object uses the copy constructor, not assignment.":
        "Passar por valor ou inicializar a partir de outro objeto usa o construtor de cópia, não a atribuição.",
    "What is the Rule of Three?": "O que é a Regra dos Três?",
    "Three objects per class": "Três objetos por classe",
    "Every class needs three methods": "Todas as classes precisam de três métodos",
    "If you write one of destructor, copy constructor or copy assignment, write all three":
        "Se escreveres um de destrutor, construtor de cópia ou atribuição de cópia, escreve os três",
    "Three copies per call": "Três cópias por chamada",
    "Managing one resource in any of them usually means the other two also need custom behaviour.":
        "Gerir um recurso em qualquer deles significa normalmente que os outros dois também precisam de comportamento próprio.",
    "What is the Rule of Five?": "O que é a Regra dos Cinco?",
    "Five members per class": "Cinco membros por classe",
    "Five copies per program": "Cinco cópias por programa",
    "Five levels of inheritance": "Cinco níveis de herança",
    "The Rule of Three plus the move constructor and move assignment":
        "A Regra dos Três mais o construtor de movimento e a atribuição de movimento",
    "Move operations join the set once a class manages a resource that can be transferred.":
        "As operações de movimento juntam-se ao conjunto quando uma classe gere um recurso que pode ser transferido.",
    "What does a move constructor do?": "O que faz um construtor de movimento?",
    "Takes the resource from the source instead of copying it":
        "Tira o recurso à origem em vez de o copiar",
    "Copies every member twice": "Copia cada membro duas vezes",
    "Frees the source at once": "Liberta a origem de imediato",
    "Creates a shared pointer": "Cria um ponteiro partilhado",
    "The new object steals the buffer or handle, and the source is left valid but empty.":
        "O novo objeto rouba o buffer ou o handle, e a origem fica válida mas vazia.",
    "What does std::move actually do?": "O que faz o std::move na realidade?",
    "Moves the bytes": "Move os bytes",
    "Casts the expression to an rvalue reference": "Converte a expressão numa referência a rvalue",
    "Frees the object": "Liberta o objeto",
    "Copies the object": "Copia o objeto",
    "std::move is a cast; the move itself happens when a move constructor or assignment uses the result.":
        "O std::move é um cast; o movimento acontece quando um construtor ou atribuição de movimento usa o resultado.",
    "What is RAII?": "O que é RAII?",
    "Running code at random times": "Correr código em momentos aleatórios",
    "Allocating memory by hand": "Alocar memória à mão",
    "Tying a resource to the lifetime of an object": "Ligar um recurso ao tempo de vida de um objeto",
    "Reference counting at run time": "Contagem de referências em execução",
    "The constructor acquires and the destructor releases, so every path out of the scope cleans up.":
        "O construtor adquire e o destrutor liberta, por isso todos os caminhos de saída do âmbito limpam.",
    "How many owners can a unique_ptr have?": "Quantos donos pode ter um unique_ptr?",
    "As many as needed": "Quantos forem precisos",
    "unique_ptr cannot be copied, only moved, which keeps a single owner responsible for the delete.":
        "O unique_ptr não pode ser copiado, só movido, o que mantém um só dono responsável pelo delete.",
    "What does shared_ptr count?": "O que conta o shared_ptr?",
    "How many shared_ptr instances own the object":
        "Quantas instâncias de shared_ptr são donas do objeto",
    "How many raw pointers exist": "Quantos ponteiros simples existem",
    "The object's bytes": "Os bytes do objeto",
    "Number of threads": "O número de threads",
    "The object is destroyed when the last shared_ptr that owns it goes away.":
        "O objeto é destruído quando o último shared_ptr que o possui desaparece.",
    "Why use weak_ptr with shared_ptr?":
        "Porque usar weak_ptr com shared_ptr?",
    "To copy the object": "Para copiar o objeto",
    "To break reference cycles and observe without owning":
        "Para quebrar ciclos de referências e observar sem possuir",
    "To lock the object": "Para bloquear o objeto",
    "To free it early": "Para o libertar cedo",
    "A weak_ptr does not raise the count, so a cycle of strong pointers can still be destroyed.":
        "Um weak_ptr não aumenta a contagem, por isso um ciclo de ponteiros fortes ainda pode ser destruído.",
    "What ownership does a raw pointer express?":
        "Que posse exprime um ponteiro simples?",
    "Exclusive ownership": "Posse exclusiva",
    "Shared ownership": "Posse partilhada",
    "Temporary ownership": "Posse temporária",
    "A raw pointer says nothing about who must delete; the smart pointers carry that information.":
        "Um ponteiro simples não diz quem tem de apagar; são os ponteiros inteligentes que trazem essa informação.",
    "What must a C++ reference bind to?": "A que tem de se ligar uma referência em C++?",
    "Null": "Nulo",
    "A type name": "Um nome de tipo",
    "A temporary array only": "Só a um array temporário",
    "An existing object": "A um objeto existente",
    "A reference is an alias and cannot be rebound, which is why it must start from something real.":
        "Uma referência é um alias e não pode ser religada, e é por isso que tem de começar em algo real.",
    "What is a dangling pointer?": "O que é um ponteiro pendente?",
    "One that points at memory already freed": "Um que aponta para memória já libertada",
    "One that is null": "Um que é nulo",
    "One to the stack": "Um que aponta para a pilha",
    "One with a const type": "Um com tipo const",
    "The address remains, but the object is gone, so reading through it is undefined behaviour.":
        "O endereço fica, mas o objeto desapareceu, por isso ler através dele é comportamento indefinido.",
    "When does a local object on the stack die?":
        "Quando morre um objeto local na pilha?",
    "When the program ends": "Quando o programa termina",
    "When the enclosing block ends": "Quando o bloco que o contém termina",
    "When it is copied": "Quando é copiado",
    "When delete is called": "Quando se chama delete",
    "Scope controls lifetime for automatic objects, and the destructor runs at the closing brace.":
        "O âmbito controla o tempo de vida dos objetos automáticos, e o destrutor corre na chaveta de fecho.",
    "What does new do that malloc does not?":
        "O que faz o new que o malloc não faz?",
    "Reserves memory faster": "Reserva memória mais depressa",
    "Zeroes the memory": "Põe a memória a zero",
    "Runs the constructor": "Corre o construtor",
    "Frees itself": "Liberta-se a si próprio",
    "new allocates and then constructs; malloc only returns raw bytes.":
        "O new aloca e depois constrói; o malloc só devolve bytes crus.",
    "Which delete matches an array created with new[]?":
        "Que delete corresponde a um array criado com new[]?",
    "The array form runs the destructor of every element, so the two forms cannot be mixed.":
        "A forma de array corre o destrutor de cada elemento, por isso as duas formas não se podem misturar.",
    "What does std::string do when it is copied?":
        "O que faz o std::string quando é copiado?",
    "Owns and copies its characters": "Possui e copia os seus caracteres",
    "Shares its buffer with the source": "Partilha o buffer com a origem",
    "Points at a literal": "Aponta para um literal",
    "std::string manages its own buffer, so a copy is an independent sequence of characters.":
        "O std::string gere o seu próprio buffer, por isso uma cópia é uma sequência de caracteres independente.",
    "Why take a parameter as const&?": "Porque receber um parâmetro como const&?",
    "To allow changes": "Para permitir mudanças",
    "To avoid a copy without allowing changes": "Para evitar uma cópia sem permitir mudanças",
    "To move the argument": "Para mover o argumento",
    "To store it on the stack": "Para o guardar na pilha",
    "A const reference reads the caller's object directly and refuses modification through that name.":
        "Uma referência constante lê o objeto de quem chama diretamente e recusa modificações por esse nome.",
    "What does string_view own?": "O que possui o string_view?",
    "Its own buffer": "O seu próprio buffer",
    "A shared pointer": "Um ponteiro partilhado",
    "Nothing: it is a view over someone else's characters":
        "Nada: é uma vista sobre caracteres de outra pessoa",
    "A copy of the string": "Uma cópia da string",
    "It is cheap to copy, but it must not outlive the text it points at.":
        "É barato de copiar, mas não pode sobreviver ao texto para que aponta.",
    "What happens to pointers into a vector when it reallocates?":
        "O que acontece aos ponteiros para um vector quando ele realoca?",
    "They are updated automatically": "São atualizados automaticamente",
    "They stay valid": "Ficam válidos",
    "They become null": "Ficam nulos",
    "They become invalid": "Ficam inválidos",
    "Growth moves the elements to new memory, so old addresses no longer point at them.":
        "O crescimento move os elementos para memória nova, por isso os endereços antigos deixam de apontar para eles.",
    "Why call vector::reserve before many push_backs?":
        "Porque chamar vector::reserve antes de muitos push_back?",
    "To avoid repeated reallocation": "Para evitar realocações repetidas",
    "To sort the elements": "Para ordenar os elementos",
    "To free memory": "Para libertar memória",
    "To make it read-only": "Para o tornar só de leitura",
    "Reserving the final size keeps the elements in one buffer and avoids copies during growth.":
        "Reservar o tamanho final mantém os elementos num só buffer e evita cópias durante o crescimento.",
    "How is emplace_back different from push_back?":
        "Como difere o emplace_back do push_back?",
    "It copies faster": "Copia mais depressa",
    "It constructs the element in place from the arguments":
        "Constrói o elemento no local a partir dos argumentos",
    "It stores a pointer": "Guarda um ponteiro",
    "It sorts the vector": "Ordena o vector",
    "emplace_back builds the object directly in the vector's storage, skipping a temporary.":
        "O emplace_back constrói o objeto diretamente no armazenamento do vector, sem temporário.",
    "What does copy elision remove?": "O que remove a elisão de cópia?",
    "A destructor call": "Uma chamada ao destrutor",
    "A copy or move that the compiler can skip": "Uma cópia ou movimento que o compilador pode saltar",
    "A type check": "Uma verificação de tipo",
    "Returning a local value can build it directly in the caller's storage, so no copy happens.":
        "Devolver um valor local pode construí-lo diretamente no armazenamento de quem chama, por isso não há cópia.",
    "What does memcpy copy?": "O que copia o memcpy?",
    "Every constructor call": "Todas as chamadas ao construtor",
    "The ownership flags": "Os indicadores de posse",
    "The virtual table by rule": "A tabela virtual por regra",
    "Raw bytes, without knowing the object's structure":
        "Bytes crus, sem conhecer a estrutura do objeto",
    "memcpy is a shallow byte copy; copying objects with pointers this way duplicates addresses, not resources.":
        "O memcpy é uma cópia rasa de bytes; copiar assim objetos com ponteiros duplica endereços, não recursos.",
    "In what order are local objects destroyed?":
        "Em que ordem são destruídos os objetos locais?",
    "Reverse order of construction": "Pela ordem inversa da construção",
    "Declaration order": "Pela ordem de declaração",
    "Only the last one": "Só o último",
    "The scope unwinds backwards, so the most recently built object is destroyed first.":
        "O âmbito desenrola para trás, por isso o objeto construído mais recentemente é destruído primeiro.",
    "Why does a base class with virtual methods need a virtual destructor?":
        "Porque é que uma classe base com métodos virtuais precisa de destrutor virtual?",
    "So it can be copied": "Para poder ser copiada",
    "So delete through a base pointer destroys the full object":
        "Para o delete através de um ponteiro à base destruir o objeto todo",
    "So it can be moved": "Para poder ser movida",
    "So it uses less memory": "Para usar menos memória",
    "Without it, deleting through the base pointer runs only the base destructor, leaking the derived part.":
        "Sem ele, apagar através do ponteiro à base corre só o destrutor da base e perde a parte derivada.",
    "What does a unique_ptr refuse to do?": "O que o unique_ptr recusa fazer?",
    "Be moved": "Ser movido",
    "Be reset": "Ser reiniciado",
    "Be copied": "Ser copiado",
    "Be null": "Ser nulo",
    "Copying would create two owners, so only move is allowed.":
        "Copiar criaria dois donos, por isso só o movimento é permitido.",
    "What does shared_ptr guarantee between threads?":
        "O que garante o shared_ptr entre threads?",
    "The object is immutable": "O objeto é imutável",
    "The object is locked": "O objeto está bloqueado",
    "The pointer is constant": "O ponteiro é constante",
    "Its reference count is updated safely": "A sua contagem de referências é atualizada com segurança",
    "The count is atomic, but the object it points at still needs its own synchronisation.":
        "A contagem é atómica, mas o objeto apontado ainda precisa da sua própria sincronização.",
    "How are the elements of a std::vector stored?":
        "Como são guardados os elementos de um std::vector?",
    "Contiguously in memory": "De forma contígua na memória",
    "As a linked list": "Como uma lista ligada",
    "On the stack": "Na pilha",
    "In separate blocks": "Em blocos separados",
    "A vector keeps one block of memory, which is why it can be indexed and passed to code that expects an array.":
        "Um vector guarda um só bloco de memória, e é por isso que pode ser indexado e passado a código que espera um array.",
    "What happens when a destructor is not virtual and you delete through a base pointer?":
        "O que acontece quando um destrutor não é virtual e apagas através de um ponteiro à base?",
    "Both destructors run": "Os dois destrutores correm",
    "Undefined behaviour: the derived destructor may not run":
        "Comportamento indefinido: o destrutor derivado pode não correr",
    "The object is not freed": "O objeto não é libertado",
    "A compile error is raised": "Dá-se um erro de compilação",
    "The compiler calls the destructor it sees in the static type, so the derived part can be skipped.":
        "O compilador chama o destrutor que vê no tipo estático, por isso a parte derivada pode ser saltada.",

    # ---- C# ----
    "What happens when you assign one struct variable to another?":
        "O que acontece quando atribuis uma variável struct a outra?",
    "The values are copied": "Os valores são copiados",
    "Both names point to one object": "Os dois nomes apontam para um objeto",
    "The struct becomes read-only": "A struct fica só de leitura",
    "The assignment is refused": "A atribuição é recusada",
    "A struct is a value type, so assignment copies the whole value into the new variable.":
        "Uma struct é um tipo de valor, por isso a atribuição copia o valor todo para a nova variável.",
    "What happens when you assign one class variable to another?":
        "O que acontece quando atribuis uma variável de classe a outra?",
    "The object is cloned": "O objeto é clonado",
    "Both names point to the same object": "Os dois nomes apontam para o mesmo objeto",
    "The object is copied field by field": "O objeto é copiado campo a campo",
    "A class is a reference type; assignment copies the reference, not the object.":
        "Uma classe é um tipo de referência; a atribuição copia a referência, não o objeto.",
    "What does it mean that string is immutable in C#?":
        "O que significa que a string é imutável em C#?",
    "It can only be read once": "Só pode ser lida uma vez",
    "It is stored on the stack": "É guardada na pilha",
    "Its value cannot change after it is created": "O seu valor não pode mudar depois de criada",
    "It cannot be null": "Não pode ser nula",
    "Every operation that looks like a change returns a new string and leaves the original untouched.":
        "Cada operação que parece uma mudança devolve uma nova string e deixa a original intacta.",
    "What does == compare for two string variables?":
        "O que compara o == em duas variáveis string?",
    "Their addresses": "Os seus endereços",
    "Their lengths": "Os seus comprimentos",
    "Their hash codes": "Os seus códigos de hash",
    "Their text": "O seu texto",
    "string overloads == to compare content, so two separate strings with the same text are equal.":
        "A string sobrecarrega o == para comparar conteúdo, por isso duas strings separadas com o mesmo texto são iguais.",
    "What does ReferenceEquals compare?": "O que compara o ReferenceEquals?",
    "Whether both variables point to the same object":
        "Se as duas variáveis apontam para o mesmo objeto",
    "Whether the values are equal": "Se os valores são iguais",
    "Whether the types match": "Se os tipos coincidem",
    "Whether the objects are null": "Se os objetos são nulos",
    "ReferenceEquals ignores overloads and asks the runtime for identity.":
        "O ReferenceEquals ignora sobrecargas e pede ao runtime a identidade.",
    "What is boxing?": "O que é boxing?",
    "Copying a reference type": "Copiar um tipo de referência",
    "Wrapping a value type in an object": "Envolver um tipo de valor num objeto",
    "Freeing heap memory": "Libertar memória do heap",
    "Casting to a string": "Converter para string",
    "Boxing moves the value into an object on the heap; unboxing copies it back out.":
        "O boxing põe o valor num objeto no heap; o unboxing copia-o de volta.",
    "What does unboxing require?": "O que exige o unboxing?",
    "Any numeric type": "Qualquer tipo numérico",
    "A cast to object": "Um cast para object",
    "The exact value type that was boxed": "O tipo de valor exato que foi encaixado",
    "A checked block": "Um bloco checked",
    "Unboxing an int as a long fails at run time, because the box holds an int.":
        "Fazer unboxing de um int como long falha em execução, porque a caixa tem um int.",
    "What does the ref modifier let a method do?":
        "O que deixa o modificador ref um método fazer?",
    "Copy the argument": "Copiar o argumento",
    "Make the argument read-only": "Tornar o argumento só de leitura",
    "Delay the call": "Atrasar a chamada",
    "Change the caller's variable": "Mudar a variável de quem chama",
    "ref passes the variable itself, so assignments inside the method are visible outside.":
        "O ref passa a própria variável, por isso as atribuições dentro do método vêem-se fora.",
    "What must an out parameter be before the method returns?":
        "O que tem de ser um parâmetro out antes de o método retornar?",
    "The compiler requires the method to write the out parameter on every path.":
        "O compilador exige que o método escreva o parâmetro out em todos os caminhos.",
    "What does the in modifier mean for a parameter?":
        "O que significa o modificador in num parâmetro?",
    "Copied into the method": "Copiado para dentro do método",
    "Passed by reference and read-only": "Passado por referência e só de leitura",
    "Returned to the caller": "Devolvido a quem chama",
    "Stored on the heap": "Guardado no heap",
    "in avoids the copy of a large struct while forbidding the method from changing it.":
        "O in evita a cópia de uma struct grande e proíbe o método de a mudar.",
    "Are arrays in C# value types or reference types?":
        "Os arrays em C# são tipos de valor ou de referência?",
    "Value types": "Tipos de valor",
    "Both, depending on size": "Ambos, conforme o tamanho",
    "Reference types": "Tipos de referência",
    "An array variable holds a reference to an object on the heap, so passing it shares the same elements.":
        "Uma variável de array guarda uma referência a um objeto no heap, por isso passá-la partilha os mesmos elementos.",
    "Which generations does the .NET garbage collector use?":
        "Que gerações usa o coletor de lixo do .NET?",
    "1 and 2 only": "Só 1 e 2",
    "0 to 5": "0 a 5",
    "It has no generations": "Não tem gerações",
    "0, 1 and 2": "0, 1 e 2",
    "New objects start in generation 0; survivors are promoted, and long-lived objects end in generation 2.":
        "Os objetos novos começam na geração 0; os sobreviventes são promovidos e os duradouros acabam na geração 2.",
    "What does the using statement guarantee?":
        "O que garante a instrução using?",
    "Dispose is called when the block ends": "O Dispose é chamado quando o bloco termina",
    "The object is freed at once": "O objeto é libertado de imediato",
    "The object is copied": "O objeto é copiado",
    "using calls Dispose even when an exception leaves the block, which releases files and connections.":
        "O using chama o Dispose mesmo quando uma exceção sai do bloco, o que liberta ficheiros e ligações.",
    "When does a finalizer run?": "Quando corre um finalizador?",
    "As soon as the object is unused": "Logo que o objeto deixa de ser usado",
    "At a time the garbage collector chooses": "Num momento escolhido pelo coletor de lixo",
    "When the program starts": "Quando o programa arranca",
    "Finalizers are non-deterministic, so they cannot protect scarce resources; IDisposable is for that.":
        "Os finalizadores não são determinísticos, por isso não protegem recursos escassos; o IDisposable serve para isso.",
    "What does a WeakReference allow?":
        "O que permite uma WeakReference?",
    "Copying an object": "Copiar um objeto",
    "Locking an object": "Bloquear um objeto",
    "Reading an object without keeping it alive": "Ler um objeto sem o manter vivo",
    "Extending its lifetime": "Estender o seu tempo de vida",
    "The target can be collected; the reference reports success only while the object still exists.":
        "O alvo pode ser recolhido; a referência só indica sucesso enquanto o objeto existir.",
    "What is Span<T> in C#?": "O que é Span<T> em C#?",
    "A growable list": "Uma lista que cresce",
    "A thread-safe collection": "Uma coleção thread-safe",
    "A serialized buffer": "Um buffer serializado",
    "A view over contiguous memory that does not allocate":
        "Uma vista sobre memória contígua que não aloca",
    "Span points at existing memory, such as an array slice, and stays on the stack.":
        "O Span aponta para memória existente, como uma fatia de array, e fica na pilha.",
    "Where does stackalloc put its memory?":
        "Onde põe o stackalloc a sua memória?",
    "In a memory-mapped file": "Num ficheiro mapeado em memória",
    "In the large object heap": "No heap de objetos grandes",
    "stackalloc reserves stack memory that disappears when the method returns.":
        "O stackalloc reserva memória da pilha que desaparece quando o método retorna.",
    "When can a readonly field be assigned?":
        "Quando pode um campo readonly ser atribuído?",
    "At any time": "Em qualquer momento",
    "In the constructor of its class": "No construtor da sua classe",
    "Only in a static method": "Só num método estático",
    "The field is fixed after construction, although the object it refers to may still change.":
        "O campo fica fixo depois da construção, embora o objeto a que se refere possa mudar.",
    "How is const different from readonly?":
        "Como difere o const do readonly?",
    "const can change at run time": "O const pode mudar em execução",
    "readonly only works on strings": "O readonly só funciona com strings",
    "const is fixed at compile time and copied into callers":
        "O const fica fixo na compilação e é copiado para quem chama",
    "A const is substituted into every use; readonly keeps one value per object, set in the constructor.":
        "O const é substituído em cada uso; o readonly guarda um valor por objeto, definido no construtor.",
    "How does a record compare with ==?":
        "Como compara um record com o ==?",
    "By reference": "Por referência",
    "By hash code only": "Só pelo código de hash",
    "It has no ==": "Não tem ==",
    "By value, using its fields": "Por valor, usando os seus campos",
    "Records generate value equality, so two records with the same fields are equal.":
        "Os records geram igualdade por valor, por isso dois records com os mesmos campos são iguais.",
    "What happens when you copy a record struct?":
        "O que acontece quando copias uma record struct?",
    "The value is copied, as with any struct": "O valor é copiado, como em qualquer struct",
    "Both variables share one object": "As duas variáveis partilham um objeto",
    "The copy is refused": "A cópia é recusada",
    "Only the first field is copied": "Só o primeiro campo é copiado",
    "A record struct is still a value type; the generated equality does not change how assignment works.":
        "Uma record struct continua a ser um tipo de valor; a igualdade gerada não muda a forma da atribuição.",
    "Why does StringBuilder reduce allocations?":
        "Porque é que o StringBuilder reduz as alocações?",
    "It appends into one buffer instead of building a string per step":
        "Acrescenta num só buffer em vez de construir uma string por passo",
    "It writes to disk": "Escreve no disco",
    "It uses the stack": "Usa a pilha",
    "Repeated string concatenation creates a new string each time, while StringBuilder grows a single buffer.":
        "A concatenação repetida de strings cria uma string nova de cada vez; o StringBuilder faz crescer um só buffer.",
    "What is the difference between List<T>.Count and Capacity?":
        "Qual é a diferença entre List<T>.Count e Capacity?",
    "They are always equal": "São sempre iguais",
    "Capacity is the maximum ever allowed": "Capacity é o máximo alguma vez permitido",
    "Count is the elements in use, Capacity is the space reserved":
        "Count são os elementos em uso; Capacity é o espaço reservado",
    "Count is the bytes used": "Count são os bytes usados",
    "The list grows its capacity in blocks, so Capacity can be larger than the number of elements.":
        "A lista faz crescer a capacidade em blocos, por isso Capacity pode ser maior do que o número de elementos.",
    "How deep does Array.Clone copy?": "Até que profundidade copia o Array.Clone?",
    "All levels": "Todos os níveis",
    "Zero levels": "Zero níveis",
    "Only value types": "Só tipos de valor",
    "One level, so reference elements stay shared":
        "Um nível, por isso os elementos de referência ficam partilhados",
    "A cloned array is new, but each element still refers to the same object as before.":
        "O array clonado é novo, mas cada elemento continua a referir o mesmo objeto de antes.",
    "Why is calling GC.Collect by hand usually a bad idea?":
        "Porque é que chamar GC.Collect à mão é normalmente má ideia?",
    "It forces a full collection and disturbs the tuned generations":
        "Força uma recolha completa e perturba as gerações afinadas",
    "It frees objects still in use": "Liberta objetos ainda em uso",
    "It deletes the stack": "Apaga a pilha",
    "It disables finalizers": "Desativa os finalizadores",
    "The collector already balances cost and memory; forcing it usually makes the program slower.":
        "O coletor já equilibra custo e memória; forçá-lo costuma tornar o programa mais lento.",
    "How does a lambda capture a local variable?":
        "Como captura um lambda uma variável local?",
    "By copying the value": "Copiando o valor",
    "By reference, through a generated closure class":
        "Por referência, através de uma classe de closure gerada",
    "It cannot capture locals": "Não pode capturar locais",
    "By moving it to the heap as a copy": "Movendo-a para o heap como cópia",
    "The closure holds the variable, so a later change is visible when the lambda runs.":
        "A closure guarda a variável, por isso uma mudança posterior vê-se quando o lambda corre.",
    "In a foreach loop, how many variables does the closure capture?":
        "Num ciclo foreach, quantas variáveis captura a closure?",
    "One for the whole loop": "Uma para o ciclo todo",
    "One per thread": "Uma por thread",
    "One per iteration since C# 5": "Uma por iteração desde o C# 5",
    "Since C# 5 the iteration variable is fresh each time, so lambdas keep the value of their own iteration.":
        "Desde o C# 5 a variável de iteração é nova de cada vez, por isso os lambdas guardam o valor da sua iteração.",
    "What does the lock statement protect?": "O que protege a instrução lock?",
    "The object's fields automatically": "Os campos do objeto automaticamente",
    "The whole process": "O processo todo",
    "The heap": "O heap",
    "A block of code, using an object as the gate":
        "Um bloco de código, usando um objeto como portão",
    "lock takes a monitor on the chosen object, so only one thread runs the block at a time.":
        "O lock toma um monitor no objeto escolhido, por isso só uma thread corre o bloco de cada vez.",
    "What does Lazy<T> guarantee?": "O que garante o Lazy<T>?",
    "The value is created once, on first use": "O valor é criado uma vez, no primeiro uso",
    "The value is created on every access": "O valor é criado em cada acesso",
    "The value is shared across processes": "O valor é partilhado entre processos",
    "The value never changes": "O valor nunca muda",
    "Lazy<T> defers construction and, by default, keeps the single instance it builds.":
        "O Lazy<T> adia a construção e, por omissão, guarda a única instância que constrói.",
    "Why is IDisposable preferred over a finalizer for files?":
        "Porque preferir IDisposable a um finalizador para ficheiros?",
    "It runs faster on the stack": "Corre mais depressa na pilha",
    "It releases the handle at a known time": "Liberta o handle num momento conhecido",
    "It avoids the heap": "Evita o heap",
    "It compresses the file": "Comprime o ficheiro",
    "Deterministic cleanup matters for scarce handles; the finalizer only runs when the collector decides.":
        "A limpeza determinística importa nos handles escassos; o finalizador só corre quando o coletor decide.",
}
