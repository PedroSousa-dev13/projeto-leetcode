"""Conteudo do track ASP.NET Core em pt-PT.

Espelho de aspnet.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "Minimal APIs, injeção de dependências e EF Core numa pilha só."

MODULES = [
    {
        "title": "Minimal APIs e injeção de dependências",
        "description": "Liga uma rota a um lambda, deixa o contentor fornecer os argumentos e devolve um resultado tipado.",
        "reading": [
            "Uma minimal API é uma chamada MapGet ou MapPost na app. Os parâmetros do lambda são ligados a partir da rota, da string de query, do corpo ou do contentor de serviços, e o valor de retorno passa a ser a resposta HTTP.",
            "O contentor integrado registra serviços com um tempo de vida: singleton para uma instância, scoped para um pedido e transient para cada resolução. Injetar por parâmetros mantém os handlers testáveis e evita estado estático.",
        ],
        "why": "As minimal APIs removem a cerimónia dos controladores sem remover o que importa: a ligação de modelos, os códigos de estado e a injeção de dependências continuam a decidir se o endpoint está correto.",
        "use_cases": [
            ("Serviços pequenos", "Uns quantos endpoints JSON sem controladores e sem cerimónia."),
            ("Backend para uma SPA", "As rotas devolvem Results.Json e o contentor fornece o repositório."),
        ],
        "sections": [
            (
                "Uma rota com um serviço injetado",
                "O modelo da rota liga o id; o repositório vem do contentor porque está registado.",
                '''builder.Services.AddScoped<IItemRepository, ItemRepository>();
var app = builder.Build();

app.MapGet("/items/{id:int}", async (int id, IItemRepository repo) =>
{
    var item = await repo.FindAsync(id);
    return item is null ? Results.NotFound() : Results.Ok(item);
});''',
                "GET /items/7  ->  200 {\"id\":7,\"name\":\"x\"}\nGET /items/99 ->  404",
            ),
            (
                "Criação e validação",
                "O Results.Created leva o Location; o Results.ValidationProblem devolve o 400 com os erros de campo.",
                '''app.MapPost("/items", async (Item item, IItemRepository repo) =>
{
    if (string.IsNullOrWhiteSpace(item.Name))
        return Results.ValidationProblem(new Dictionary<string, string[]>
        {
            ["name"] = ["Name is required"]
        });

    var created = await repo.AddAsync(item);
    return Results.Created($"/items/{created.Id}", created);
});''',
                "POST {\"name\":\"\"} -> 400 {\"errors\":{\"name\":[\"Name is required\"]}}\nPOST {\"name\":\"x\"}  -> 201 Location: /items/8",
            ),
        ],
        "mistakes": [
            (
                "Registar um repositório como singleton quando ele tem um DbContext",
                "Um DbContext não é seguro entre threads e as entidades rastreadas escapam entre pedidos.",
                "Regista o contexto e o repositório como scoped, um por pedido.",
            ),
            (
                "Devolver uma string simples em todos os resultados",
                "O cliente não distingue sucesso de falha e o documento OpenAPI perde os tipos de resposta.",
                "Devolve Results.Ok, Results.NotFound ou Results.Created para o estado e o tipo serem explícitos.",
            ),
        ],
        "challenge": (
            "De onde vem o valor page?",
            "MapGet(\"/items\", (int page, IItemRepository repo) => ...) é chamado como /items?page=2. Como é ligado o page?",
            "Não há nenhum token de rota chamado page.",
            "Da string de query: parâmetros simples sem token de rota são ligados da query, e um valor em falta falha o pedido.",
        ),
        "key_points": [
            "O MapGet e o MapPost declaram endpoints na app.",
            "Os parâmetros do lambda ligam da rota, da query, do corpo e da injeção.",
            "Os serviços scoped vivem um pedido.",
            "O Results.* define o código de estado explicitamente.",
            "Um DbContext nunca pode ser singleton.",
        ],
        "questions": [
            ("Como recebe um handler de minimal API um serviço registado?", "Como parâmetro tipado com a interface do serviço", ["Através de um localizador estático", "Criando-o com new dentro do lambda", "A partir do appsettings.json"], "Os parâmetros cujo tipo está registado no contentor são resolvidos pela injeção; os valores de rota e de query preenchem o resto.", 0),
            ("Que tempo de vida dá uma instância por pedido HTTP?", "Scoped", ["Singleton", "Transient", "Static"], "Os serviços scoped são criados no início do pedido e libertados no fim, o que encaixa num DbContext.", 1),
            ("O que define Results.Created(\"/items/8\", item)?", "201 mais um cabeçalho Location e o corpo", ["200 sem corpo", "204 com o cabeçalho Location", "302 para /items/8"], "O Created é 201 com a URL do recurso e o payload, que é a resposta REST a um POST bem-sucedido.", 2),
            ("Porque é errado um repositório singleton sobre um DbContext?", "Um DbContext não é seguro entre threads e ficaria partilhado entre pedidos", ["Os singletons são mais lentos de resolver", "O contentor recusa-o no arranque", "Impede as migrações"], "Partilhar o contexto entre pedidos concorrentes corrompe o rastreador de mudanças e o estado da ligação.", 3),
            ("Onde é ligado um parâmetro int quando a rota não tem token correspondente?", "Na string de query", ["No corpo do pedido como JSON", "Num cabeçalho com o mesmo nome", "No contentor de serviços"], "Os tipos simples ligam primeiro aos valores de rota e depois à string de query; a ligação ao corpo precisa de um tipo complexo ou de [FromBody].", 1),
            ("O que devolve Results.ValidationProblem?", "Um 400 com um dicionário de erros", ["Um 422 com rasto de pilha", "Um 500 com o texto da exceção", "Um 200 com avisos"], "Produz a forma padrão de detalhes de problema para validação de campos, que os clientes mapeiam de volta ao formulário.", 2),
            ("Qual é a diferença entre MapGet e MapPost?", "O método HTTP que cada um aceita", ["O MapPost não tem resposta", "O MapGet é só para JSON", "O MapPost salta a ligação"], "Os dois declaram endpoints; o método no nome filtra que pedidos coincidem com a rota.", 3),
            ("Porque manter os endpoints pequenos e delegar nos serviços?", "As regras de negócio ficam testáveis sem a cadeia web", ["As minimal APIs proíbem lambdas grandes", "O compilador recusa métodos longos", "Os serviços são obrigatórios para o encaminhamento"], "Um serviço pode ser testado unitariamente, e o endpoint fica uma tradução fina de HTTP para uma chamada.", 0),
        ],
    },
    {
        "title": "EF Core e middleware",
        "description": "Consulta com LINQ, grava com o rastreador de mudanças e percebe a ordem da cadeia.",
        "reading": [
            "O EF Core mapeia classes para tabelas através de um DbContext. As consultas LINQ são traduzidas para SQL, o rastreador de mudanças nota as modificações e o SaveChangesAsync escreve-as dentro de uma transação.",
            "O middleware é uma cadeia de funções em volta do pedido: cada uma pode cortar o caminho ou chamar a seguinte. A ordem de UseRouting, UseAuthentication, UseAuthorization e do mapeamento de endpoints não é decorativa.",
        ],
        "why": "Dois dos erros de produção mais comuns em ASP.NET Core são uma consulta que traz a tabela toda e um middleware registado na ordem errada. Ambos são baratos de evitar quando o modelo está claro.",
        "use_cases": [
            ("API CRUD", "DbContext mais LINQ cobrem a maioria dos endpoints sem SQL escrito à mão."),
            ("Preocupações transversais", "Um middleware registra, mede ou acrescenta cabeçalhos em cada pedido."),
        ],
        "sections": [
            (
                "Uma projeção filtrada",
                "Só as colunas necessárias viajam, e o AsNoTracking evita o custo de rastrear dados só de leitura.",
                '''var page = await db.Items
    .Where(i => i.Price > 10)
    .OrderBy(i => i.Name)
    .Skip((pageNumber - 1) * 20)
    .Take(20)
    .Select(i => new ItemDto(i.Id, i.Name, i.Price))
    .AsNoTracking()
    .ToListAsync();''',
                "SELECT i.Id, i.Name, i.Price FROM Items i\nWHERE i.Price > 10 ORDER BY i.Name OFFSET 0 ROWS FETCH NEXT 20 ROWS ONLY",
            ),
            (
                "Um middleware de registo",
                "O middleware corre antes do endpoint e vê o estado depois de a chamada seguinte retornar.",
                '''app.Use(async (context, next) =>
{
    var sw = Stopwatch.StartNew();
    await next();
    logger.LogInformation("{Path} {Status} {Ms}ms",
        context.Request.Path, context.Response.StatusCode, sw.ElapsedMilliseconds);
});''',
                "GET /items 200 12ms",
            ),
        ],
        "mistakes": [
            (
                "Chamar ToList() antes de filtrar",
                "A tabela toda é materializada em memória e o filtro corre em C#, o que esconde o custo até à produção.",
                "Mantém o IQueryable até ao fim e deixa o fornecedor traduzir Where, OrderBy e Skip.",
            ),
            (
                "Pôr UseAuthorization antes de UseAuthentication",
                "O utilizador não está preenchido quando a autorização corre, por isso todas as rotas protegidas devolvem 401.",
                "Regista UseAuthentication primeiro, depois UseAuthorization, e mapeia os endpoints no fim.",
            ),
        ],
        "challenge": (
            "Porque ficou lenta uma página?",
            "Um endpoint que levava 20 ms leva agora 2 s. Chama db.Items.ToListAsync() e depois filtra com um foreach. Qual é a correção?",
            "Olha para onde acontece o filtro.",
            "Passa o filtro para a consulta LINQ antes de materializar, para o SQL fazer o trabalho e só as linhas certas atravessarem a rede.",
        ),
        "key_points": [
            "O LINQ sobre um DbSet é traduzido para SQL.",
            "Filtra antes do ToList, nunca depois.",
            "O AsNoTracking serve consultas só de leitura.",
            "O SaveChangesAsync embrulha as mudanças numa transação.",
            "A ordem do middleware decide o que cada camada vê.",
        ],
        "questions": [
            ("Quando envia o EF Core o SQL à base de dados?", "Quando a consulta é enumerada ou materializada", ["Quando a variável da consulta é declarada", "Quando o contexto é criado", "Quando a app arranca"], "O LINQ constrói uma árvore de expressões; o comando corre no ToList, no FirstOrDefault ou num equivalente async.", 0),
            ("O que muda o AsNoTracking?", "As entidades não são rastreadas, o que é mais barato para dados só de leitura", ["A consulta salta a base de dados", "As escritas ficam desativadas para sempre", "A ligação fica aberta"], "Sem rastreio de mudanças há menos memória e nenhuma resolução de identidade, por isso usa-o quando não vais atualizar as linhas.", 1),
            ("Porque é o ToList() antes do Where um problema?", "Todas as linhas são trazidas e o filtro corre em memória", ["O ToList não é permitido num DbSet", "Parte a transação", "Desativa as migrações"], "A base de dados não pode aplicar um filtro que acontece depois da materialização, por isso o custo de transferência e memória cresce com a tabela.", 2),
            ("Que middleware tem de correr antes do UseAuthorization?", "UseAuthentication", ["UseStaticFiles", "UseHttpsRedirection", "MapControllers"], "A autorização lê o utilizador construído pela autenticação; sem ela, o HttpContext.User é anónimo e as rotas protegidas falham.", 3),
            ("O que faz o SaveChangesAsync com várias mudanças?", "Escreve-as numa só transação", ["Escreve cada linha na sua transação", "Escreve só a primeira mudança", "Põe-nas em fila para mais tarde"], "O contexto agrupa as mudanças detetadas e faz commit de todas juntas, revertendo se uma falhar.", 1),
            ("Porque selecionar para um DTO em vez de devolver a entidade?", "Só as colunas necessárias são lidas e a forma da API fica desligada da tabela", ["Os DTOs são exigidos pelo EF Core", "As entidades não podem ser serializadas", "Desativa o rastreador de mudanças"], "Uma projeção reduz o payload e mantém as propriedades de navegação e as colunas internas fora do JSON.", 2),
            ("O que produz Skip((page - 1) * 20).Take(20)?", "Uma consulta paginada com deslocamento e limite", ["Uma amostra aleatória", "Uma página em cache", "Só uma leitura da tabela toda"], "O Skip e o Take traduzem-se em OFFSET e FETCH (ou LIMIT), que é como se pagina em SQL.", 3),
            ("O que acontece se um middleware nunca chamar next()?", "O pedido termina ali com a resposta que ele produziu", ["A cadeia recomeça", "O endpoint corre duas vezes", "O servidor lança"], "Cortar o caminho é legítimo para autenticação ou cache, mas um middleware que esquece o next() responde a todos os pedidos.", 0),
        ],
    },
    {
        "title": "Configuração, opções e ambientes",
        "description": "Combina appsettings, variáveis de ambiente e segredos de utilizador em opções tipadas.",
        "reading": [
            "O IConfiguration é uma pilha de fornecedores: appsettings.json, appsettings.{Environment}.json, variáveis de ambiente e linha de comandos, com o último a ganhar. O nome do ambiente vem de ASPNETCORE_ENVIRONMENT.",
            "O padrão de opções liga uma secção a uma classe e valida-a no arranque. Isso transforma um erro de escrita numa chave JSON num arranque falhado em vez de um nulo em execução.",
        ],
        "why": "A configuração é onde os ambientes diferem, e uma chave em falta que só falha no terceiro pedido é um dos erros mais caros de diagnosticar. Opções tipadas e validadas levam essa falha para o arranque.",
        "use_cases": [
            ("Definições por ambiente", "O desenvolvimento usa localhost e a produção lê a string de ligação do ambiente."),
            ("Interruptores de funcionalidade", "Uma secção liga uma funcionalidade por publicação sem nova compilação."),
        ],
        "sections": [
            (
                "Ligar e validar opções",
                "A ligação acontece uma vez; a validação corre quando a app arranca.",
                '''builder.Services.AddOptions<MailOptions>()
    .Bind(builder.Configuration.GetSection("Mail"))
    .Validate(o => !string.IsNullOrWhiteSpace(o.Host),
        "Mail:Host is required")
    .ValidateOnStart();''',
                "Mail:Host em falta -> a app falha no arranque com a mensagem",
            ),
            (
                "Ler um valor por ambiente",
                "O appsettings.Development.json sobrepõe-se ao ficheiro base só em Development.",
                '''// appsettings.json
{ "Mail": { "Host": "smtp.prod.example" } }
// appsettings.Development.json
{ "Mail": { "Host": "localhost" } }''',
                "ASPNETCORE_ENVIRONMENT=Development -> Host=localhost",
            ),
        ],
        "mistakes": [
            (
                "Guardar segredos no appsettings.json",
                "O repositório passa a ser a fuga, e a rotação obriga a reescrever o histórico.",
                "Usa segredos de utilizador no desenvolvimento e o ambiente ou um cofre em produção.",
            ),
            (
                "Ler a configuração com strings mágicas em todas as classes",
                "Uma chave renomeada compila e falha em execução, num só caminho de código.",
                "Liga a uma classe de opções tipada e injeta IOptions<T>.",
            ),
        ],
        "challenge": (
            "Que valor ganha?",
            "O appsettings.json define Mail:Host como smtp.prod, o appsettings.Development.json define localhost, e a variável de ambiente Mail__Host está definida como sandbox. Qual é usado em Development?",
            "Os fornecedores são acrescentados por ordem e o último ganha.",
            "sandbox - as variáveis de ambiente entram depois dos fornecedores JSON, e o __ mapeia para o separador de dois pontos.",
        ),
        "key_points": [
            "A configuração é um conjunto de fornecedores em camadas.",
            "O último fornecedor ganha.",
            "O ASPNETCORE_ENVIRONMENT escolhe o ficheiro do ambiente.",
            "O padrão de opções liga uma secção a uma classe.",
            "O ValidateOnStart transforma má configuração num arranque falhado.",
        ],
        "questions": [
            ("Que fornecedor tem a prioridade mais alta por omissão?", "As variáveis de ambiente acrescentadas depois dos ficheiros JSON", ["O appsettings.json", "O appsettings.Development.json", "Os valores fixos no código"], "Os fornecedores são acrescentados, por isso o último ganha; as variáveis de ambiente vêm depois dos ficheiros JSON.", 0),
            ("Como nomeia uma variável de ambiente uma chave aninhada?", "Mail__Host, com dois underscores", ["Mail.Host no nome", "MAIL_HOST com um underscore", "Mail:Host no nome"], "O duplo underscore é o separador que mapeia para os dois pontos na chave de configuração.", 1),
            ("O que faz o ValidateOnStart?", "Faz a app falhar no arranque quando as opções são inválidas", ["Valida cada pedido", "Salta a ligação", "Recarrega o ficheiro quando muda"], "Corre os delegados de validação durante o arranque, por isso uma chave má para a publicação em vez de um pedido mais tarde.", 2),
            ("Onde deve viver uma palavra-passe de base de dados no desenvolvimento?", "Nos segredos de utilizador, fora do repositório", ["No appsettings.Development.json no repositório", "Numa constante no DbContext", "No launchSettings.json no repositório"], "Os segredos de utilizador vivem no perfil do programador, por isso o valor nunca entra no controlo de versões.", 3),
            ("O que dá o IOptions<T> a uma classe?", "Uma cópia tipada da sua secção de configuração", ["Uma ligação viva à base de dados", "Uma instância de logger", "Uma tabela de encaminhamento"], "A ligação acontece uma vez, e a classe lê propriedades em vez de chaves em strings mágicas.", 1),
            ("Que nome de ambiente trata o ASP.NET Core de forma especial?", "Development, que ativa a página de exceção do programador", ["Local, que ativa HTTPS", "Test, que desativa o registo", "Debug, que ativa o recarregamento rápido"], "O ambiente de alojamento decide que ficheiro JSON carrega e se o middleware só de programador corre.", 2),
            ("Porque é uma string de ligação fixa no código um problema?", "Não pode diferir por ambiente sem nova compilação", ["É mais lenta do que a configuração", "Parte as migrações", "Desativa o agrupamento de ligações"], "Ambientes diferentes precisam de valores diferentes; a configuração mantém a compilação igual em todo o lado.", 3),
            ("Qual é a forma mais barata de provar que a configuração está certa?", "Falhar no arranque com uma mensagem clara", ["Registar um aviso em cada pedido", "Acrescentar uma verificação de nulo em cada classe", "Documentar as chaves no README"], "Uma falha no arranque é imediata e sem ambiguidade, enquanto um nulo em execução pode aparecer horas depois num só caminho.", 0),
        ],
    },
    {
        "title": "Autenticação e autorização",
        "description": "Verifica quem chama, depois decide o que pode fazer - e mantém 401 e 403 separados.",
        "reading": [
            "A autenticação responde quem chama; a autorização responde o que pode fazer. O AddAuthentication registra os esquemas e o UseAuthentication constrói o HttpContext.User a partir do token ou do cookie.",
            "As políticas combinam requisitos sobre declarações e papéis. O RequireAuthorization aplica-as a endpoints de minimal API, e o [Authorize] faz o mesmo nos controladores, com um nome de política opcional.",
        ],
        "why": "Proteger um endpoint é uma decisão em duas partes fácil de fazer só a metade: uma rota com autenticação mas sem autorização serve alegremente chamadores anónimos, e esse erro já chegou a produtos reais.",
        "use_cases": [
            ("APIs com JWT", "Um token bearer leva o id do utilizador e os âmbitos, verificados em cada pedido."),
            ("Administração por papel", "Uma política exige a declaração admin nas rotas de administração."),
        ],
        "sections": [
            (
                "Uma política sobre uma declaração",
                "A política é nomeada uma vez e reutilizada em cada endpoint que precisa dela.",
                '''builder.Services.AddAuthorization(o =>
    o.AddPolicy("admin", p => p.RequireClaim("role", "admin")));

app.MapGet("/admin/users", () => Results.Ok(users))
   .RequireAuthorization("admin");''',
                "Sem token      -> 401\nVálido, sem declaração -> 403\nCom declaração admin   -> 200",
            ),
            (
                "Ler quem chama",
                "O ClaimsPrincipal expõe as declarações que o esquema produziu.",
                '''app.MapGet("/me", (ClaimsPrincipal user) =>
{
    var id = user.FindFirstValue(ClaimTypes.NameIdentifier);
    return id is null ? Results.Unauthorized() : Results.Ok(new { id });
}).RequireAuthorization();''',
                "GET /me com um token bearer -> 200 {\"id\":\"42\"}",
            ),
        ],
        "mistakes": [
            (
                "Confiar na interface para esconder ligações de administração",
                "Esconder um botão não é controlo de acesso; o endpoint continua alcançável com curl.",
                "Exige uma política no próprio endpoint, não só na interface.",
            ),
            (
                "Devolver 403 quando falta o token",
                "O cliente não consegue distinguir que precisa de iniciar sessão de que lhe falta uma permissão.",
                "Envia 401 sem credenciais válidas e 403 só quando quem chama está autenticado e não tem permissão.",
            ),
        ],
        "challenge": (
            "Que código está certo?",
            "Um pedido anónimo chega a um endpoint protegido; um utilizador com sessão mas sem a declaração admin chega ao endpoint de administração. Que estado recebe cada um?",
            "Duas perguntas diferentes: identidade e permissão.",
            "401 para o pedido anónimo, 403 para o utilizador autenticado sem a declaração.",
        ),
        "key_points": [
            "A autenticação identifica; a autorização decide.",
            "O UseAuthentication tem de correr antes do UseAuthorization.",
            "As políticas combinam declarações e papéis numa regra nomeada.",
            "O RequireAuthorization e o [Authorize] aplicam a política.",
            "401 significa sem identidade válida; 403 significa não permitido.",
        ],
        "questions": [
            ("O que significa uma resposta 401?", "Não foram apresentadas credenciais válidas", ["Quem chama está autenticado mas não tem permissão", "A rota não existe", "O token expirou e foi renovado"], "O 401 é sobre identidade: o pedido não tem token nem cookie válido, por isso o cliente deve autenticar-se.", 0),
            ("O que significa uma resposta 403?", "Quem chama está autenticado mas não tem permissão", ["Quem chama não enviou token", "O servidor caiu", "A rota exige HTTPS"], "A autorização correu e recusou: a identidade é conhecida, a política falhou.", 1),
            ("Que chamada registra uma política nomeada?", "AddAuthorization com AddPolicy", ["AddAuthentication com AddScheme", "UseRouting", "MapControllers"], "O AddPolicy define o nome e os requisitos, que os endpoints depois referem pelo nome.", 2),
            ("Porque esconder uma ligação de administração não basta?", "O endpoint continua a poder ser chamado diretamente", ["As ligações ficam em cache no browser", "O Razor não consegue esconder ligações", "Parte o layout"], "Só uma verificação no servidor protege os dados; a interface é uma conveniência, não um controlo.", 3),
            ("O que faz RequireAuthorization(\"admin\") numa rota de minimal API?", "Aplica a política nomeada a esse endpoint", ["Acrescenta a rota à área de administração", "Exige o papel admin na interface", "Salta a autenticação"], "Liga a política como metadados do endpoint, que o middleware de autorização avalia em cada pedido.", 1),
            ("De onde vem o HttpContext.User?", "Do esquema de autenticação escolhido para o pedido", ["De um cabeçalho que o controlador define", "Sempre do cookie de sessão", "Dos parâmetros da rota"], "O UseAuthentication corre o esquema, que valida o token e constrói o ClaimsPrincipal.", 2),
            ("O que acontece se o UseAuthorization correr antes do UseAuthentication?", "As rotas protegidas falham porque o utilizador ainda é anónimo", ["A app recusa arrancar", "O token é validado duas vezes", "A autorização é saltada"], "A ordem importa: a autorização lê o principal que a autenticação ainda não produziu.", 3),
            ("Que tipo de declaração costuma ter o id do utilizador num JWT?", "A declaração sub, mapeada para NameIdentifier por omissão", ["A declaração role", "A declaração iss", "A declaração exp"], "O sub identifica o sujeito; o handler JWT mapeia-o para ClaimTypes.NameIdentifier a menos que o mapeamento seja desligado.", 0),
        ],
    },
    {
        "title": "Testes com WebApplicationFactory",
        "description": "Arranca a cadeia real em memória, troca a base de dados e verifica estado e JSON.",
        "reading": [
            "O WebApplicationFactory<Program> arranca a app em memória com o TestServer, por isso os pedidos passam pelo encaminhamento, pela injeção e pelo middleware sem porta. O Program tem de ser alcançável, o que no alojamento minimal significa uma declaração public partial class Program.",
            "A fábrica expõe o WithWebHostBuilder, onde os serviços são substituídos: o DbContext aponta para uma base de dados em memória ou num contentor, e os clientes externos passam a falsos.",
        ],
        "why": "Os testes de integração provam a ligação que os testes unitários saltam: ligação de modelos, filtros, ordem do middleware e serialização. Em ASP.NET Core essa camada é barata de testar, por isso não há desculpa para a publicar por verificar.",
        "use_cases": [
            ("Contratos de endpoint", "Verifica que o POST devolve 201 com Location e que um corpo mau devolve 400."),
            ("Autorização", "Envia um pedido com e sem token e verifica 401 e 200."),
        ],
        "sections": [
            (
                "Um teste contra a cadeia real",
                "O cliente é o mesmo HttpClient que o frontend usaria.",
                '''public class ItemsTests : IClassFixture<WebApplicationFactory<Program>>
{
    private readonly HttpClient _client;

    public ItemsTests(WebApplicationFactory<Program> factory)
        => _client = factory.CreateClient();

    [Fact]
    public async Task Missing_item_returns_404()
    {
        var response = await _client.GetAsync("/items/999");
        Assert.Equal(HttpStatusCode.NotFound, response.StatusCode);
    }
}''',
                "Passed! - Failed: 0, Passed: 1",
            ),
            (
                "Trocar a base de dados",
                "O anfitrião de teste substitui o registo, por isso a app fala com um armazenamento isolado.",
                '''var factory = new WebApplicationFactory<Program>()
    .WithWebHostBuilder(b => b.ConfigureServices(services =>
    {
        services.RemoveAll<DbContextOptions<AppDb>>();
        services.AddDbContext<AppDb>(o => o.UseInMemoryDatabase("tests"));
    }));''',
                "O mesmo endpoint passa a ler a base de dados em memória",
            ),
        ],
        "mistakes": [
            (
                "Testar só a camada de serviço",
                "A ligação, os códigos de estado e a ordem do middleware ficam por verificar, que é onde vivem a maioria das regressões.",
                "Acrescenta uns quantos testes de integração por controlador ou grupo de endpoints.",
            ),
            (
                "Partilhar uma base de dados entre testes",
                "A ordem dos testes muda os dados e a suite fica instável.",
                "Cria uma base de dados nova por classe de teste, ou reinicia-a na fixture.",
            ),
        ],
        "challenge": (
            "Porque não compila WebApplicationFactory<Program>?",
            "A fábrica não encontra o tipo Program depois de acrescentar o projeto de teste. O que falta?",
            "As instruções de topo escondem a classe gerada.",
            "Acrescenta `public partial class Program { }` no fim do Program.cs para o projeto de teste o poder referir.",
        ),
        "key_points": [
            "O WebApplicationFactory corre a app em memória.",
            "O Program tem de ser public e partial para a fábrica.",
            "O WithWebHostBuilder substitui serviços para o teste.",
            "O HttpClient passa pelo middleware real.",
            "Dados novos por teste mantêm a suite determinística.",
        ],
        "questions": [
            ("O que substitui o WebApplicationFactory?", "O servidor de rede, mantendo o resto da cadeia", ["A tabela de encaminhamento", "O contentor de injeção por inteiro", "O serializador JSON"], "Aloja a app no TestServer, por isso os pedidos saltam o socket mas mantêm encaminhamento, middleware e injeção.", 0),
            ("Porque declarar `public partial class Program`?", "Para o projeto de teste poder referir o tipo de entrada", ["Para ativar as instruções de topo", "Para expor o contentor de injeção", "Para ligar o modo de desenvolvimento"], "As instruções de topo geram uma classe Program interna; torná-la public e partial deixa a fábrica usá-la como argumento de tipo.", 1),
            ("O que permite o WithWebHostBuilder?", "Mudar serviços e configuração para um anfitrião de teste", ["Correr a app noutra porta", "Saltar a autenticação", "Compilar a app duas vezes"], "Dá um ponto de extensão onde os registos são substituídos antes de o anfitrião de teste arrancar.", 2),
            ("Qual é a principal vantagem sobre um teste unitário do handler?", "Verifica ligação, middleware e códigos de estado em conjunto", ["Corre mais depressa", "Não precisa de verificações", "Evita a base de dados por completo"], "Os testes unitários não veem a camada HTTP; o teste de integração prova que o pedido chega ao endpoint e a resposta está bem formada.", 3),
            ("Como verificas um 201 com cabeçalho Location?", "Verificas response.StatusCode e response.Headers.Location", ["Verificas só o texto do corpo", "Lês o URI do pedido", "Verificas os registos do servidor"], "O estado e o cabeçalho Location são o contrato de um endpoint de criação.", 1),
            ("Porque remover o DbContextOptions existente antes de acrescentar o de teste?", "Dois fornecedores registados juntos tornam o contentor ambíguo", ["O antigo é só de leitura", "O EF Core recusa memória por omissão", "Acelera o arranque"], "Remover o registo de produção deixa exatamente um fornecedor, por isso a app resolve a base de dados de teste.", 2),
            ("Que problema causa uma base de dados partilhada?", "Os testes dependem das linhas e da ordem uns dos outros", ["Os testes correm mais devagar", "O cliente não pode enviar JSON", "A fábrica não arranca"], "O estado mutável partilhado torna os resultados dependentes da ordem; o isolamento é o que dá sentido às falhas.", 3),
            ("Que pedido prova que a autorização funciona?", "A mesma rota sem token e com um token válido", ["Dois pedidos com o mesmo token", "Um pedido a uma rota pública", "Um pedido com corpo vazio"], "401 sem credenciais e 200 com elas é o par que mostra que a política é aplicada.", 0),
        ],
    },
]
