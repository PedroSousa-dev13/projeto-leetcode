"""Traducoes dos exercicios de framework (titulos, enunciados e dicas)."""

STRINGS = {
    # ---- Django ----
    "URL resolver": "Resolvedor de URLs",
    "Django routes a request by matching the path against the patterns in urls.py. Read N patterns (one per line) and then a path. Print the first pattern that matches, followed by its captured parameters as name=value pairs separated by spaces. <int:name> captures digits and prints an integer; <str:name> captures anything without a slash. Print 404 when nothing matches.":
        "O Django encaminha um pedido comparando o caminho com os padrões em urls.py. Lê N padrões (um por linha) e depois um caminho. Imprime o primeiro padrão que corresponde, seguido dos parâmetros capturados como pares nome=valor separados por espaços. <int:nome> captura dígitos e imprime um inteiro; <str:nome> captura tudo o que não tenha barra. Imprime 404 quando nada corresponde.",
    "Turn each pattern into a regular expression, keeping the converters in order.":
        "Transforma cada padrão numa expressão regular, mantendo os conversores pela ordem.",
    "Compare the patterns in the order they were given - the first match wins.":
        "Compara os padrões pela ordem em que foram dados - o primeiro que corresponde ganha.",
    "Template render": "Renderizar template",
    "A template renders {{ name }} placeholders from a context. Read a template line, then context lines in the form name=value. Print the rendered line: every placeholder that has a value is replaced, an unknown placeholder is left as it is, and context entries nobody asked for are ignored.":
        "Um template preenche os marcadores {{ nome }} a partir de um contexto. Lê uma linha de template e depois linhas de contexto na forma nome=valor. Imprime a linha renderizada: cada marcador com valor é substituído, um marcador desconhecido fica como está e as entradas de contexto que ninguém pediu são ignoradas.",
    "re.sub with a function lets you decide per placeholder.":
        "re.sub com uma função permite decidir marcador a marcador.",
    "Split each context line on the first '=' only - values may contain '='.":
        "Divide cada linha de contexto só no primeiro '=' - os valores podem ter '='.",
    "QuerySet filter": "Filtro de QuerySet",
    "Read a number of records 'name|year' and then a minimum year. Print the names whose year is at least the minimum, in alphabetical order, one per line.":
        "Lê um número de registos 'nome|ano' e depois um ano mínimo. Imprime os nomes cujo ano é pelo menos o mínimo, por ordem alfabética, um por linha.",
    "A QuerySet filtra antes de ordenar.": "O QuerySet filtra antes de ordenar.",
    "A QuerySet filters before it sorts.": "O QuerySet filtra antes de ordenar.",
    "Split each record on '|' and compare the year as an integer.":
        "Divide cada registo em '|' e compara o ano como inteiro.",
    "Form validation": "Validação de formulário",
    "Read lines of text. Print valid for a line that contains exactly one '@', a dot after it, and no spaces; invalid otherwise. Stop at an empty line.":
        "Lê linhas de texto. Imprime valid para uma linha com exatamente um '@', um ponto depois dele e sem espaços; invalid nos outros casos. Pára numa linha vazia.",
    "Check the position of '@' and '.' relative to it.":
        "Verifica a posição do '@' e do '.' em relação a ele.",
    "An empty line ends the input.": "Uma linha vazia termina a entrada.",

    # ---- FastAPI ----
    "Path validation": "Validação de parâmetro de caminho",
    "FastAPI validates a path parameter from its type annotation. Read a route with exactly one parameter, the declared type (int or str) and a path. Print '200 <value>' when the segment converts (int must be a whole number, str accepts anything without a slash) or '422 <route>' when it does not.":
        "O FastAPI valida um parâmetro de caminho a partir da anotação de tipo. Lê uma rota com exatamente um parâmetro, o tipo declarado (int ou str) e um caminho. Imprime '200 <valor>' quando o segmento converte (int tem de ser um número inteiro, str aceita tudo o que não tenha barra) ou '422 <rota>' quando não converte.",
    "Cut the prefix and the suffix around the parameter, then validate what is left.":
        "Corta o prefixo e o sufixo à volta do parâmetro e valida o que fica.",
    "An int parameter rejects '4.2' and 'abc' - both are 422.":
        "Um parâmetro int rejeita '4.2' e 'abc' - ambos dão 422.",
    "Dependency chain": "Cadeia de dependências",
    "A dependency may depend on other dependencies. Read lines 'name=dep1,dep2' and print the creation order: every dependency is created after the ones it needs. When two beans are independent, keep the order they were declared in.":
        "Uma dependência pode depender de outras. Lê linhas 'nome=dep1,dep2' e imprime a ordem de criação: cada dependência é criada depois das que precisa. Quando dois beans são independentes, mantém a ordem em que foram declarados.",
    "Resolve depth-first and append a bean only after its dependencies.":
        "Resolve em profundidade e acrescenta um bean só depois das suas dependências.",
    "A bean may be listed as a dependency before it is declared - keep the map and resolve on demand.":
        "Um bean pode aparecer como dependência antes de ser declarado - guarda o mapa e resolve à medida da necessidade.",
    "Status code": "Código de estado",
    "Read an operation name (create, delete, get or update) and print the HTTP status FastAPI would normally use: create=201, delete=204, get=200, update=200, otherwise 400.":
        "Lê o nome de uma operação (create, delete, get ou update) e imprime o estado HTTP que o FastAPI usaria: create=201, delete=204, get=200, update=200 e 400 nos outros casos.",
    "A POST that creates a resource answers 201.":
        "Um POST que cria um recurso responde 201.",
    "A DELETE with no body answers 204.": "Um DELETE sem corpo responde 204.",
    "Query string": "String de consulta",
    "Read a query string such as page=2&sort=name and print the pairs sorted by key, separated by spaces. Ignore empty pairs.":
        "Lê uma string de consulta como page=2&sort=name e imprime os pares ordenados pela chave, separados por espaços. Ignora os pares vazios.",
    "Split on '&', then on the first '='.": "Divide em '&' e depois no primeiro '='.",
    "Sort by key before printing.": "Ordena pela chave antes de imprimir.",

    # ---- ASP.NET Core ----
    "Service lifetimes": "Tempos de vida dos serviços",
    "A container creates instances on demand. Read registrations 'name=lifetime' (singleton or transient) and then one resolve per line. Print the id of the instance returned, numbered in creation order starting at 1: a singleton reuses its first instance, a transient always creates a new one. Print ? for an unknown name.":
        "Um contentor cria instâncias à medida do pedido. Lê registos 'nome=tempo' (singleton ou transient) e depois um resolve por linha. Imprime o id da instância devolvida, numerado pela ordem de criação a começar em 1: um singleton reutiliza a primeira instância, um transient cria sempre uma nova. Imprime ? para um nome desconhecido.",
    "Read the whole input, then split registrations from resolutions at the first line without '='.":
        "Lê toda a entrada e separa os registos dos resolves na primeira linha sem '='.",
    "A transient must not overwrite the id a singleton is holding - keep the lifetime next to the id.":
        "Um transient não pode apagar o id que um singleton guarda - mantém o tempo de vida ao lado do id.",
    "Route constraints": "Restrições de rota",
    "A route only matches when its constraint accepts the segment. Read a route with one parameter, its constraint (int, alpha or any) and a path. Print match when the path fits the route and the segment satisfies the constraint, otherwise print 404.":
        "Uma rota só corresponde quando a sua restrição aceita o segmento. Lê uma rota com um parâmetro, a sua restrição (int, alpha ou any) e um caminho. Imprime match quando o caminho encaixa na rota e o segmento satisfaz a restrição; caso contrário imprime 404.",
    "Cut the prefix and the suffix, then test only what is left.":
        "Corta o prefixo e o sufixo e testa só o que fica.",
    "'any' accepts anything without a slash, including digits.":
        "'any' aceita tudo o que não tenha barra, incluindo dígitos.",
    "Middleware order": "Ordem do middleware",
    "Read N middleware names, then an incoming request. Print the order in which they run: first the names in registration order, then the same names in reverse (the response travels back up the pipeline).":
        "Lê N nomes de middleware e depois um pedido que chega. Imprime a ordem em que correm: primeiro os nomes pela ordem de registo, depois os mesmos nomes ao contrário (a resposta sobe o pipeline de volta).",
    "The request goes down the list, the response comes back in reverse.":
        "O pedido desce a lista e a resposta volta ao contrário.",
    "Read the whole input first.": "Lê toda a entrada primeiro.",
    "Results": "Resultados",
    "Read one of ok, created, notFound, badRequest or unauthorized and print the status code each Results helper produces.":
        "Lê um de ok, created, notFound, badRequest ou unauthorized e imprime o código de estado que cada helper de Results produz.",
    "Results.NotFound() is 404.": "Results.NotFound() é 404.",
    "Results.Created() is 201.": "Results.Created() é 201.",

    # ---- Spring Boot ----
    "Constructor injection": "Injeção por construtor",
    "A container builds a bean by building its dependencies first. Read lines 'bean=dep1,dep2' and then the bean to create. Print the creation order, one bean per line, dependencies before the bean that needs them. Print error when a dependency is unknown or the graph has a cycle.":
        "Um contentor cria um bean criando primeiro as suas dependências. Lê linhas 'bean=dep1,dep2' e depois o bean a criar. Imprime a ordem de criação, um bean por linha, com as dependências antes do bean que as precisa. Imprime error quando uma dependência é desconhecida ou o grafo tem um ciclo.",
    "Resolve depth-first and add a bean to the order only after its dependencies.":
        "Resolve em profundidade e acrescenta um bean à ordem só depois das suas dependências.",
    "Keep a 'visiting' set to detect a cycle instead of recursing forever.":
        "Guarda um conjunto 'visiting' para detetar um ciclo em vez de recursar para sempre.",
    "Component scan": "Varrimento de componentes",
    "Component scanning registers every class annotated with a stereotype. Read lines 'ClassName=annotation' (Component, Service, Repository or Controller) and then the annotation to look for. Print the bean names of that stereotype in declaration order, separated by spaces, or none.":
        "O varrimento de componentes regista cada classe anotada com um estereótipo. Lê linhas 'Classe=anotação' (Component, Service, Repository ou Controller) e depois a anotação a procurar. Imprime os nomes dos beans desse estereótipo pela ordem de declaração, separados por espaços, ou none.",
    "The query is the last line without '='.": "A consulta é a última linha sem '='.",
    "Keep the declaration order - the scan finds classes in the order they appear.":
        "Mantém a ordem de declaração - o varrimento encontra as classes pela ordem em que aparecem.",
    "Bean scope": "Âmbito do bean",
    "Read registrations 'bean=singleton|prototype' then one resolution per line. Print the instance id returned: singleton reuses its first id, prototype creates a new one each time. Ids start at 1 in creation order.":
        "Lê registos 'bean=singleton|prototype' e depois um resolve por linha. Imprime o id da instância devolvida: singleton reutiliza o primeiro id, prototype cria um novo de cada vez. Os ids começam em 1 pela ordem de criação.",
    "A prototype bean is a new object on every injection.":
        "Um bean prototype é um objeto novo em cada injeção.",
    "Keep one counter for all beans.": "Mantém um contador para todos os beans.",
    "Request mapping": "Mapeamento de pedidos",
    "Read route lines 'METHOD /path=methodName' then a request 'METHOD /path'. Print the first matching method name, or 404.":
        "Lê linhas de rota 'MÉTODO /caminho=nomeDoMétodo' e depois um pedido 'MÉTODO /caminho'. Imprime o nome do primeiro método que corresponde, ou 404.",
    "The first match wins.": "O primeiro que corresponde ganha.",
    "The request is the last line without '='.": "O pedido é a última linha sem '='.",

    # ---- Axum ----
    "Router": "Router",
    "A router matches the method and the path. Read route lines 'METHOD /path=handler' and then a request line 'METHOD /path'. Print the handler of the first matching route, or 404. Paths match exactly.":
        "Um router compara o método e o caminho. Lê linhas de rota 'MÉTODO /caminho=handler' e depois uma linha de pedido 'MÉTODO /caminho'. Imprime o handler da primeira rota que corresponde, ou 404. Os caminhos têm de ser iguais.",
    "Split a route line on the first '=' - the left side is the method and the path.":
        "Divide uma linha de rota no primeiro '=' - o lado esquerdo é o método e o caminho.",
    "Path extractor": "Extractor de caminho",
    "The Path extractor deserialises the captured segments. Read a route such as /users/{id}/posts/{slug} and a path. Print the captured parameters as name=value pairs separated by spaces when the path has the same shape, or 400 when it does not.":
        "O extractor Path desserializa os segmentos capturados. Lê uma rota como /users/{id}/posts/{slug} e um caminho. Imprime os parâmetros capturados como pares nome=valor separados por espaços quando o caminho tem a mesma forma, ou 400 quando não tem.",
    "Compare segment by segment: a literal must be equal, a {name} captures anything.":
        "Compara segmento a segmento: um literal tem de ser igual, um {nome} captura tudo.",
    "An empty captured segment is not a valid parameter - answer 400.":
        "Um segmento capturado vazio não é um parâmetro válido - responde 400.",
    "Shared state": "Estado partilhado",
    "Handlers receive a clone of the shared state. Read the number of handlers and print how many Arc pointers exist afterwards: one for the original plus one per handler.":
        "Os handlers recebem um clone do estado partilhado. Lê o número de handlers e imprime quantos ponteiros Arc existem depois: um para o original mais um por handler.",
    "Arc::clone increments a reference counter.":
        "Arc::clone incrementa um contador de referências.",
    "The original state also holds a pointer.": "O estado original também conta.",
    "Error mapping": "Mapeamento de erros",
    "Read an error name (notFound, badRequest, unauthorized or internal) and print its HTTP status code: 404, 400, 401 or 500.":
        "Lê o nome de um erro (notFound, badRequest, unauthorized ou internal) e imprime o código HTTP: 404, 400, 401 ou 500.",
    "A custom error implements IntoResponse.": "Um erro próprio implementa IntoResponse.",
    "internal maps to 500.": "internal dá 500.",

    # ---- PostgreSQL ----
    "Total per customer": "Total por cliente",
    "Using the bundled schema, write a query that returns each customer's name and the sum of their order amounts, ordered by name. Columns: name, total.":
        "Com o schema incluído, escreve uma consulta que devolve o nome de cada cliente e a soma das suas encomendas, ordenada pelo nome. Colunas: name, total.",
    "GROUP BY the customer name.": "Faz GROUP BY pelo nome do cliente.",
    "ORDER BY name ascending.": "Faz ORDER BY name por ordem crescente.",
    "Customers in Lisbon": "Clientes em Lisboa",
    "Write a query returning the names of customers whose city is Lisbon, alphabetically.":
        "Escreve uma consulta que devolve os nomes dos clientes cuja cidade é Lisboa, por ordem alfabética.",
    "WHERE city = 'Lisbon'.": "Faz WHERE city = 'Lisbon'.",
    "ORDER BY name.": "Faz ORDER BY name.",
    "Orders above average": "Encomendas acima da média",
    "Write a query returning the ids of orders whose amount is above the average amount of all orders, ordered by id.":
        "Escreve uma consulta que devolve os ids das encomendas com valor acima da média de todas as encomendas, ordenados pelo id.",
    "A scalar subquery can compute the average.":
        "Uma subconsulta escalar pode calcular a média.",
    "Compare amount > (SELECT AVG(amount) FROM orders).":
        "Compara com amount > (SELECT AVG(amount) FROM orders).",
    "Write a query returning each status and the number of orders with that status, ordered by status.":
        "Escreve uma consulta que devolve cada estado e o número de encomendas com esse estado, ordenada pelo estado.",
    "GROUP BY status.": "Faz GROUP BY por status.",
    "COUNT(*) counts rows in each group.": "COUNT(*) conta as linhas de cada grupo.",
    "Never ordered": "Nunca encomendaram",
    "Write a query returning the names of customers who have no orders, alphabetically.":
        "Escreve uma consulta que devolve os nomes dos clientes sem encomendas, por ordem alfabética.",
    "LEFT JOIN then IS NULL on the right side.":
        "LEFT JOIN e depois IS NULL no lado direito.",
    "NOT IN with a subquery also works.": "NOT IN com uma subconsulta também funciona.",
    "Write a query returning each category's name and the revenue of the products sold in it (order_items.quantity times products.price), from highest to lowest revenue. Columns: name, revenue.":
        "Escreve uma consulta que devolve o nome de cada categoria e a receita dos produtos vendidos nela (order_items.quantity vezes products.price), da receita mais alta para a mais baixa. Colunas: name, revenue.",
    "Join categories to products and products to order_items.":
        "Liga categories a products e products a order_items.",
    "SUM(quantity * price) is the revenue; ties break by category name.":
        "SUM(quantity * price) é a receita; os empates desempatam pelo nome da categoria.",
    "Orders in a window": "Encomendas numa janela de datas",
    "Write a query returning the id and date of the orders placed on or after the given date, ordered by date then id. The date of each test case is substituted for :input in your query (format YYYY-MM-DD). Columns: id, order_date.":
        "Escreve uma consulta que devolve o id e a data das encomendas feitas na data indicada ou depois, ordenadas pela data e depois pelo id. A data de cada caso de teste substitui :input na consulta (formato AAAA-MM-DD). Colunas: id, order_date.",
    "The substitution is textual: write :input inside quotes, as in >= ':input'.":
        "A substituição é textual: escreve :input entre aspas, como em >= ':input'.",
    "ISO dates in text compare like numbers; ORDER BY date, then id.":
        "As datas ISO em texto comparam como números; ORDER BY pela data e depois pelo id.",
    "Never ordered products": "Produtos nunca encomendados",
    "Write a query returning the names of the products that appear in no order item, alphabetically.":
        "Escreve uma consulta que devolve os nomes dos produtos que não aparecem em nenhum item de encomenda, por ordem alfabética.",
    "NOT IN with a subquery over order_items is the direct reading.":
        "NOT IN com uma subconsulta sobre order_items é a leitura direta.",
    "A LEFT JOIN ... IS NULL over order_items gives the same names.":
        "Um LEFT JOIN ... IS NULL sobre order_items dá os mesmos nomes.",
    "Customers without email": "Clientes sem email",
    "Write a query returning the id and name of the customers who have not registered an email, ordered by id. Columns: id, name.":
        "Escreve uma consulta que devolve o id e o nome dos clientes sem email registado, ordenados pelo id. Colunas: id, name.",
    "A missing email is NULL, and NULL never equals anything: use IS NULL.":
        "Um email em falta é NULL, e NULL nunca é igual a nada: usa IS NULL.",
    "Do not use = NULL - it is always unknown in SQL.":
        "Não uses = NULL - em SQL isso é sempre desconhecido.",
    "Orders with several items": "Encomendas com vários itens",
    "Write a query returning the id of every order that contains more than one order item, together with the number of items, ordered by id. Columns: order_id, items.":
        "Escreve uma consulta que devolve o id de cada encomenda com mais de um item, com o número de itens, ordenada pelo id. Colunas: order_id, items.",
    "GROUP BY the order id and COUNT(*) the items.":
        "Faz GROUP BY pelo id da encomenda e COUNT(*) dos itens.",
    "HAVING filters the groups, the way WHERE filters the rows.":
        "HAVING filtra os grupos, como WHERE filtra as linhas.",
    "Paying customers per city": "Clientes pagantes por cidade",
    "Write a query returning each city and the number of distinct customers who have at least one paid order, from most to fewest customers (ties by city name). Columns: city, customers.":
        "Escreve uma consulta que devolve cada cidade e o número de clientes distintos com pelo menos uma encomenda paga, do maior para o menor (empates pelo nome da cidade). Colunas: city, customers.",
    "COUNT(DISTINCT customer_id) counts a customer once, however many paid orders.":
        "COUNT(DISTINCT customer_id) conta um cliente uma vez, sejam quantas forem as encomendas pagas.",
    "Filter the rows with WHERE status = 'paid' before grouping.":
        "Filtra as linhas com WHERE status = 'paid' antes de agrupar.",

    # ---- Flask ----
    "Route decorator": "Decorador de rota",
    "Read route declarations '@app.route(\"/path\")' one per line. Print the paths in declaration order, one per line.":
        "Lê declarações de rota '@app.route(\"/caminho\")', uma por linha. Imprime os caminhos pela ordem de declaração, um por linha.",
    "The path is the text between the quotes.": "O caminho é o texto entre aspas.",
    "Keep declaration order.": "Mantém a ordem de declaração.",
    "Request args": "Argumentos do pedido",
    "Read a query string and a key. Print the value for that key, or none when absent.":
        "Lê uma string de consulta e uma chave. Imprime o valor dessa chave, ou none quando não existe.",
    "Use the same parsing as a query string in any framework.":
        "Usa a mesma leitura de string de consulta de qualquer framework.",
    "Only the first occurrence matters.": "Só a primeira ocorrência conta.",

    # ---- Blazor ----
    "Component parameters": "Parâmetros de componente",
    "Read component declarations 'Name=[Parameter]' and print the names of the components whose property is a parameter, in declaration order.":
        "Lê declarações de componente 'Nome=[Parameter]' e imprime os nomes dos componentes cuja propriedade é um parâmetro, pela ordem de declaração.",
    "The marker lives in square brackets.": "O marcador está entre parênteses retos.",
    "Print one name per line.": "Imprime um nome por linha.",
    "Render count": "Contagem de renders",
    "Read N state changes and print how many renders occur: the initial render plus one per change, except changes whose value is unchanged (reported as 'same').":
        "Lê N mudanças de estado e imprime quantos renders acontecem: o render inicial mais um por mudança, exceto as mudanças cujo valor não muda (indicadas como 'same').",
    "Blazor re-renders when a parameter value changes.":
        "O Blazor volta a renderizar quando o valor de um parâmetro muda.",
    "The first render always happens.": "O primeiro render acontece sempre.",

    # ---- Quarkus ----
    "Config value": "Valor de configuração",
    "Read config lines 'key=value' and then a key. Print its value, or missing.":
        "Lê linhas de configuração 'chave=valor' e depois uma chave. Imprime o seu valor, ou missing.",
    "Config comes from application.properties.":
        "A configuração vem de application.properties.",
    "Split on the first '='.": "Divide no primeiro '='.",
    "REST resource": "Recurso REST",
    "Read mappings 'METHOD /path=methodName' and a request. Print the first matching method name, or 404.":
        "Lê mapeamentos 'MÉTODO /caminho=nomeDoMétodo' e um pedido. Imprime o nome do primeiro método que corresponde, ou 404.",
    "Quarkus uses the same verb+path matching as JAX-RS.":
        "O Quarkus usa a mesma comparação de verbo e caminho que o JAX-RS.",
    "The first mapping wins.": "O primeiro mapeamento ganha.",

    # ---- Actix Web ----
    "Web data": "Dados web",
    "Read the number of handlers and print how many shared state handles exist after cloning one for each handler: one original plus one per handler.":
        "Lê o número de handlers e imprime quantos handles de estado partilhado existem depois de clonar um por handler: um original mais um por handler.",
    "Data<T> is wrapped in Arc internally.": "Data<T> está embrulhado em Arc por dentro.",
    "The original handle counts too.": "O handle original também conta.",
    "Extractor order": "Ordem dos extractores",
    "An extractor that reads the body must come last. Read extractor names one per line and print ok when the body extractor (Json or Bytes) is the last one or absent, and error otherwise.":
        "Um extractor que lê o corpo tem de ficar em último. Lê nomes de extractores, um por linha, e imprime ok quando o extractor de corpo (Json ou Bytes) é o último ou não existe, e error nos outros casos.",
    "Path and Query do not touch the body.": "Path e Query não tocam no corpo.",
    "Json consumes the body and must be last.":
        "Json consome o corpo e tem de ficar em último.",

    # ---- Qt ----
    "Signal and slot": "Sinal e slot",
    "Read connections 'signal=slot' and then an emitted signal. Print the slot connected to it, or none.":
        "Lê ligações 'sinal=slot' e depois um sinal emitido. Imprime o slot ligado a ele, ou none.",
    "A signal can have several slots; print the first one here.":
        "Um sinal pode ter vários slots; aqui imprime o primeiro.",
    "The emitted signal is the last line.": "O sinal emitido é a última linha.",
    "Event order": "Ordem dos eventos",
    "Read N queued events 'priority:name' and print the names processed from highest priority to lowest, keeping declaration order for ties (stable sort).":
        "Lê N eventos em fila 'prioridade:nome' e imprime os nomes processados da prioridade mais alta para a mais baixa, mantendo a ordem de declaração nos empates (ordenação estável).",
    "An event loop drains the highest priority first.":
        "Um ciclo de eventos esvazia primeiro a prioridade mais alta.",
    "Use stable_sort to keep ties in order.":
        "Usa stable_sort para manter os empates pela ordem.",
}
