"""Traducoes do nivel 8 (mapas e conjuntos) nos cinco ficheiros de lingua."""

STRINGS = {
    # ---- nivel 8: meta ----
    "Maps & Sets": "Mapas e Conjuntos",
    "Key-value stores and unique collections: dictionaries, hash sets, counting and lookups.":
        "Armazéns chave-valor e coleções sem repetidos: dicionários, conjuntos de hash, contagem e procuras.",
    "Distinct Words": "Palavras Distintas",
    "Read one line of words. Print how many different words it contains.":
        "Lê uma linha de palavras. Imprime quantas palavras diferentes contém.",
    "A set drops duplicates automatically.":
        "Um conjunto descarta os repetidos automaticamente.",
    "Split the line into words first.": "Divide primeiro a linha em palavras.",
    "First Repeated": "Primeiro Repetido",
    "Read a line of numbers. Print the first value that appears twice; print none if every value is unique.":
        "Lê uma linha de números. Imprime o primeiro valor que aparece duas vezes; imprime none se todos os valores forem únicos.",
    "Walk the values once, remembering what you have seen.":
        "Percorre os valores uma vez, a guardar o que já viste.",
    "A set answers 'have I seen this?' instantly.":
        "Um conjunto responde 'já vi isto?' de imediato.",
    "Count a Value": "Contar um Valor",
    "Read a line of numbers, then one more number on the next line. Print how many times that number appears.":
        "Lê uma linha de números e depois mais um número na linha seguinte. Imprime quantas vezes esse número aparece.",
    "Count each value once while you read the line.":
        "Conta cada valor uma vez enquanto lês a linha.",
    "A missing key should count as zero.": "Uma chave em falta deve contar como zero.",

    # ---- conceitos gerais ----
    "What is a key-value collection?":
        "O que é uma coleção chave-valor?",
    "A container that stores each value under a unique key":
        "Um contentor que guarda cada valor sob uma chave única",
    "A list sorted by value": "Uma lista ordenada pelo valor",
    "A set of numbers only": "Um conjunto só de números",
    "An array of fixed size": "Um array de tamanho fixo",
    "You look values up by their key, not by position.":
        "Procuras os valores pela chave, não pela posição.",
    "What does a set guarantee?": "O que garante um conjunto?",
    "Elements stay in insertion order": "Os elementos ficam pela ordem de inserção",
    "Every element appears at most once": "Cada elemento aparece no máximo uma vez",
    "Elements are always numbers": "Os elementos são sempre números",
    "Elements are sorted": "Os elementos estão ordenados",
    "Adding a duplicate simply keeps the existing one.":
        "Acrescentar um repetido mantém apenas o que já existe.",
    "What is hashing used for?": "Para que serve o hashing?",
    "Encrypting the stored values": "Cifrar os valores guardados",
    "Sorting the keys": "Ordenar as chaves",
    "Turning a key into a bucket index for fast lookup":
        "Transformar uma chave num índice de balde para procurar depressa",
    "Compressing the values": "Comprimir os valores",
    "A hash map uses the hash to jump straight to the right bucket.":
        "Um hash map usa o hash para saltar direto para o balde certo.",
    "What is the average lookup time of a hash map?":
        "Qual é o tempo médio de procura num hash map?",
    "O(n) - linear": "O(n) — linear",
    "O(1) - constant time": "O(1) — tempo constante",
    "Without collisions, one hash and one bucket check is enough.":
        "Sem colisões, basta um hash e uma verificação de balde.",
    "What is the worst case lookup time of a hash map?":
        "Qual é o pior tempo de procura num hash map?",
    "O(n), when every key collides": "O(n), quando todas as chaves colidem",
    "O(1) always": "O(1) sempre",
    "O(n^2)": "O(n^2)",
    "All keys in one bucket degenerate into a list.":
        "Todas as chaves num só balde degeneram numa lista.",
    "What happens when you add a duplicate to a set?":
        "O que acontece quando acrescentas um repetido a um conjunto?",
    "The set stores it twice": "O conjunto guarda-o duas vezes",
    "The set keeps one copy": "O conjunto fica com uma cópia",
    "The older element is replaced by the new one":
        "O elemento antigo é substituído pelo novo",
    "The set becomes a list": "O conjunto passa a lista",
    "That is the whole point of a set: adding a duplicate is a no-op and the set keeps one copy.":
        "É esse o objetivo de um conjunto: acrescentar um repetido não faz nada e fica uma só cópia.",
    "Can a map hold two equal keys?": "Um mapa pode ter duas chaves iguais?",
    "Yes, as long as the values differ": "Sim, desde que os valores sejam diferentes",
    "Only in Java": "Só em Java",
    "No - one value per key": "Não — um valor por chave",
    "Only if the keys are numbers": "Só se as chaves forem números",
    "Assigning an existing key replaces its value.":
        "Atribuir a uma chave existente substitui o valor.",
    "What happens when you assign to an existing key?":
        "O que acontece quando atribuis a uma chave existente?",
    "A second entry is added": "Acrescenta-se uma segunda entrada",
    "An error is raised": "Dá-se um erro",
    "The key is renamed": "A chave é renomeada",
    "The old value is replaced": "O valor antigo é substituído",
    "A map is a function: each key maps to exactly one value.":
        "Um mapa é uma função: cada chave aponta para exatamente um valor.",
    "What is a hash collision?": "O que é uma colisão de hash?",
    "Two different keys landing in the same bucket":
        "Duas chaves diferentes a cair no mesmo balde",
    "Adding the same key twice": "Acrescentar a mesma chave duas vezes",
    "Deleting a key while iterating": "Apagar uma chave durante a iteração",
    "A key whose value is null": "Uma chave cujo valor é null",
    "The table then compares keys inside the bucket.":
        "A tabela compara então as chaves dentro do balde.",
    "What must be true of a map's keys?":
        "O que tem de ser verdade nas chaves de um mapa?",
    "They must be strings": "Têm de ser textos",
    "Their hash must not change - so they are immutable":
        "O hash delas não pode mudar — por isso são imutáveis",
    "They must be sorted": "Têm de estar ordenadas",
    "They must be numbers": "Têm de ser números",
    "A mutable key would be lost in the table.":
        "Uma chave mutável perder-se-ia na tabela.",
    "What does m.find(k) return when k is absent?":
        "O que devolve m.find(k) quando k não existe?",
    "A null pointer": "Um ponteiro nulo",
    "A default-constructed value": "Um valor construído por omissão",
    "It throws std::out_of_range": "Lança std::out_of_range",
    "find compares against end() when the key is absent; test with contains instead of inspecting the value.":
        "O find compara com end() quando a chave não existe; usa o contains em vez de inspecionar o valor.",
    "Which structure answers 'have I seen this before?' fastest?":
        "Que estrutura responde 'já vi isto antes?' mais depressa?",
    "A list": "Uma lista",
    "Set membership is O(1) on average, list search is O(n).":
        "A pertença num conjunto é O(1) em média; a procura numa lista é O(n).",
    "How do you count occurrences with a map?":
        "Como contas ocorrências com um mapa?",
    "Read the old count (default 0), add one, store it back":
        "Lê a contagem antiga (0 por omissão), soma um e guarda-a",
    "Append every value to a list": "Acrescenta cada valor a uma lista",
    "Sort the values": "Ordena os valores",
    "Use a set of values": "Usa um conjunto de valores",
    "counts[x] = counts.get(x, 0) + 1.":
        "counts[x] = counts.get(x, 0) + 1.",
    "Why are hash maps also called associative arrays?":
        "Porque é que os hash maps também se chamam arrays associativos?",
    "They are always sorted": "Estão sempre ordenados",
    "They associate each key with a value, like an array associates an index with a value":
        "Associam cada chave a um valor, como um array associa um índice a um valor",
    "They only store arrays": "Só guardam arrays",
    "They are implemented with arrays of strings":
        "São implementados com arrays de textos",
    "An index is just a special kind of key.":
        "Um índice é apenas um tipo especial de chave.",
    "What does checking 'key in map' test?":
        "O que testa 'key in map'?",
    "Whether a value is present": "Se um valor está presente",
    "Whether the map is empty": "Se o mapa está vazio",
    "Whether the key is present": "Se a chave está presente",
    "Whether the key is the largest": "Se a chave é a maior",
    "Use the language's contains operation.":
        "Usa a operação contains da linguagem.",
    "When should you prefer a map over a list?":
        "Quando deves preferir um mapa a uma lista?",
    "When order matters most": "Quando a ordem é o mais importante",
    "When you need duplicates": "Quando precisas de repetidos",
    "When the data is numbers": "Quando os dados são números",
    "When you look data up by a key rather than by position":
        "Quando procuras os dados por chave em vez de por posição",
    "Maps trade memory for fast lookup.":
        "Os mapas trocam memória por procuras rápidas.",
    "What does removing duplicates from a list with a set keep?":
        "O que fica ao remover repetidos de uma lista com um conjunto?",
    "Only one copy of each value": "Uma só cópia de cada valor",
    "The original order guaranteed": "A ordem original garantida",
    "Only the first element": "Só o primeiro elemento",
    "Nothing - the list is emptied": "Nada — a lista fica vazia",
    "Sets ignore order, so sort afterwards if you need it.":
        "Os conjuntos ignoram a ordem, por isso ordena depois se precisares.",
    "What is the difference between a map and a set?":
        "Qual é a diferença entre um mapa e um conjunto?",
    "A set stores pairs": "Um conjunto guarda pares",
    "A map stores key-value pairs, a set only keys":
        "Um mapa guarda pares chave-valor; um conjunto só chaves",
    "A map has no keys": "Um mapa não tem chaves",
    "They are the same thing": "São a mesma coisa",
    "A set is like a map without values.":
        "Um conjunto é como um mapa sem valores.",
    "Can a map store a list as a value?":
        "Um mapa pode guardar uma lista como valor?",
    "No, values must be simple": "Não, os valores têm de ser simples",
    "Only if the value is immutable": "Só se o valor for imutável",
    "Yes - only the keys need to be hashable":
        "Sim — só as chaves precisam de ser hashable",
    "Only if the list is sorted": "Só se a lista estiver ordenada",
    "The value type is unconstrained in std::map; the key type has to be comparable.":
        "O tipo do valor não tem restrições no std::map; o tipo da chave tem de ser comparável.",
    "What is the average cost of building a map from n items?":
        "Qual é o custo médio de construir um mapa com n itens?",
    "Each insertion is O(1) on average.":
        "Cada inserção é O(1) em média.",
    "What is an associative lookup?": "O que é uma procura associativa?",
    "Finding a value by its key": "Encontrar um valor pela chave",
    "Finding an element by its index": "Encontrar um elemento pelo índice",
    "Sorting the data": "Ordenar os dados",
    "Removing an element": "Remover um elemento",
    "The key identifies the value.": "A chave identifica o valor.",
    "What does it mean that Python dictionaries keep insertion order?":
        "O que significa que os dicionários de Python mantêm a ordem de inserção?",
    "Keys iterate sorted": "As chaves iteram ordenadas",
    "Keys iterate in the order they were first added":
        "As chaves iteram pela ordem em que foram acrescentadas",
    "Keys iterate randomly always": "As chaves iteram sempre ao acaso",
    "Keys cannot be iterated": "As chaves não podem ser iteradas",
    "Since Python 3.7 this is guaranteed.": "Isto é garantido desde o Python 3.7.",
    "Which of these is a typical use of a set?":
        "Qual destes é um uso típico de um conjunto?",
    "Storing a user name and its score": "Guardar um nome de utilizador e a pontuação",
    "Keeping elements in order": "Manter os elementos por ordem",
    "Removing duplicates from a collection": "Remover repetidos de uma coleção",
    "Mapping ids to objects": "Mapear ids para objetos",
    "Uniqueness is the set's job.": "A unicidade é o trabalho do conjunto.",

    # ---- C++ ----
    "What does the count operator of a C++ std::map return for a key?":
        "O que devolve o operador count de um std::map de C++ para uma chave?",
    "The stored value": "O valor guardado",
    "The hash of the key": "O hash da chave",
    "The index of the key": "O índice da chave",
    "0 or 1 - how many times the key exists": "0 ou 1 — quantas vezes a chave existe",
    "A map has at most one entry per key.":
        "Um mapa tem no máximo uma entrada por chave.",
    "What does std::map's operator[] do when the key is missing?":
        "O que faz o operador [] do std::map quando a chave não existe?",
    "Inserts the key with a default-constructed value":
        "Insere a chave com um valor construído por omissão",
    "Throws an exception": "Lança uma exceção",
    "Returns a null reference": "Devolve uma referência nula",
    "Does nothing": "Não faz nada",
    "That is why m[k]++ counts from zero.":
        "É por isso que m[k]++ conta a partir de zero.",
    "What does find(k) return when the key is absent in a std::map?":
        "O que devolve find(k) quando a chave não existe num std::map?",
    "The first element": "O primeiro elemento",
    "Compare the result with end().": "Compara o resultado com end().",
    "What is the main difference between std::map and std::unordered_map?":
        "Qual é a principal diferença entre std::map e std::unordered_map?",
    "unordered_map is sorted": "O unordered_map está ordenado",
    "std::map is faster always": "O std::map é sempre mais rápido",
    "std::map keeps keys sorted; unordered_map uses hashing":
        "O std::map mantém as chaves ordenadas; o unordered_map usa hashing",
    "They are identical": "São idênticos",
    "Sorted access costs O(log n), hashing averages O(1).":
        "O acesso ordenado custa O(log n); o hashing é O(1) em média.",
    "What does m.insert({k, v}) do when k already exists?":
        "O que faz m.insert({k, v}) quando k já existe?",
    "It overwrites the value": "Substitui o valor",
    "It adds a second entry": "Acrescenta uma segunda entrada",
    "It keeps the old value": "Mantém o valor antigo",
    "operator[] and assign overwrite; insert does not.":
        "O operador [] e a atribuição substituem; o insert não.",
    "What is std::set ordered by?": "Por que está ordenado o std::set?",
    "Its elements, in sorted order": "Pelos seus elementos, por ordem crescente",
    "Insertion order": "Pela ordem de inserção",
    "Hash values": "Pelos valores de hash",
    "Size": "Pelo tamanho",
    "It is usually a balanced tree.": "Costuma ser uma árvore equilibrada.",
    "What does std::unordered_set::insert return?":
        "O que devolve std::unordered_set::insert?",
    "The element": "O elemento",
    "A pair: an iterator and whether it was inserted":
        "Um par: um iterador e se foi inserido",
    "The size": "O tamanho",
    "The new size of the set": "O novo tamanho do conjunto",
    "The bool tells whether the element was new.":
        "O bool diz se o elemento era novo.",

    # ---- C# ----
    "What does dictionary[\"missing\"] do when the key is absent?":
        "O que faz dictionary[\"missing\"] quando a chave não existe?",
    "Returns null": "Devolve null",
    "Returns 0": "Devolve 0",
    "Throws a KeyNotFoundException": "Lança KeyNotFoundException",
    "Creates a default entry": "Cria uma entrada por omissão",
    "The indexer throws on a missing key; TryGetValue reports absence with a bool instead of an exception.":
        "O indexador lança exceção quando a chave falta; o TryGetValue indica a ausência com um bool em vez de exceção.",
    "Only for value types": "Só para tipos de valor",
    "Values are unconstrained objects, so a List<T> is fine; only the keys need proper hashing.":
        "Os valores são objetos sem restrições, por isso uma List<T> serve; só as chaves precisam de hashing correto.",
    "Can you store a null key in a Dictionary<T, V>?":
        "Podes guardar uma chave nula num Dictionary<T, V>?",
    "Yes, null is just a normal key": "Sim, null é uma chave normal",
    "Yes, but only in a SortedDictionary": "Sim, mas só num SortedDictionary",
    "No, neither keys nor values may be null": "Não, nem chaves nem valores podem ser nulos",
    "No - Add and the indexer throw ArgumentNullException":
        "Não — o Add e o indexador lançam ArgumentNullException",
    "Dictionary rejects null keys with ArgumentNullException; null values are perfectly fine.":
        "O Dictionary rejeita chaves nulas com ArgumentNullException; valores nulos são aceitáveis.",
    "Which C# type stores key-value pairs?": "Que tipo de C# guarda pares chave-valor?",
    "Dictionary<TKey, TValue> is the key-value map; HashSet, List and Queue all hold single items.":
        "O Dictionary<TKey, TValue> é o mapa chave-valor; o HashSet, a List e a Queue guardam itens únicos.",
    "What does dict[key] throw when the key is missing?":
        "O que lança dict[key] quando a chave falta?",
    "Nothing, it returns null": "Nada, devolve null",
    "Use TryGetValue or ContainsKey to check first.":
        "Usa TryGetValue ou ContainsKey para verificar primeiro.",
    "What is the advantage of TryGetValue over ContainsKey + indexer?":
        "Qual é a vantagem do TryGetValue sobre ContainsKey + indexador?",
    "It sorts the dictionary": "Ordena o dicionário",
    "It never fails": "Nunca falha",
    "One lookup instead of two": "Uma procura em vez de duas",
    "TryGetValue checks and returns the value in one step.":
        "O TryGetValue verifica e devolve o valor num só passo.",
    "What does a HashSet<int>.Add(x) return?":
        "O que devolve um HashSet<int>.Add(x)?",
    "True if x was new, false if it was already there":
        "Verdadeiro se x era novo, falso se já lá estava",
    "That is why 'if (!seen.Add(n))' detects repeats.":
        "É por isso que 'if (!seen.Add(n))' deteta repetidos.",
    "What does Dictionary.Count return?": "O que devolve Dictionary.Count?",
    "The number of entries": "O número de entradas",
    "The number of values that are null": "O número de valores nulos",
    "The largest key": "A maior chave",
    "Count reports the number of entries - one per key, never one per value.":
        "O Count indica o número de entradas — uma por chave, nunca uma por valor.",
    "Is a Dictionary<K,V> iterated in insertion order?":
        "O Dictionary<K,V> itera pela ordem de inserção?",
    "No - the order is not guaranteed": "Não — a ordem não é garantida",
    "Yes, sorted by key": "Sim, ordenado pela chave",
    "Only in .NET 8": "Só no .NET 8",
    "Use an ordered structure if you need order.":
        "Usa uma estrutura ordenada se precisares de ordem.",

    # ---- Java ----
    "What does map.get(k) return when k is absent?":
        "O que devolve map.get(k) quando k não existe?",
    "Throws a NoSuchElementException": "Lança NoSuchElementException",
    "Creates the entry": "Cria a entrada",
    "get is total: a missing key simply returns null, never an exception.":
        "O get é total: uma chave em falta devolve apenas null, nunca uma exceção.",
    "Any object can sit on the value side; keys need consistent hashCode and equals.":
        "Qualquer objeto pode ficar do lado dos valores; as chaves precisam de hashCode e equals coerentes.",
    "How many null keys can a HashMap have?":
        "Quantas chaves nulas pode ter um HashMap?",
    "None - it throws NullPointerException": "Nenhuma — lança NullPointerException",
    "Any number of them": "Qualquer número delas",
    "Exactly two": "Exatamente duas",
    "At most one": "No máximo uma",
    "HashMap permits a single null key (and null values); a TreeMap that orders keys by their natural ordering does not allow null keys.":
        "O HashMap permite uma única chave nula (e valores nulos); um TreeMap que ordena as chaves naturalmente não permite chaves nulas.",
    "Which Java interface stores key-value pairs?":
        "Que interface de Java guarda pares chave-valor?",
    "HashMap and TreeMap implement it.": "O HashMap e o TreeMap implementam-na.",
    "What does Map.get(missingKey) return?": "O que devolve Map.get(chaveAusente)?",
    "An empty Optional": "Um Optional vazio",
    "getOrDefault gives a friendlier default.":
        "O getOrDefault dá um valor por omissão mais amigável.",
    "What does map.getOrDefault(key, 0) do?":
        "O que faz map.getOrDefault(key, 0)?",
    "Inserts 0 for the key": "Insere 0 para a chave",
    "Removes the key": "Remove a chave",
    "Returns the value, or 0 when the key is absent":
        "Devolve o valor, ou 0 quando a chave não existe",
    "Sorts the map": "Ordena o mapa",
    "Unlike get, you choose the fallback.":
        "Ao contrário do get, escolhes o valor de recurso.",
    "What does HashSet.add(x) return when x is already present?":
        "O que devolve HashSet.add(x) quando x já existe?",
    "It returns true only when the element was new.":
        "Devolve verdadeiro só quando o elemento era novo.",
    "Which Java map keeps its keys sorted?":
        "Que mapa de Java mantém as chaves ordenadas?",
    "TreeMap orders by the natural order of keys.":
        "O TreeMap ordena pela ordem natural das chaves.",
    "What does m.put(k, v) do when k already exists?":
        "O que faz m.put(k, v) quando k já existe?",
    "Adds a second entry": "Acrescenta uma segunda entrada",
    "Replaces the old value and returns it": "Substitui o valor antigo e devolve-o",
    "Ignores the call": "Ignora a chamada",
    "put overwrites the value of an existing key and returns the previous one: a map holds a single value per key.":
        "O put substitui o valor de uma chave existente e devolve o anterior: um mapa guarda um só valor por chave.",
    "What does len(map) return?": "O que devolve len(map)?",
    "The number of characters in the values":
        "O número de caracteres nos valores",
    "The number of keys": "O número de chaves",
    "The memory used": "A memória usada",
    "len counts the keys, not the values: every key is one entry in the map.":
        "O len conta as chaves, não os valores: cada chave é uma entrada no mapa.",

    # ---- Python ----
    "Values can be any object at all - only the keys have to be hashable.":
        "Os valores podem ser qualquer objeto — só as chaves têm de ser hashable.",
    "What does d.pop('z', None) return?": "O que devolve d.pop('z', None)?",
    "It raises KeyError": "Lança KeyError",
    "It inserts 'z' with the value None": "Insere 'z' com o valor None",
    "It deletes 'a' and returns 1": "Apaga 'a' e devolve 1",
    "pop(k, default) returns the default when k is missing instead of raising KeyError, and leaves the dict unchanged.":
        "O pop(k, default) devolve o valor por omissão quando k falta em vez de lançar KeyError, e deixa o dict intacto.",
    "What does {} create in Python?": "O que cria {} em Python?",
    "An empty dictionary": "Um dicionário vazio",
    "An empty set": "Um conjunto vazio",
    "An empty list": "Uma lista vazia",
    "An empty tuple": "Um tuple vazio",
    "Use set() for an empty set.": "Usa set() para um conjunto vazio.",
    "What is d[3]?": "Quanto é d[3]?",
    "Use d.get(3) to get None instead of an error.":
        "Usa d.get(3) para obteres None em vez de um erro.",
    "What does d.get('y', 0) return?": "O que devolve d.get('y', 0)?",
    "get returns the default when the key is absent.":
        "O get devolve o valor por omissão quando a chave falta.",
    "Are Python dictionary keys iterated in sorted order?":
        "As chaves de um dicionário de Python iteram por ordem crescente?",
    "Yes, always sorted": "Sim, sempre ordenadas",
    "Randomly every time": "Ao acaso de cada vez",
    "No - in insertion order": "Não — pela ordem de inserção",
    "Since 3.7 dictionaries preserve insertion order.":
        "Desde a versão 3.7 os dicionários mantêm a ordem de inserção.",
    "What does it return?": "O que devolve?",
    "('a', 2) wrapped in a list: [('a', 2)]":
        "('a', 2) dentro de uma lista: [('a', 2)]",
    "[('a', 2), ('b', 1)]": "[('a', 2), ('b', 1)]",
    "('a', 2) alone": "('a', 2) sozinho",
    "most_common returns a list of pairs.":
        "O most_common devolve uma lista de pares.",
    "What is len(s)?": "Quanto é len(s)?",
    "The duplicate 2 is stored once.": "O 2 repetido é guardado uma só vez.",

    # ---- Rust ----
    "Key-value lookups and unique collections: HashMap, HashSet and the entry API.":
        "Procuras chave-valor e coleções sem repetidos: HashMap, HashSet e a API entry.",
    "split_whitespace gives the words.": "O split_whitespace dá as palavras.",
    "A HashSet drops duplicates automatically.":
        "Um HashSet descarta os repetidos automaticamente.",
    "insert returns false when the value was already there.":
        "O insert devolve false quando o valor já lá estava.",
    "Print the first repeat and return immediately.":
        "Imprime o primeiro repetido e sai de imediato.",
    "The query is the last number on the input.":
        "A pesquisa é o último número da entrada.",
    "entry(...).or_insert(0) is the counting pattern.":
        "entry(...).or_insert(0) é o padrão de contagem.",
    "Which Rust type stores key-value pairs?": "Que tipo de Rust guarda pares chave-valor?",
    "HashMap maps each key to one value and offers average O(1) lookup.":
        "O HashMap liga cada chave a um valor e oferece procura O(1) em média.",
    "Which type stores unique values without associated values?":
        "Que tipo guarda valores únicos sem valores associados?",
    "A HashSet holds at most one copy of each value.":
        "Um HashSet guarda no máximo uma cópia de cada valor.",
    "What does map.insert(k, v) return?": "O que devolve map.insert(k, v)?",
    "The new value": "O novo valor",
    "Option<V> with the previous value": "Option<V> com o valor anterior",
    "insert returns the old value when the key already existed and None otherwise.":
        "O insert devolve o valor antigo quando a chave já existia e None caso contrário.",
    "How do you look up a value without panicking when the key is absent?":
        "Como procuras um valor sem entrar em pânico quando a chave falta?",
    "get returns Option<&V>, so absence is an ordinary None instead of a panic.":
        "O get devolve Option<&V>, por isso a ausência é um None normal em vez de um pânico.",
    "What happens with map[&key] when the key is absent?":
        "O que acontece com map[&key] quando a chave falta?",
    "It inserts a default": "Insere um valor por omissão",
    "The index operator requires the key to exist and panics otherwise.":
        "O operador de índice exige que a chave exista e entra em pânico caso contrário.",
    "How do you test whether a key exists?":
        "Como testas se uma chave existe?",
    "contains_key returns a bool without moving or inserting anything.":
        "O contains_key devolve um bool sem mover nem inserir nada.",
    "What does map.remove(&key) return?": "O que devolve map.remove(&key)?",
    "The number of entries left": "O número de entradas que restam",
    "remove returns the value that was stored under the key, if any.":
        "O remove devolve o valor guardado sob a chave, se existir.",
    "What is the entry API used for?": "Para que serve a API entry?",
    "Sorting the map": "Ordenar o mapa",
    "Iterating values": "Iterar valores",
    "Clearing the map": "Limpar o mapa",
    "Inserting a default or updating a value in one lookup":
        "Inserir um valor por omissão ou atualizar num só passo",
    "entry lets you decide what to do when a key is present or absent without a second lookup.":
        "O entry deixa-te decidir o que fazer conforme a chave exista ou não, sem uma segunda procura.",
    "What does `*map.entry(key).or_insert(0) += 1` do?":
        "O que faz `*map.entry(key).or_insert(0) += 1`?",
    "Increments the value, inserting 0 first when the key is new":
        "Incrementa o valor, inserindo 0 primeiro quando a chave é nova",
    "Inserts 1 always": "Insere 1 sempre",
    "Panics on a missing key": "Entra em pânico se a chave faltar",
    "or_insert returns a mutable reference to the value, creating it with 0 when needed.":
        "O or_insert devolve uma referência mutável ao valor, criando-o com 0 quando é preciso.",
    "Which traits must a HashMap key implement?":
        "Que traits tem de implementar uma chave de HashMap?",
    "Display and Debug": "Display e Debug",
    "Eq and Hash": "Eq e Hash",
    "Clone and Copy": "Clone e Copy",
    "Ord and Default": "Ord e Default",
    "The table needs equality to compare keys and hashing to choose a bucket.":
        "A tabela precisa de igualdade para comparar chaves e de hashing para escolher o balde.",
    "Why must a HashMap key not be mutated after insertion?":
        "Porque é que uma chave de HashMap não pode ser alterada depois de inserida?",
    "Because the map copies keys": "Porque o mapa copia as chaves",
    "Because keys are read-only in Rust anyway": "Porque as chaves são só de leitura em Rust de qualquer modo",
    "Because its hash would change and lookups would fail":
        "Porque o hash mudaria e as procuras falhariam",
    "Because it would use more memory": "Porque usaria mais memória",
    "Changing a key after hashing moves it to a different bucket while the table still looks in the old one.":
        "Mudar a chave depois do hash move-a para outro balde, mas a tabela continua a procurar no antigo.",
    "Is the iteration order of a HashMap guaranteed?":
        "A ordem de iteração de um HashMap é garantida?",
    "Yes, insertion order": "Sim, pela ordem de inserção",
    "Yes, sorted order": "Sim, pela ordem crescente",
    "Only on Windows": "Só no Windows",
    "No, the order is unspecified": "Não, a ordem não é definida",
    "HashMap does not promise any order; use BTreeMap or sort when order matters.":
        "O HashMap não promete ordem nenhuma; usa BTreeMap ou ordena quando a ordem importa.",
    "Which map keeps its keys sorted?": "Que mapa mantém as chaves ordenadas?",
    "BTreeMap stores keys in order and gives ordered iteration at a logarithmic cost.":
        "O BTreeMap guarda as chaves por ordem e dá iteração ordenada com custo logarítmico.",
    "What is the average lookup cost of a HashMap?":
        "Qual é o custo médio de procura num HashMap?",
    "With few collisions one hash and one bucket check are enough.":
        "Com poucas colisões basta um hash e uma verificação de balde.",
    "What is the worst-case lookup cost of a HashMap?":
        "Qual é o pior custo de procura num HashMap?",
    "If every key lands in the same bucket, the table degenerates into a linear scan.":
        "Se todas as chaves caírem no mesmo balde, a tabela degenera numa pesquisa linear.",
    "Inserting the same key twice": "Inserir a mesma chave duas vezes",
    "Removing a key while iterating": "Remover uma chave durante a iteração",
    "A key with a null value": "Uma chave com valor nulo",
    "Two different keys hashing to the same bucket":
        "Duas chaves diferentes com o mesmo hash",
    "The table then compares the keys inside that bucket to find the right entry.":
        "A tabela compara então as chaves dentro desse balde para encontrar a entrada certa.",
    "What does set.insert(value) return?": "O que devolve set.insert(value)?",
    "bool: true when it was new": "bool: verdadeiro quando era novo",
    "The value": "O valor",
    "The set size": "O tamanho do conjunto",
    "The bool is true only when the value was not already present.":
        "O bool é verdadeiro só quando o valor ainda não existia.",
    "What does set.contains(&value) return?":
        "O que devolve set.contains(&value)?",
    "Membership is a simple yes or no, so contains returns a bool.":
        "A pertença é um simples sim ou não, por isso o contains devolve um bool.",
    "How do you remove duplicates from a Vec with a set?":
        "Como removas repetidos de um Vec com um conjunto?",
    "Sort the Vec": "Ordena o Vec",
    "Call dedup without sorting": "Chama dedup sem ordenar",
    "Collect into a HashSet": "Junta num HashSet",
    "Call reverse": "Chama reverse",
    "A HashSet keeps one copy of each value; collecting back to a Vec loses the original order.":
        "Um HashSet guarda uma cópia de cada valor; voltar a juntar num Vec perde a ordem original.",
    "What does set.union(&other) produce?":
        "O que produz set.union(&other)?",
    "Values in both sets": "Valores nos dois conjuntos",
    "Values only in the first": "Valores só no primeiro",
    "The difference of sizes": "A diferença de tamanhos",
    "Values in either set": "Valores num ou noutro conjunto",
    "union yields every value that belongs to at least one of the two sets.":
        "O union dá todos os valores que pertencem a pelo menos um dos dois conjuntos.",
    "What does set.intersection(&other) produce?":
        "O que produz set.intersection(&other)?",
    "Values present in both sets": "Valores presentes nos dois conjuntos",
    "All values": "Todos os valores",
    "The larger set": "O conjunto maior",
    "intersection keeps only the values that the two sets share.":
        "O intersection guarda só os valores comuns aos dois conjuntos.",
    "What does set.difference(&other) produce?":
        "O que produz set.difference(&other)?",
    "Values in the first but not in other": "Valores no primeiro mas não no outro",
    "Values in other but not in the first": "Valores no outro mas não no primeiro",
    "Every value": "Todos os valores",
    "difference subtracts the second set from the first.":
        "O difference subtrai o segundo conjunto ao primeiro.",
    "Can a HashMap value be a Vec?": "Um valor de HashMap pode ser um Vec?",
    "No, values must be numbers": "Não, os valores têm de ser números",
    "Only if the Vec is sorted": "Só se o Vec estiver ordenado",
    "Yes, only keys have hashing requirements":
        "Sim, só as chaves têm exigências de hashing",
    "Only in BTreeMap": "Só num BTreeMap",
    "Values have no hashing requirement, so any owned type works.":
        "Os valores não têm exigências de hashing, por isso qualquer tipo com posse serve.",
    "What does map.len() return?": "O que devolve map.len()?",
    "The number of values that are zero": "O número de valores iguais a zero",
    "len counts entries, one per key.": "O len conta entradas, uma por chave.",
    "What does map.keys() iterate over?": "Sobre o que itera map.keys()?",
    "Keys only": "Só chaves",
    "Values only": "Só valores",
    "Key-value pairs": "Pares chave-valor",
    "Indexes": "Índices",
    "keys borrows each key; values does the same for values and iter does both.":
        "O keys empresta cada chave; o values faz o mesmo nos valores e o iter dá ambos.",
    "What does map.values() iterate over?": "Sobre o que itera map.values()?",
    "Buckets": "Baldes",
    "values yields a shared reference to each stored value.":
        "O values dá uma referência partilhada a cada valor guardado.",
    "What does collecting pairs into a HashMap do?":
        "O que faz juntar pares num HashMap?",
    "Sorts the pairs": "Ordena os pares",
    "Counts the pairs": "Conta os pares",
    "Builds a map from the (key, value) pairs": "Constrói um mapa a partir dos pares (chave, valor)",
    "Nothing without a loop": "Nada sem um ciclo",
    "collect can build a HashMap from an iterator of tuples.":
        "O collect pode construir um HashMap a partir de um iterador de tuples.",
    "What happens when you insert a key that already exists?":
        "O que acontece quando inseres uma chave que já existe?",
    "The map gains a second entry": "O mapa ganha uma segunda entrada",
    "The old value is replaced and returned": "O valor antigo é substituído e devolvido",
    "A key maps to exactly one value, so insert overwrites the previous one.":
        "Uma chave aponta para exatamente um valor, por isso o insert substitui o anterior.",
    "Why prefer entry over contains_key followed by insert?":
        "Porque preferir o entry a contains_key seguido de insert?",
    "It needs only one lookup": "Precisa de uma só procura",
    "It sorts the map": "Ordena o mapa",
    "It returns the key": "Devolve a chave",
    "entry checks and updates in a single lookup.":
        "O entry verifica e atualiza numa só procura.",
    "Which type cannot be used as a HashMap key?":
        "Que tipo não pode ser usado como chave de HashMap?",
    "f64 does not implement Eq or Hash because of NaN, so it cannot be a key.":
        "O f64 não implementa Eq nem Hash por causa do NaN, por isso não pode ser chave.",
}
