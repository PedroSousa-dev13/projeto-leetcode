"""Conteudo do track Quarkus em pt-PT.

Espelho de quarkus.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "Java nativo para Kubernetes: arranque rápido, baixa memória e recarregamento ao vivo."

MODULES = [
    {
        "title": "Arranque, configuração e CDI",
        "description": "Porque arranca o Quarkus depressa e como se ligam beans e configuração.",
        "reading": [
            "O Quarkus passa trabalho para o tempo de compilação: o contentor, a ligação das extensões e grande parte dos metadados de reflexão são preparados quando a aplicação é empacotada, por isso o arranque só monta o que já existe.",
            "Os beans são beans CDI com âmbitos como @ApplicationScoped e @RequestScoped. A configuração vive no application.properties, é lida por @ConfigProperty ou por um @ConfigMapping tipado, e suporta os prefixos %dev e %prod.",
        ],
        "why": "O processamento em tempo de compilação é a premissa toda do Quarkus, e explica tanto o arranque rápido como os erros que só aparecem quando algo não pode ser resolvido antes. A configuração segue a mesma regra: as divergências aparecem na compilação ou no arranque.",
        "use_cases": [
            ("Cargas em contentores", "Pouca memória e um arranque medido em dezenas de milissegundos."),
            ("Definições por ambiente", "O mesmo jar corre em dev e em produção com valores de perfil diferentes."),
        ],
        "sections": [
            (
                "Um bean com âmbito e configuração",
                "O valor é injetado no arranque; o bean vive enquanto a aplicação.",
                '''@ApplicationScoped
public class GreetingService {
    @ConfigProperty(name = "greeting.prefix", defaultValue = "Hello")
    String prefix;

    public String greet(String name) {
        return prefix + ", " + name;
    }
}''',
                "greeting.prefix=Ola -> greet(\"Ana\") devolve \"Ola, Ana\"",
            ),
            (
                "Configuração por perfil",
                "O prefixo escolhe o perfil; o valor sem prefixo é o padrão.",
                '''# application.properties
greeting.prefix=Hello
%dev.greeting.prefix=Ola
%test.greeting.prefix=Hi''',
                "./mvnw quarkus:dev -> Ola\n@QuarkusTest -> Hi\njar em produção -> Hello",
            ),
        ],
        "mistakes": [
            (
                "Assumir que a reflexão em execução funciona como numa pilha tradicional",
                "Uma biblioteca que depende de reflexão precisa de uma extensão ou de registo, senão a compilação nativa falha.",
                "Usa uma extensão quando existe, e registra a reflexão explicitamente quando não existe.",
            ),
            (
                "Injetar um bean numa classe criada com new",
                "O CDI só injeta em beans que controla, por isso o objeto novo tem dependências nulas.",
                "Torna a classe um bean e deixa o contentor criá-la, ou passa a dependência.",
            ),
        ],
        "challenge": (
            "Porque escapa o valor do perfil dev para os testes?",
            "O application.properties define %dev.greeting.prefix=Ola e os testes continuam a imprimir Ola. O que é diferente num @QuarkusTest?",
            "Os testes correm com o seu próprio perfil.",
            "Os testes usam o perfil test, por isso o valor tem de vir de %test e não de %dev.",
        ),
        "key_points": [
            "O Quarkus faz o máximo possível em tempo de compilação.",
            "O @ApplicationScoped é o âmbito de bean habitual.",
            "O @ConfigProperty lê uma chave; o @ConfigMapping lê um grupo.",
            "Os prefixos %profile sobrepõem-se por ambiente.",
            "O CDI só injeta em beans que criou.",
        ],
        "questions": [
            ("O que prepara o Quarkus em tempo de compilação?", "A ligação do contentor e grande parte dos metadados", ["As respostas HTTP", "As linhas da base de dados", "As sessões dos utilizadores"], "As extensões geram bytecode e metadados durante a compilação, e é por isso que o arranque não varre nem reflete tudo.", 0),
            ("Que âmbito mantém uma instância de bean para a aplicação toda?", "@ApplicationScoped", ["@RequestScoped", "@Dependent", "@SessionScoped"], "É a escolha habitual para serviços sem estado; os beans de âmbito de pedido são criados por pedido.", 1),
            ("Como lês uma chave de configuração isolada?", "@ConfigProperty(name = \"key\")", ["@Value(\"${key}\")", "System.getenv(\"key\")", "@Property(\"key\")"], "A anotação do Quarkus injeta o valor e aceita um defaultValue para o caso de faltar.", 2),
            ("O que significa o prefixo %dev no application.properties?", "O valor só se aplica no perfil dev", ["O valor é um comentário", "O valor é obrigatório", "O valor é um segredo"], "Os prefixos de perfil sobrepõem-se ao padrão sem prefixo quando esse perfil está ativo.", 3),
            ("O que acontece quando injetas num objeto criado com new?", "As dependências são nulas porque o CDI não o criou", ["O contentor injeta de qualquer forma", "A compilação falha", "É gerado um proxy"], "A injeção acontece na criação do bean, por isso um objeto fora do contentor é uma instância simples.", 1),
            ("Porque falha uma biblioteca com reflexão numa compilação nativa?", "A análise de mundo fechado não vê as classes de que precisa", ["O GraalVM não tem suporte de JSON", "As imagens nativas não usam threads", "A JVM não está disponível"], "As imagens nativas exigem tipos conhecidos na compilação, por isso uma extensão ou um registo explícito tem de os declarar.", 2),
            ("O que é um mapeamento de configuração tipado?", "Uma interface anotada com @ConfigMapping que agrupa um prefixo", ["Um Map lido do ambiente", "Um ficheiro de propriedades por classe", "Um @ConfigProperty em cada campo"], "Dá um objeto validado para um grupo de chaves em vez de espalhar anotações pelo código.", 3),
            ("Que comando arranca o modo dev com recarregamento?", "mvn quarkus:dev", ["mvn package", "java -jar app.jar", "mvn test"], "O modo dev vigia as fontes, recompila e reinicia a app, por isso uma mudança vê-se no pedido seguinte.", 0),
        ],
    },
    {
        "title": "Endpoints REST e dados",
        "description": "Expõe endpoints JSON e persiste entidades com o Hibernate ORM.",
        "reading": [
            "O RESTEasy Reactive mapeia @Path e @GET para métodos que devolvem objetos serializados em JSON. O motor reativo corre no ciclo de eventos, por isso o trabalho bloqueante de base de dados tem de ser marcado com @Blocking ou movido para fora dele.",
            "O Hibernate ORM com Panache (ou o ORM simples) mapeia entidades para tabelas. Um método de repositório ou de entidade corre dentro de uma transação, e o contexto de persistência descarrega as mudanças no commit.",
        ],
        "why": "O endpoint só está correto se a forma do JSON, o código de estado e a fronteira da transação concordarem. Errar o modelo bloqueante também transforma um serviço rápido num que empanca sob carga.",
        "use_cases": [
            ("API JSON", "O @Path mais as anotações de tipo de media produzem um endpoint documentado."),
            ("CRUD sobre uma entidade", "O Panache remove quase todo o código repetitivo de um modelo pequeno."),
        ],
        "sections": [
            (
                "Um endpoint com parâmetro de caminho",
                "O parâmetro de caminho é ligado pelo nome; o resultado é serializado em JSON.",
                '''@Path("/items")
public class ItemResource {
    @GET
    @Path("/{id}")
    @Produces(MediaType.APPLICATION_JSON)
    public Item get(@PathParam("id") long id) {
        Item item = Item.findById(id);
        if (item == null) throw new NotFoundException();
        return item;
    }
}''',
                "GET /items/7  -> 200 {\"id\":7,\"name\":\"x\"}\nGET /items/99 -> 404",
            ),
            (
                "Uma escrita dentro de uma transação",
                "O método é transacional, por isso o insert faz commit quando ele retorna.",
                '''@POST
@Transactional
@Consumes(MediaType.APPLICATION_JSON)
public Response create(Item item) {
    item.persist();
    return Response.created(URI.create("/items/" + item.id)).build();
}''',
                "POST /items -> 201 Created, Location: /items/8",
            ),
        ],
        "mistakes": [
            (
                "Fazer JDBC bloqueante num endpoint reativo",
                "O ciclo de eventos fica bloqueado e todos os pedidos concorrentes esperam atrás dele.",
                "Anota o método com @Blocking ou usa o cliente SQL reativo.",
            ),
            (
                "Esquecer o @Transactional numa escrita",
                "A chamada persist não tem transação e a mudança nunca é confirmada.",
                "Põe @Transactional no caminho de escrita, normalmente no método do serviço.",
            ),
        ],
        "challenge": (
            "Porque só é servido um pedido de cada vez?",
            "Um endpoint reativo consulta a base de dados com o Hibernate e o débito colapsa com dois clientes. O que se passa?",
            "Vê em que thread o método corre.",
            "A consulta bloqueante corre no ciclo de eventos; marca-a com @Blocking para passar para uma thread de trabalho.",
        ),
        "key_points": [
            "O @Path e o @GET mapeiam o recurso.",
            "O @Produces escolhe a serialização JSON.",
            "O @Blocking tira um método do ciclo de eventos.",
            "As escritas precisam de transação.",
            "Uma entidade em falta deve dar 404, não devolver null.",
        ],
        "questions": [
            ("O que declara @Produces(MediaType.APPLICATION_JSON)?", "O tipo de media da resposta do método", ["O tipo do corpo do pedido", "O tipo da coluna na base de dados", "A política de cache"], "Diz ao framework como serializar o valor de retorno e o que anunciar na negociação do Accept.", 0),
            ("Porque marcar um método com @Blocking?", "Corre numa thread de trabalho em vez do ciclo de eventos", ["Torna o método transacional", "Guarda a resposta em cache", "Desativa a validação"], "Trabalho bloqueante no ciclo de eventos para todos os outros pedidos, por isso a anotação passa-o para um pool.", 1),
            ("Quando é uma entidade persistida realmente escrita?", "No commit da transação, ou antes num flush", ["Na chamada persist", "Quando a resposta é enviada", "No encerramento da aplicação"], "O contexto de persistência agrupa as mudanças e descarrega-as dentro da fronteira da transação.", 2),
            ("O que deve um endpoint fazer quando a entidade não existe?", "Lançar uma exceção mapeada para 404", ["Devolver null", "Devolver um 200 vazio", "Criar uma linha nova"], "Um corpo nulo com 200 esconde o problema; um mapeamento 404 é o contrato.", 3),
            ("O que devolve Item.findById(id) quando nada coincide?", "null", ["Uma entidade vazia", "Uma exceção por omissão", "Um proxy que carrega depois"], "O Panache devolve null, e é por isso que o recurso verifica e lança a resposta de não encontrado.", 1),
            ("Porque pôr @Transactional no serviço e não no recurso?", "Várias chamadas do recurso podem compor uma só transação", ["O recurso não pode ser transacional", "Torna o endpoint mais rápido", "As transações exigem um serviço"], "Uma fronteira de serviço deixa uma unidade de trabalho chamar mais do que um repositório e fazer commit uma vez.", 2),
            ("O que declara @Consumes?", "O tipo de media que o método aceita", ["O tipo que devolve", "O esquema de segurança", "O prefixo do caminho"], "Restringe e descreve o corpo do pedido, e uma divergência produz uma resposta 415.", 3),
            ("Que estado serve a um POST bem-sucedido que cria um recurso?", "201 com um cabeçalho Location", ["200 só com o corpo", "204 sem corpo", "202 com um token"], "O 201 diz que um recurso foi criado e o Location aponta para ele.", 0),
        ],
    },
    {
        "title": "Panache e transações",
        "description": "Escreve as consultas que importam e mantém a fronteira da transação honesta.",
        "reading": [
            "O Panache oferece dois estilos: uma entidade de registo ativo que estende PanacheEntity, e um repositório que implementa PanacheRepository. Ambos geram as operações comuns a partir dos campos da entidade.",
            "As consultas escrevem-se em HQL ou na forma curta do Panache, como list(\"price > ?1\", 10). As transações são explícitas com @Transactional, e uma associação lazy tem de ser carregada enquanto a transação está aberta.",
        ],
        "why": "O Panache remove código repetitivo, não a necessidade de pensar na consulta. Um N+1 acidental ou um carregamento lazy fora da transação continuam a ser as duas falhas que chegam à produção.",
        "use_cases": [
            ("Modelos pequenos", "Uma entidade de registo ativo mantém um serviço CRUD simples muito curto."),
            ("Consultas complexas", "HQL com uma projeção devolve exatamente as colunas que o ecrã precisa."),
        ],
        "sections": [
            (
                "Consultas em forma curta",
                "O nome do método é a consulta; os parâmetros são posicionais ou nomeados.",
                '''public class Item extends PanacheEntity {
    public String name;
    public double price;

    public static List<Item> cheaperThan(double max) {
        return list("price < ?1 order by name", max);
    }

    public static long countExpensive() {
        return count("price > ?1", 100);
    }
}''',
                "list(...) -> select ... where price < ? order by name",
            ),
            (
                "Uma projeção em vez da entidade",
                "Só os campos escolhidos são lidos, o que evita carregar relações e colunas que ninguém usa.",
                '''public record ItemSummary(long id, String name) {}

List<ItemSummary> page = Item
    .find("select i.id, i.name from Item i order by i.name")
    .project(ItemSummary.class)
    .page(0, 20)
    .list();''',
                "select i.id, i.name from Item i order by i.name limit 20",
            ),
        ],
        "mistakes": [
            (
                "Aceder a uma relação lazy depois da transação",
                "O proxy não pode inicializar e lança LazyInitializationException.",
                "Carrega o que a resposta precisa dentro da transação, ou usa um fetch join ou uma projeção.",
            ),
            (
                "Chamar persist sem transação",
                "A mudança nunca é confirmada porque não há transação para a descarregar.",
                "Envolve a escrita em @Transactional na fronteira que é dona da unidade de trabalho.",
            ),
        ],
        "challenge": (
            "Porque faz o endpoint 21 consultas?",
            "Um endpoint lista 20 itens e cada um tem uma categoria lazy; o registo mostra 21 selects. Qual é a correção mais barata que mantém o DTO?",
            "Uma consulta para a lista, uma por associação.",
            "Usa um fetch join ou uma projeção que selecione o nome da categoria na mesma consulta.",
        ),
        "key_points": [
            "O PanacheEntity dá CRUD de registo ativo.",
            "O PanacheRepository dá o estilo de repositório.",
            "As consultas usam a forma curta do HQL com parâmetros.",
            "O project() mapeia linhas para um DTO.",
            "Os dados lazy têm de carregar dentro da transação.",
        ],
        "questions": [
            ("O que dá estender PanacheEntity?", "CRUD estático e auxiliares de consulta para essa entidade", ["Uma ligação à base de dados", "Um endpoint REST", "Uma transação por chamada"], "A entidade ganha persist, findById, list e count sem um repositório escrito à mão.", 0),
            ("O que corre list(\"price < ?1\", 10)?", "Uma consulta HQL com o parâmetro ligado", ["Uma string SQL concatenada com 10", "Um carregamento da tabela toda e depois um filtro", "Um procedimento armazenado"], "A forma curta é traduzida para HQL com um parâmetro ligado, por isso o valor não é interpolado na consulta.", 1),
            ("O que faz .project(ItemSummary.class)?", "Mapeia as colunas selecionadas para o record", ["Cria uma vista na base de dados", "Serializa a entidade", "Guarda o resultado em cache"], "A projeção preenche o construtor a partir das expressões selecionadas, o que mantém o payload pequeno.", 2),
            ("Quando tem uma associação lazy de ser carregada?", "Antes de a transação fechar", ["Só no controlador", "Depois de a resposta ser serializada", "No arranque"], "O contexto de persistência desaparece depois da transação, por isso o proxy não pode ir buscar nada.", 3),
            ("O que acontece a uma escrita sem @Transactional?", "Nada é confirmado", ["É confirmada na leitura seguinte", "É confirmada no encerramento", "A compilação falha"], "Sem transação não há flush nem commit, por isso a mudança desaparece com o contexto.", 1),
            ("Porque preferir uma projeção num ecrã de lista?", "Menos colunas e sem carregamentos lazy acidentais", ["Salta a validação", "Evita transações", "Torna a consulta guardável em cache"], "O SQL lê só o que o ecrã precisa, o que remove o risco de N+1 e o payload extra.", 2),
            ("Que anotação inicia uma transação num método?", "@Transactional", ["@TransactionalOnly", "@UnitOfWork", "@Commit"], "O interceptor começa a transação antes do método e faz commit ou rollback depois dele.", 3),
            ("Qual é o custo principal de um padrão N+1?", "Uma ida e volta por linha, que domina a latência", ["Mais memória na JVM", "Um modelo de entidades maior", "Compilações mais lentas"], "Cada consulta adicional custa uma ida e volta à rede, por isso o total cresce linearmente com o tamanho do resultado.", 0),
        ],
    },
    {
        "title": "Testes com QuarkusTest",
        "description": "Arranca a app uma vez, conduz com RestAssured e isola os dados.",
        "reading": [
            "@QuarkusTest arranca a aplicação antes dos testes e reutiliza-a entre classes. O perfil test está ativo, por isso a configuração %test aplica-se e os beans injetados são os reais.",
            "O RestAssured envia pedidos HTTP à instância de teste em execução. O isolamento dos dados vem de uma transação por teste, de um esquema separado ou de um contentor, e o @TestTransaction reverte automaticamente.",
        ],
        "why": "O perfil de teste é a única forma barata de apanhar uma chave de configuração errada ou um bean em falta, e o RestAssured verifica o contrato JSON de que o cliente depende.",
        "use_cases": [
            ("Testes de endpoint", "Dado/Quando/Então sobre a camada HTTP real com o perfil de teste."),
            ("Testes de repositório", "Uma transação por teste reverte depois de cada verificação."),
        ],
        "sections": [
            (
                "Um teste HTTP",
                "O corpo é verificado com um caminho JSON em vez de uma comparação de strings.",
                '''@QuarkusTest
class ItemResourceTest {
    @Test
    void returns_404_for_unknown_item() {
        given()
            .when().get("/items/99")
            .then()
            .statusCode(404);
    }

    @Test
    void creates_an_item() {
        given().contentType(ContentType.JSON)
            .body("{\\"name\\":\\"x\\",\\"price\\":2.5}")
            .when().post("/items")
            .then().statusCode(201)
            .header("Location", containsString("/items/"));
    }
}''',
                "Dois testes contra o endpoint real",
            ),
            (
                "Um teste transacional",
                "A anotação envolve o teste e reverte os dados no fim.",
                '''@QuarkusTest
@TestTransaction
class ItemRepositoryTest {
    @Test
    void finds_cheap_items() {
        Item a = new Item(); a.name = "a"; a.price = 5; a.persist();
        assertEquals(1, Item.cheaperThan(10).size());
    }
}''',
                "A linha é visível dentro do teste e desaparece depois dele",
            ),
        ],
        "mistakes": [
            (
                "Usar o perfil de produção nos testes",
                "A suite lê endpoints e dados reais, e uma execução pode alterá-los.",
                "Mantém o perfil de teste ativo e aponta-o para uma base de dados de teste.",
            ),
            (
                "Verificar a string JSON toda",
                "A ordem dos campos e a formatação fazem o teste falhar por uma mudança inofensiva.",
                "Verifica campos concretos com um caminho JSON ou uma comparação de DTO.",
            ),
        ],
        "challenge": (
            "Porque vê o teste dados de produção?",
            "Um @QuarkusTest consulta a mesma base de dados que a app em execução. Que duas definições o explicam?",
            "Perfil e fonte de dados.",
            "O perfil não é test e a URL da fonte de dados não está sobreposta, por isso faltam os valores %test ou apontam para produção.",
        ),
        "key_points": [
            "O @QuarkusTest arranca a app uma vez para a suite.",
            "O perfil de teste decide que configuração ganha.",
            "O RestAssured verifica estado, cabeçalhos e caminhos JSON.",
            "O @TestTransaction reverte depois de cada teste.",
            "Uma fonte de dados separada mantém os testes longe dos dados reais.",
        ],
        "questions": [
            ("O que arranca o @QuarkusTest?", "O contexto da aplicação antes dos testes", ["Uma JVM nova por método de teste", "Só a camada REST", "Um contentor de base de dados automaticamente"], "A app arranca uma vez e as classes de teste partilham-na, e é por isso que a suite é rápida.", 0),
            ("Que perfil está ativo num @QuarkusTest?", "test", ["dev", "prod", "Nenhum"], "O perfil de teste aplica a configuração %test, que é onde pertencem a base de dados de teste e os falsos.", 1),
            ("O que faz @TestTransaction?", "Envolve o teste numa transação que reverte", ["Confirma os dados para testes seguintes", "Desativa as transações", "Corre o teste duas vezes"], "O rollback deixa a base de dados como estava, por isso os testes não dependem uns dos outros.", 2),
            ("Porque verificar com caminhos JSON em vez de uma string completa?", "A ordem dos campos e a formatação não partem o teste", ["O JSON não pode ser comparado como string", "É mais rápido", "Valida o esquema"], "O caminho verifica o valor que importa e mantém-se estável quando o serializador muda.", 3),
            ("O que verifica given().when().get(...).then().statusCode(404)?", "Que o endpoint devolve 404 para esse pedido", ["Que o método lança", "Que a base de dados está vazia", "Que a rota existe na configuração"], "O RestAssured faz o pedido e verifica a resposta, incluindo o estado.", 1),
            ("Porque usar uma fonte de dados separada nos testes?", "Uma execução de teste não pode alterar nem depender de dados de produção", ["Os testes são mais rápidos com outra URL", "O Quarkus exige", "Ativa as transações"], "O isolamento é o objetivo: a suite tem de ser segura de correr em qualquer lado, a qualquer hora.", 2),
            ("O que significa uma resposta 415 num teste de endpoint?", "O tipo de media do pedido não é aceite", ["O corpo era grande demais", "O utilizador não está autenticado", "A rota não existe"], "O servidor recusa o tipo de conteúdo, o que costuma significar um cabeçalho Content-Type em falta no teste.", 3),
            ("Que verificação prova que um endpoint de criação está certo?", "Estado 201 mais um cabeçalho Location", ["Estado 200 mais um corpo não vazio", "Só o estado 204", "Uma linha de registo"], "201 e Location são o contrato de uma criação; um 200 passa sem provar nada sobre o recurso.", 0),
        ],
    },
    {
        "title": "Modo dev, saúde e compilações nativas",
        "description": "Itera com recarregamento ao vivo, expõe verificações de saúde e entende os custos do nativo.",
        "reading": [
            "O modo dev recompila na mudança e reinicia em milissegundos, o que mantém o ciclo de retorno curto. Os testes contínuos correm os testes afetados em segundo plano enquanto editas.",
            "A extensão de saúde expõe /q/health/live e /q/health/ready, e as métricas vêm do Micrometer. Uma compilação nativa com GraalVM ou Mandrel remove a JVM, por isso o arranque e a memória descem enquanto o tempo de compilação e as restrições crescem.",
        ],
        "why": "O Quarkus existe para correr bem em contentores: arranque rápido, pouca memória e um sinal de prontidão em que o orquestrador pode confiar. Essas três propriedades são a razão para aceitar as restrições do nativo.",
        "use_cases": [
            ("Sondas de Kubernetes", "Vivacidade e prontidão são separadas para uma dependência lenta não reiniciar o pod."),
            ("Serverless", "Uma imagem nativa arranca antes do tempo limite da plataforma."),
        ],
        "sections": [
            (
                "Uma verificação de prontidão própria",
                "A verificação reporta uma dependência de que a app precisa antes de servir tráfego.",
                '''@Readiness
@ApplicationScoped
public class DatabaseHealth implements HealthCheck {
    @Inject DataSource dataSource;

    @Override
    public HealthCheckResponse call() {
        try (Connection c = dataSource.getConnection()) {
            return HealthCheckResponse.up("database");
        } catch (SQLException e) {
            return HealthCheckResponse.down("database");
        }
    }
}''',
                "GET /q/health/ready -> 200 {\"status\":\"UP\",\"checks\":[{\"name\":\"database\",...}]}",
            ),
            (
                "Uma compilação nativa",
                "O mesmo código é compilado antecipadamente; o artefacto não precisa de JVM.",
                "./mvnw package -Dnative\n./target/app-runner",
                "Arrancou em 0.021s (nativo) contra 0.9s (JVM)",
            ),
        ],
        "mistakes": [
            (
                "Usar a vivacidade para uma dependência",
                "Uma base de dados em baixo reinicia todos os pods num ciclo em vez de esperar.",
                "Reporta problemas de dependências como prontidão e mantém a vivacidade sobre o processo.",
            ),
            (
                "Esperar que todas as bibliotecas funcionem em nativo",
                "Reflexão, proxies dinâmicos e recursos têm de ser conhecidos na compilação.",
                "Prefere extensões, e registra reflexão ou recursos quando uma biblioteca precisa.",
            ),
        ],
        "challenge": (
            "Que sonda deve falhar?",
            "A base de dados está em baixo durante dois minutos. A vivacidade ou a prontidão deve reportar a falha, e porquê?",
            "Uma sonda reinicia, a outra tira o tráfego.",
            "A prontidão: o pod está vivo mas não pode servir, por isso o orquestrador deixa de enviar pedidos e não o reinicia.",
        ),
        "key_points": [
            "O modo dev recarrega na mudança e pode correr testes em contínuo.",
            "A saúde tem verificações separadas de vivacidade e prontidão.",
            "A prontidão reflete dependências; a vivacidade reflete o processo.",
            "As compilações nativas trocam tempo de compilação e liberdade de reflexão por arranque e memória.",
            "As métricas vêm da extensão Micrometer.",
        ],
        "questions": [
            ("O que faz o modo dev numa mudança de fonte?", "Recompila e reinicia a app depressa", ["Reconstrói a imagem nativa", "Reinicia a base de dados", "Limpa os testes"], "A compilação é incremental e o reinício mede-se em milissegundos, o que mantém o ciclo curto.", 0),
            ("Que endpoint reporta a prontidão?", "/q/health/ready", ["/health", "/q/ready", "/metrics/ready"], "A extensão SmallRye Health expõe vivacidade e prontidão em /q/health, e a prontidão é a das dependências.", 1),
            ("Porque não deve uma falha da base de dados falhar a vivacidade?", "O orquestrador reiniciaria um processo saudável num ciclo", ["A vivacidade não pode consultar uma base de dados", "A prontidão deixaria de funcionar", "Esconde o erro"], "O processo está bem; só ainda não pode servir, que é exatamente o que a prontidão comunica.", 2),
            ("O que remove uma compilação nativa?", "A necessidade de uma JVM em execução", ["A camada HTTP", "O controlador da base de dados", "Os ficheiros de configuração"], "A imagem contém a aplicação compilada e um runtime pequeno, por isso o arranque e a memória descem bastante.", 1),
            ("Qual é o custo principal de uma compilação nativa?", "Tempo de compilação maior e comportamento dinâmico limitado", ["Menos débito", "Sem suporte de JSON", "Sem transações"], "A compilação antecipada é lenta e precisa de conhecimento de mundo fechado, por isso a reflexão tem de ser declarada.", 2),
            ("Que extensão fornece métricas?", "Micrometer", ["SmallRye Health", "Hibernate ORM", "RESTEasy"], "O Micrometer recolhe as métricas e expõe-nas no formato que o sistema de monitorização espera.", 3),
            ("Qual é o benefício dos testes contínuos no modo dev?", "Os testes afetados correm enquanto editas, sem sair do ciclo", ["Substitui a CI", "Corre a compilação nativa", "Publica em produção"], "O retorno chega antes do commit, que é quando uma regressão é mais barata de corrigir.", 3),
            ("O que deve a verificação de prontidão reportar quando uma dependência está em baixo?", "DOWN, para o tráfego não ser encaminhado para o pod", ["UP, para manter o pod vivo", "Uma exceção", "Uma resposta vazia"], "A prontidão é o sinal que o orquestrador usa para pôr ou tirar o pod do balanceador.", 0),
        ],
    },
]
