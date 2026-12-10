"""Traducoes do nivel 11 (classes e objetos) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 11: meta ----
    "Classes & Objects": "Classes e Objetos",
    "Model the world with your own types: fields, constructors, methods, encapsulation and inheritance.":
        "Modela o mundo com os teus próprios tipos: campos, construtores, métodos, encapsulamento e herança.",
    "Rectangle Class": "Classe Retângulo",
    "Read a width and a height. Create a Rectangle object with them and print its area computed by a method.":
        "Lê uma largura e uma altura. Cria um objeto Rectangle com elas e imprime a área calculada por um método.",
    "The constructor stores the two values in fields.":
        "O construtor guarda os dois valores em campos.",
    "The method multiplies the fields.": "O método multiplica os campos.",
    "Counter Class": "Classe Contador",
    "Read one integer n. Create a Counter, call increment() n times, then print its value.":
        "Lê um inteiro n. Cria um Counter, chama increment() n vezes e imprime o seu valor.",
    "The counter starts at zero.": "O contador começa em zero.",
    "increment() adds one to a field.": "O increment() soma um a um campo.",
    "Best Student": "Melhor Aluno",
    "Read n, then n lines with a name and a score. Print the name of the student with the highest score (the first one wins ties).":
        "Lê n e depois n linhas com um nome e uma nota. Imprime o nome do aluno com a nota mais alta (em caso de empate ganha o primeiro).",
    "Create one object per line and keep the best so far.":
        "Cria um objeto por linha e guarda o melhor até ao momento.",
    "Compare scores as you read.": "Compara as notas enquanto lês.",

    # ---- conceitos ----
    "What is a class?": "O que é uma classe?",
    "A blueprint describing data and behaviour":
        "Um molde que descreve dados e comportamento",
    "A running program": "Um programa em execução",
    "A single variable": "Uma única variável",
    "A file": "Um ficheiro",
    "Objects are built from it.": "Os objetos são construídos a partir dela.",
    "What is an object?": "O que é um objeto?",
    "An instance of a class": "Uma instância de uma classe",
    "A field": "Um campo",
    "A namespace": "Um namespace",
    "Each object has its own state.": "Cada objeto tem o seu próprio estado.",
    "What is a field?": "O que é um campo?",
    "Data stored inside an object": "Dados guardados dentro de um objeto",
    "A type": "Um tipo",
    "Fields hold the object's state.": "Os campos guardam o estado do objeto.",
    "What is a method?": "O que é um método?",
    "A variable": "Uma variável",
    "A function that belongs to a class or object":
        "Uma função que pertence a uma classe ou objeto",
    "It usually works on the object's fields.":
        "Normalmente trabalha sobre os campos do objeto.",
    "What is a constructor?": "O que é um construtor?",
    "A special method that initialises a new object":
        "Um método especial que inicializa um novo objeto",
    "A method that deletes objects": "Um método que apaga objetos",
    "A field with a default value": "Um campo com valor por omissão",
    "A static function": "Uma função estática",
    "The constructor runs when the object is created and leaves the fields in a valid initial state.":
        "O construtor corre quando o objeto é criado e deixa os campos num estado inicial válido.",
    "What does self (Python) or this (C#/Java/C++) refer to?":
        "A que se refere self (Python) ou this (C#/Java/C++)?",
    "The class name": "Ao nome da classe",
    "The current object": "Ao objeto atual",
    "The parent class": "À classe mãe",
    "It lets a method reach its own fields.":
        "Deixa um método chegar aos seus próprios campos.",
    "What is encapsulation?": "O que é encapsulamento?",
    "Making every field public": "Tornar todos os campos públicos",
    "Writing many classes": "Escrever muitas classes",
    "Hiding internals behind a controlled public interface":
        "Esconder os detalhes internos atrás de uma interface pública controlada",
    "Inheriting from a base class": "Herdar de uma classe base",
    "Encapsulation keeps the fields private and exposes behaviour, so the class controls its own state.":
        "O encapsulamento mantém os campos privados e expõe comportamento, por isso a classe controla o seu próprio estado.",
    "What is a property in C#?": "O que é uma propriedade em C#?",
    "A field that is constant": "Um campo constante",
    "A method with no body": "Um método sem corpo",
    "A member that looks like a field but runs get/set accessors":
        "Um membro que parece um campo mas corre acessores get/set",
    "It can validate or compute values.": "Pode validar ou calcular valores.",
    "What is a static member?": "O que é um membro estático?",
    "A member that belongs to the class, not to an object":
        "Um membro que pertence à classe, não a um objeto",
    "A field that never changes": "Um campo que nunca muda",
    "A private method": "Um método privado",
    "There is one copy shared by all objects.":
        "Há uma só cópia partilhada por todos os objetos.",
    "What is inheritance?": "O que é herança?",
    "Copying a class": "Copiar uma classe",
    "A class deriving from another, reusing and extending it":
        "Uma classe que deriva de outra, reutilizando-a e estendendo-a",
    "Making a class static": "Tornar uma classe estática",
    "Creating an instance": "Criar uma instância",
    "The derived class is-a base class.": "A classe derivada é-uma classe base.",
    "What is an interface?": "O que é uma interface?",
    "A class with fields": "Uma classe com campos",
    "A contract listing methods a type must provide":
        "Um contrato que lista os métodos que um tipo tem de ter",
    "A file format": "Um formato de ficheiro",
    "An interface is a list of method signatures: any class can sign the contract with its own implementation.":
        "Uma interface é uma lista de assinaturas de métodos: qualquer classe pode assinar o contrato com a sua implementação.",
    "What is polymorphism?": "O que é polimorfismo?",
    "Many variables": "Muitas variáveis",
    "Many constructors": "Muitos construtores",
    "A class with many fields": "Uma classe com muitos campos",
    "The same call behaving according to the actual type":
        "A mesma chamada comportar-se conforme o tipo real",
    "It is why a base reference can hold a derived object.":
        "É por isso que uma referência à base pode apontar para um objeto derivado.",
    "What is an object's state?": "O que é o estado de um objeto?",
    "The current values of its fields": "Os valores atuais dos seus campos",
    "Its class name": "O nome da sua classe",
    "Its methods": "Os seus métodos",
    "Its file location": "A sua localização no ficheiro",
    "An object's state is the current value of its fields; its methods are the sanctioned way to change it.":
        "O estado de um objeto é o valor atual dos seus campos; os métodos são a forma permitida de o mudar.",
    "What does new do?": "O que faz o new?",
    "Deletes an object": "Apaga um objeto",
    "Allocates and constructs an object, returning a reference":
        "Aloca e constrói um objeto, devolvendo uma referência",
    "Copies a class": "Copia uma classe",
    "Compiles code": "Compila código",
    "The constructor then initialises it.": "O construtor inicializa-o depois.",
    "What is a reference?": "O que é uma referência?",
    "A copy of an object": "Uma cópia de um objeto",
    "A value that points to an object": "Um valor que aponta para um objeto",
    "Several references can share one object.":
        "Várias referências podem partilhar um objeto.",
    "Can two references point to the same object?":
        "Duas referências podem apontar para o mesmo objeto?",
    "Only through function calls": "Só através de chamadas de função",
    "Yes - changes are seen through both": "Sim — as mudanças vêem-se nas duas",
    "Two references can name the same object: a change through one name is visible through the other.":
        "Duas referências podem nomear o mesmo objeto: uma mudança por um nome vê-se pelo outro.",
    "What does == compare for Java objects without an equals override?":
        "O que compara o == em objetos de Java sem equals redefinido?",
    "The references (same object), not the contents":
        "As referências (o mesmo objeto), não o conteúdo",
    "The field values": "Os valores dos campos",
    "The hash codes": "Os códigos de hash",
    "The lengths": "Os comprimentos",
    "Use equals() for content equality.": "Usa equals() para igualdade de conteúdo.",
    "What is the difference between a value type and a reference type?":
        "Qual é a diferença entre um tipo de valor e um tipo de referência?",
    "Value types are faster always": "Os tipos de valor são sempre mais rápidos",
    "A value type is copied, a reference type shares the object":
        "Um tipo de valor é copiado; um tipo de referência partilha o objeto",
    "Reference types cannot be null": "Os tipos de referência não podem ser null",
    "int is a value type, objects usually references.":
        "O int é um tipo de valor; os objetos são normalmente referências.",
    "What is a default constructor?": "O que é um construtor por omissão?",
    "A constructor with all defaults": "Um construtor com todos os valores por omissão",
    "A static constructor": "Um construtor estático",
    "A parameterless constructor, generated when none is declared":
        "Um construtor sem parâmetros, gerado quando não se declara nenhum",
    "A private one": "Um privado",
    "Writing any constructor removes the generated one.":
        "Escrever qualquer construtor remove o gerado.",
    "What happens if you declare no constructor at all?":
        "O que acontece se não declarares construtor nenhum?",
    "The class cannot be instantiated": "A classe não pode ser instanciada",
    "One with all fields required": "Um em que todos os campos são obrigatórios",
    "Instantiation fails at runtime": "A instanciação falha em execução",
    "A default parameterless one is provided":
        "É fornecido um por omissão, sem parâmetros",
    "With no constructor declared, the compiler adds a parameterless one - convenient for simple classes.":
        "Sem construtor declarado, o compilador acrescenta um sem parâmetros — prático para classes simples.",
    "What is a destructor for?": "Para que serve um destrutor?",
    "Releasing resources when an object dies":
        "Libertar recursos quando um objeto morre",
    "Creating objects": "Criar objetos",
    "Copying objects": "Copiar objetos",
    "Sorting fields": "Ordenar campos",
    "C++ runs it deterministically; others rely on the GC.":
        "O C++ corre-o de forma determinística; os outros apoiam-se no GC.",
    "What is composition?": "O que é composição?",
    "A class inheriting another": "Uma classe que herda outra",
    "One object containing another": "Um objeto que contém outro",
    "A static method": "Um método estático",
    "Overloading": "Sobrecarga",
    "Composition means has-a: one object owns another instead of inheriting from it.":
        "Composição significa tem-um: um objeto possui outro em vez de herdar dele.",
    "What does dereferencing a null pointer do?":
        "O que faz desreferenciar um ponteiro nulo?",
    "A missing file": "Um ficheiro em falta",
    "A bad number": "Um número inválido",
    "A division by zero": "Uma divisão por zero",
    "A null dereference is undefined behaviour in C++: check the pointer before following it.":
        "Desreferenciar um nulo é comportamento indefinido em C++: verifica o ponteiro antes de o seguir.",
    "What is the difference between overloading and overriding?":
        "Qual é a diferença entre sobrecarga e redefinição?",
    "They are the same": "São a mesma coisa",
    "Overloading needs inheritance": "A sobrecarga precisa de herança",
    "Overriding is only in C++": "A redefinição só existe em C++",
    "Overloading: same name, different parameters; overriding: same signature in a subclass":
        "Sobrecarga: mesmo nome, parâmetros diferentes; redefinição: mesma assinatura numa subclasse",
    "One is resolved by arguments, the other by the object type.":
        "Uma resolve-se pelos argumentos, a outra pelo tipo do objeto.",

    # ---- C++ ----
    "What is the only difference between class and struct in C++?":
        "Qual é a única diferença entre class e struct em C++?",
    "Default access: class is private, struct is public":
        "O acesso por omissão: class é privado, struct é público",
    "struct cannot have methods": "struct não pode ter métodos",
    "class cannot have constructors": "class não pode ter construtores",
    "struct has no inheritance": "struct não tem herança",
    "Both can have methods, constructors and inheritance; only the default access level differs.":
        "Ambos podem ter métodos, construtores e herança; só o nível de acesso por omissão difere.",
    "When do you use . and when -> ?": "Quando usas . e quando -> ?",
    "-> on objects": "-> em objetos",
    ". on objects, -> through pointers": ". em objetos, -> através de ponteiros",
    "Always .": "Sempre .",
    "Always ->": "Sempre ->",
    "Use . on an object and -> through a pointer: p->x means (*p).x.":
        "Usa . num objeto e -> através de um ponteiro: p->x significa (*p).x.",
    "Where does a local object like Rectangle r(4, 5); live?":
        "Onde vive um objeto local como Rectangle r(4, 5);?",
    "In a global": "Numa global",
    "On the stack, destroyed at the end of the scope":
        "Na pilha, destruído no fim do âmbito",
    "It must be deleted manually": "Tem de ser apagado à mão",
    "Its destructor runs automatically at scope exit.":
        "O destrutor corre automaticamente na saída do âmbito.",
    "What does new Rectangle(4, 5) return?":
        "O que devolve new Rectangle(4, 5)?",
    "An object copy": "Uma cópia do objeto",
    "A std::shared_ptr to the object": "Um std::shared_ptr para o objeto",
    "A reference": "Uma referência",
    "A pointer that you must delete": "Um ponteiro que tens de apagar",
    "new allocates on the heap and returns a raw pointer; the matching delete frees it.":
        "O new aloca no heap e devolve um ponteiro simples; o delete correspondente liberta-o.",
    "What does the copy constructor do?":
        "O que faz o construtor de cópia?",
    "Initialises an object from another of the same type":
        "Inicializa um objeto a partir de outro do mesmo tipo",
    "Deletes a copy": "Apaga uma cópia",
    "Compares two objects": "Compara dois objetos",
    "Overloads new": "Sobrecarrega o new",
    "It is called on Rectangle b = a;": "É chamado em Rectangle b = a;",
    "What is a constructor initialiser list for?":
        "Para que serve a lista de inicialização de um construtor?",
    "Calling the destructor": "Chamar o destrutor",
    "Initialising members directly when the object is constructed":
        "Inicializar os membros diretamente quando o objeto é construído",
    "Declaring fields": "Declarar campos",
    "Copying the class": "Copiar a classe",
    "Rectangle(int w, int h) : w(w), h(h) {}": "Rectangle(int w, int h) : w(w), h(h) {}",

    # ---- C# ----
    "What is a NullReferenceException?": "O que é uma NullReferenceException?",
    "Using a reference that points to nothing":
        "Usar uma referência que aponta para nada",
    "A reference that points at nothing throws NullReferenceException the moment you touch it - check for null first.":
        "Uma referência que aponta para nada lança NullReferenceException no momento em que a tocas — verifica o null primeiro.",
    "Where must a class declaration go in a C# top-level program?":
        "Onde tem de ficar a declaração de uma classe num programa de topo de C#?",
    "After all the top-level statements": "Depois de todas as instruções de topo",
    "Before them": "Antes delas",
    "Inside main": "Dentro do main",
    "It cannot exist": "Não pode existir",
    "Top-level statements have to come first; the type declaration follows them in the same file.":
        "As instruções de topo têm de vir primeiro; a declaração do tipo vem depois, no mesmo ficheiro.",
    "What does public int Value { get; private set; } allow?":
        "O que permite public int Value { get; private set; }?",
    "Everyone reads and writes": "Todos leem e escrevem",
    "Everyone reads, only the class writes": "Todos leem, só a classe escreve",
    "Only reads inside the class": "Só leituras dentro da classe",
    "Only the class reads and writes": "Só a classe lê e escreve",
    "The getter is public but the setter is private: only the class itself can write the value.":
        "O getter é público mas o setter é privado: só a própria classe pode escrever o valor.",
    "What is a struct compared to a class in C#?":
        "O que é um struct comparado com uma classe em C#?",
    "A reference type": "Um tipo de referência",
    "Always faster": "Sempre mais rápido",
    "A value type copied on assignment": "Um tipo de valor copiado na atribuição",
    "A static type": "Um tipo estático",
    "Arrays of structs are contiguous.": "Os arrays de structs são contíguos.",
    "What does public int X { get; set; } create?":
        "O que cria public int X { get; set; }?",
    "A public field only": "Só um campo público",
    "A method X()": "Um método X()",
    "A hidden field plus a getter and a setter":
        "Um campo escondido mais um getter e um setter",
    "A get/set auto-property generates a hidden backing field plus the two accessors.":
        "Uma auto-propriedade get/set gera um campo de apoio escondido mais os dois acessores.",
    "Why must a class come after the top-level statements in a C# program?":
        "Porque é que uma classe tem de vir depois das instruções de topo num programa de C#?",
    "The compiler requires statements to precede type declarations":
        "O compilador exige que as instruções venham antes das declarações de tipos",
    "Classes are optional": "As classes são opcionais",
    "It is only a style rule": "É só uma regra de estilo",
    "Classes cannot be in the same file": "As classes não podem estar no mesmo ficheiro",
    "Top-level code is wrapped in a generated Main.":
        "O código de topo é envolvido num Main gerado.",
    "What is a record in C#?": "O que é um record em C#?",
    "A type with value equality and generated members":
        "Um tipo com igualdade por valor e membros gerados",
    "A record has value equality and generated ToString, Equals and copying members - handy for immutable data.":
        "Um record tem igualdade por valor e ToString, Equals e cópia gerados — prático para dados imutáveis.",

    # ---- Java ----
    "What is a NullPointerException?": "O que é uma NullPointerException?",
    "Dereferencing a reference that is null": "Desreferenciar uma referência nula",
    "An arithmetic overflow": "Um transbordo aritmético",
    "Java throws NullPointerException when you touch a null reference - check for null before using it.":
        "O Java lança NullPointerException quando tocas numa referência nula — verifica o null antes de a usar.",
    "What must a constructor be named in Java?":
        "Como tem de se chamar um construtor em Java?",
    "Exactly the class name": "Exatamente como a classe",
    "No return type is written either.": "Também não se escreve tipo de retorno.",
    "What does == compare for two Java Strings?":
        "O que compara o == em duas Strings de Java?",
    "The contents": "O conteúdo",
    "The references": "As referências",
    "The hashes": "Os hashes",
    "== compares references, so two equal strings in different objects are not ==; equals compares the contents.":
        "O == compara referências, por isso duas strings iguais em objetos diferentes não são ==; o equals compara o conteúdo.",
    "What does overriding toString() affect?":
        "O que afeta redefinir o toString()?",
    "The hash code": "O código de hash",
    "The class name only": "Só o nome da classe",
    "What System.out.println(obj) shows": "O que System.out.println(obj) mostra",
    "The memory address of the object": "O endereço de memória do objeto",
    "Overriding toString changes the text that println and concatenation produce for the object.":
        "Redefinir o toString muda o texto que o println e a concatenação produzem para o objeto.",
    "Can a Java file contain a non-public second class?":
        "Um ficheiro Java pode ter uma segunda classe não pública?",
    "No, one class per file always": "Não, uma classe por ficheiro sempre",
    "Only inner classes": "Só classes interiores",
    "Only interfaces": "Só interfaces",
    "Yes - one public class per file, others package-private":
        "Sim — uma classe pública por ficheiro, as outras com acesso ao pacote",
    "Main.java can hold class Main and class Rectangle.":
        "Main.java pode ter a classe Main e a classe Rectangle.",
    "What is a static nested class?":
        "O que é uma classe aninhada estática?",
    "A class defined inside another that needs no outer instance":
        "Uma classe definida dentro de outra que não precisa da instância exterior",
    "A class with only static fields": "Uma classe só com campos estáticos",
    "A class that cannot be instantiated": "Uma classe que não pode ser instanciada",
    "An interface": "Uma interface",
    "Useful for small helper types.": "Útil para pequenos tipos auxiliares.",
    "What is an inner class?": "O que é uma classe interior?",
    "A class with private fields": "Uma classe com campos privados",
    "A class declared inside another class": "Uma classe declarada dentro de outra",
    "A subclass": "Uma subclasse",
    "Non-static inner classes keep a reference to the outer instance.":
        "As classes interiores não estáticas guardam uma referência à instância exterior.",

    # ---- Python ----
    "With no constructor declared, the language supplies a parameterless one - convenient for simple classes.":
        "Sem construtor declarado, a linguagem fornece um sem parâmetros — prático para classes simples.",
    "What do you get when you call a method on None?":
        "O que recebes ao chamar um método em None?",
    "An AttributeError": "Uma AttributeError",
    "None has no attributes: calling a method on it raises AttributeError - check for None first.":
        "O None não tem atributos: chamar um método nele lança AttributeError — verifica o None primeiro.",
    "What is __init__ in Python?": "O que é __init__ em Python?",
    "The constructor that runs when an object is created":
        "O construtor que corre quando um objeto é criado",
    "A destructor": "Um destrutor",
    "The first parameter is self.": "O primeiro parâmetro é o self.",
    "How do you create a Dog object from class Dog?":
        "Como crias um objeto Dog a partir da classe Dog?",
    "No new keyword in Python.": "Não há palavra-chave new em Python.",
    "Are fields prefixed with _ really private in Python?":
        "Os campos com _ à frente são mesmo privados em Python?",
    "Yes, strictly": "Sim, estritamente",
    "No - it is a convention, not enforced": "Não — é uma convenção, não é imposta",
    "Only with __": "Só com __",
    "Underscore names are a hint to other programmers, not a lock.":
        "Os nomes com _ são um aviso aos outros programadores, não um cadeado.",
    "What is d.name?": "Quanto é d.name?",
    "The constructor stored the argument in the object.":
        "O construtor guardou o argumento no objeto.",
    "What does isinstance(x, Dog) check?":
        "O que verifica isinstance(x, Dog)?",
    "Whether x is a Dog (or a subclass)": "Se x é um Dog (ou uma subclasse)",
    "Whether x is exactly Dog": "Se x é exatamente Dog",
    "Whether Dog is an instance of x": "Se Dog é uma instância de x",
    "Whether x has a name field": "Se x tem um campo name",
    "isinstance follows the inheritance chain: a subclass instance is also an instance of its base.":
        "O isinstance segue a cadeia de herança: uma instância da subclasse também é instância da base.",
    "What is a @property in Python?": "O que é uma @property em Python?",
    "A field with no value": "Um campo sem valor",
    "A method exposed like an attribute": "Um método exposto como atributo",
    "A class variable": "Uma variável de classe",
    "Access can compute or validate.": "O acesso pode calcular ou validar.",

    # ---- Rust ----
    "Modelling data in Rust: structs, impl blocks, methods, traits and encapsulation.":
        "Modelar dados em Rust: structs, blocos impl, métodos, traits e encapsulamento.",
    "Read a width and a height. Create a Rectangle struct with them and print its area computed by a method.":
        "Lê uma largura e uma altura. Cria uma struct Rectangle com elas e imprime a área calculada por um método.",
    "new is an associated function returning Self.":
        "O new é uma função associada que devolve Self.",
    "area borrows the rectangle with &self.":
        "O area empresta o retângulo com &self.",
    "value starts at zero in new().": "O value começa em zero no new().",
    "increment needs &mut self to change the field.":
        "O increment precisa de &mut self para mudar o campo.",
    "Create one Student per pair and keep the best so far.":
        "Cria um Student por par e guarda o melhor até ao momento.",
    "Use > so the first student wins ties.":
        "Usa > para o primeiro aluno ganhar os empates.",
    "How do you define a struct with two fields?":
        "Como defines uma struct com dois campos?",
    "A struct declaration lists each field with its type.":
        "A declaração de uma struct lista cada campo com o seu tipo.",
    "Where do you define methods for a struct?":
        "Onde defines os métodos de uma struct?",
    "Inside the struct body": "Dentro do corpo da struct",
    "In an impl block": "Num bloco impl",
    "In a trait only": "Só num trait",
    "In main": "No main",
    "impl Point { ... } holds the methods and associated functions of Point.":
        "impl Point { ... } guarda os métodos e as funções associadas de Point.",
    "What does a method with `&self` receive?":
        "O que recebe um método com `&self`?",
    "Ownership of the value": "A posse do valor",
    "A mutable borrow": "Um empréstimo mutável",
    "A shared borrow of the value": "Um empréstimo partilhado do valor",
    "A copy of the struct": "Uma cópia da struct",
    "&self lets the method read the instance without taking ownership.":
        "O &self deixa o método ler a instância sem tomar posse.",
    "What does a method with `&mut self` allow?":
        "O que permite um método com `&mut self`?",
    "Reading only": "Só ler",
    "Consuming the instance": "Consumir a instância",
    "Creating a new type": "Criar um novo tipo",
    "Changing the instance fields": "Mudar os campos da instância",
    "The mutable borrow permits changes that the caller sees after the call.":
        "O empréstimo mutável permite mudanças que quem chama vê depois da chamada.",
    "What does a method with `self` do?":
        "O que faz um método com `self`?",
    "Consumes the instance": "Consome a instância",
    "Borrows the instance": "Empresta a instância",
    "Copies the instance": "Copia a instância",
    "Nothing special": "Nada de especial",
    "Taking self by value moves the instance into the method.":
        "Receber self por valor move a instância para dentro do método.",
    "A function in main": "Uma função no main",
    "A function in an impl block without self":
        "Uma função num bloco impl sem self",
    "A trait method": "Um método de trait",
    "It is called as Type::function() and does not receive an instance.":
        "Chama-se como Type::function() e não recebe uma instância.",
    "What does `Self` mean inside an impl block?":
        "O que significa `Self` dentro de um bloco impl?",
    "The current module": "O módulo atual",
    "The caller": "Quem chama",
    "The type being implemented": "O tipo que está a ser implementado",
    "A generic parameter": "Um parâmetro genérico",
    "Self is an alias for the type that owns the impl block.":
        "Self é um alias para o tipo dono do bloco impl.",
    "How do you create an instance of `struct Point { x: i32, y: i32 }`?":
        "Como crias uma instância de `struct Point { x: i32, y: i32 }`?",
    "Struct literals name every field, although ..other can fill the rest.":
        "Os literais de struct nomeiam cada campo, embora ..other possa preencher o resto.",
    "What is a tuple struct?": "O que é uma tuple struct?",
    "A struct whose fields are positional": "Uma struct com campos posicionais",
    "A struct with named fields": "Uma struct com campos nomeados",
    "A struct with no fields": "Uma struct sem campos",
    "struct Pair(i32, i32) stores fields by position and is used as Pair(1, 2).":
        "struct Pair(i32, i32) guarda os campos por posição e usa-se como Pair(1, 2).",
    "What is a unit struct?": "O que é uma unit struct?",
    "A struct with one field": "Uma struct com um campo",
    "A struct with only methods": "Uma struct só com métodos",
    "An enum": "Um enum",
    "struct Marker; has no data and is useful as a type-level marker.":
        "struct Marker; não tem dados e serve como marcador de tipo.",
    "How do you make a struct printable with `{:?}`?":
        "Como tornas uma struct imprimível com `{:?}`?",
    "impl Print": "impl Print",
    "derive(Display)": "derive(Display)",
    "#[derive(Debug)]": "#[derive(Debug)]",
    "impl fmt::Display only": "Só impl fmt::Display",
    "The Debug derive generates the implementation used by the {:?} formatter.":
        "O derive Debug gera a implementação usada pelo formatador {:?}.",
    "What does the `{:?}` format specifier print?":
        "O que imprime o especificador `{:?}`?",
    "The Display form": "A forma Display",
    "The memory address": "O endereço de memória",
    "The Debug form": "A forma Debug",
    "Debug is meant for developers and is usually derived automatically.":
        "O Debug destina-se aos programadores e costuma ser derivado automaticamente.",
    "What is a trait?": "O que é um trait?",
    "A set of methods that a type can implement":
        "Um conjunto de métodos que um tipo pode implementar",
    "A module": "Um módulo",
    "A trait describes shared behaviour that several types can provide.":
        "Um trait descreve comportamento partilhado que vários tipos podem fornecer.",
    "How do you implement a trait for a type?":
        "Como implementas um trait num tipo?",
    "trait Type impl": "trait Type impl",
    "impl Trait for Type": "impl Trait for Type",
    "Type::trait()": "Type::trait()",
    "derive(Trait)": "derive(Trait)",
    "The impl block names the trait and the type it is implemented for.":
        "O bloco impl nomeia o trait e o tipo em que é implementado.",
    "What is a default method in a trait?":
        "O que é um método por omissão num trait?",
    "A method that cannot be called": "Um método que não pode ser chamado",
    "A method with a body that implementors may override":
        "Um método com corpo que as implementações podem substituir",
    "A static variable": "Uma variável estática",
    "Traits can supply a default body so each type does not have to repeat it.":
        "Os traits podem dar um corpo por omissão para cada tipo não ter de o repetir.",
    "What is a trait bound such as `T: Display`?":
        "O que é um limite de trait como `T: Display`?",
    "A new type": "Um novo tipo",
    "A cast": "Um cast",
    "A restriction that T must implement Display":
        "Uma restrição de que T tem de implementar Display",
    "The bound lets generic code call the methods the trait guarantees.":
        "O limite deixa o código genérico chamar os métodos que o trait garante.",
    "What does `dyn Trait` mean?": "O que significa `dyn Trait`?",
    "A trait object using dynamic dispatch": "Um objeto de trait com despacho dinâmico",
    "A compile-time generic": "Um genérico de tempo de compilação",
    "A trait with no methods": "Um trait sem métodos",
    "A struct": "Uma struct",
    "dyn Trait stores a value behind a pointer and chooses the method at runtime.":
        "dyn Trait guarda um valor atrás de um ponteiro e escolhe o método em execução.",
    "Does Rust support class inheritance?":
        "O Rust suporta herança de classes?",
    "Yes, with extends": "Sim, com extends",
    "No, it uses traits and composition": "Não, usa traits e composição",
    "Only for structs": "Só para structs",
    "Only with dyn": "Só com dyn",
    "Rust has no class hierarchy; behaviour is shared through traits and fields.":
        "O Rust não tem hierarquia de classes; o comportamento partilha-se com traits e campos.",
    "How do you reuse behaviour across types in Rust?":
        "Como reutilizas comportamento entre tipos em Rust?",
    "Inherit from a base class": "Herda de uma classe base",
    "Copy the methods": "Copia os métodos",
    "Implement a shared trait": "Implementa um trait comum",
    "Use a global function only": "Usa só uma função global",
    "A trait gives each type the same interface without inheritance.":
        "Um trait dá a cada tipo a mesma interface sem herança.",
    "What does `pub` change about an item?":
        "O que muda o `pub` num item?",
    "It makes it mutable": "Torna-o mutável",
    "It makes it static": "Torna-o estático",
    "It makes it generic": "Torna-o genérico",
    "It makes the item visible outside its module": "Torna o item visível fora do seu módulo",
    "Without pub an item is private to its module.":
        "Sem pub um item é privado no seu módulo.",
    "What is the default visibility of a struct field?":
        "Qual é a visibilidade por omissão de um campo de struct?",
    "Private to the module": "Privada no módulo",
    "Public": "Pública",
    "Protected": "Protegida",
    "Read-only": "Só de leitura",
    "Fields are private unless marked pub, which is the basis of encapsulation.":
        "Os campos são privados até serem marcados pub, e é essa a base do encapsulamento.",
    "What is the usual name of a constructor in Rust?":
        "Qual é o nome habitual de um construtor em Rust?",
    "create": "create",
    "constructor": "constructor",
    "Type::new() is a convention, not a language rule; it is an associated function.":
        "Type::new() é uma convenção, não uma regra da linguagem; é uma função associada.",
    "What does `#[derive(PartialEq)]` enable?":
        "O que permite `#[derive(PartialEq)]`?",
    "Printing values": "Imprimir valores",
    "Cloning values": "Clonar valores",
    "Comparing values with ==": "Comparar valores com ==",
    "Sorting values": "Ordenar valores",
    "The derive generates the equality implementation for the type.":
        "O derive gera a implementação de igualdade para o tipo.",
    "What is the builder pattern?": "O que é o padrão builder?",
    "Inherit from a base struct": "Herdar de uma struct base",
    "Implement Display": "Implementar Display",
    "Chain setters and finish with a build method":
        "Encadear setters e terminar com um método build",
    "Each setter returns the builder so calls can chain before build produces the value.":
        "Cada setter devolve o builder para as chamadas encadearem antes de o build produzir o valor.",
    "What does implementing `Default` provide?":
        "O que fornece implementar `Default`?",
    "A default() constructor": "Um construtor default()",
    "A debug printer": "Um impressor de debug",
    "An equality check": "Uma verificação de igualdade",
    "A hash": "Um hash",
    "Default::default() builds a value with the type's chosen defaults.":
        "Default::default() constrói um valor com os valores por omissão escolhidos pelo tipo.",
    "What is an enum variant?": "O que é uma variante de enum?",
    "A struct field": "Um campo de struct",
    "One of the possible shapes of an enum": "Uma das formas possíveis de um enum",
    "An enum value is exactly one of its declared variants.":
        "Um valor de enum é exatamente uma das suas variantes declaradas.",
    "Can enum variants carry data?": "As variantes de enum podem trazer dados?",
    "No, only names": "Não, só nomes",
    "Only integers": "Só inteiros",
    "Yes, each variant can have its own fields":
        "Sim, cada variante pode ter os seus campos",
    "Variants may be unit-like, tuple-like or struct-like, each with its own data.":
        "As variantes podem ser do tipo unit, tuple ou struct, cada uma com os seus dados.",
    "What must a method return to support chaining?":
        "O que tem de devolver um método para permitir encadeamento?",
    "A String": "Uma String",
    "Self or &mut Self": "Self ou &mut Self",
    "Returning the receiver lets the next call continue on the same value.":
        "Devolver o recetor deixa a chamada seguinte continuar no mesmo valor.",
    "What does `impl Trait for Type` let callers do?":
        "O que deixa `impl Trait for Type` fazer a quem chama?",
    "Use the trait's methods on values of Type": "Usar os métodos do trait em valores de Type",
    "Create Type without a constructor": "Criar Type sem construtor",
    "Inherit fields": "Herdar campos",
    "Change visibility": "Mudar a visibilidade",
    "The trait becomes part of the type's public behaviour.":
        "O trait passa a fazer parte do comportamento público do tipo.",
    "Hiding fields and exposing behaviour through methods":
        "Esconder os campos e expor comportamento através de métodos",
    "Using only global variables": "Usar só variáveis globais",
    "Avoiding structs": "Evitar structs",
    "Private fields protect invariants; public methods define the allowed operations.":
        "Os campos privados protegem invariantes; os métodos públicos definem as operações permitidas.",
}
