"""Conteudo do track Spring Boot em pt-PT.

Espelho de spring.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "O contentor IoC, controladores REST e dados por convenção."

MODULES = [
    {
        "title": "Beans e injeção de dependências",
        "description": "Como o contentor descobre, cria e liga os teus objetos.",
        "reading": [
            "Uma aplicação Spring começa por criar um ApplicationContext. A varredura de componentes encontra classes anotadas com @Component, @Service ou @Repository, e o contexto instancia cada uma como um bean.",
            "As dependências chegam pelo construtor, o que torna impossível construir um bean num estado inválido e mantém a classe testável sem contentor. Os métodos @Bean numa classe @Configuration cobrem tipos de terceiros que não podes anotar.",
        ],
        "why": "Tudo o resto no Spring - transações, segurança, web - é um bean. Se a ligação não for clara, uma anotação que não faz nada em silêncio é indistinguível de uma que funciona, e a depuração começa na camada errada.",
        "use_cases": [
            ("Camada de serviço", "Um serviço depende de repositórios pelo construtor e continua uma classe simples nos testes."),
            ("Clientes de terceiros", "Um método @Bean constrói e configura um objeto de biblioteca que o Spring depois injeta."),
        ],
        "sections": [
            (
                "Injeção pelo construtor",
                "Um só construtor significa que o Spring não precisa da anotação @Autowired.",
                '''@Service
public class ItemService {
    private final ItemRepository repository;

    public ItemService(ItemRepository repository) {
        this.repository = repository;
    }

    public Item find(long id) {
        return repository.findById(id)
            .orElseThrow(() -> new ItemNotFoundException(id));
    }
}''',
                "O contexto cria o ItemRepository primeiro e passa-o ao construtor",
            ),
            (
                "Um bean para um tipo que não podes anotar",
                "O nome do método é o nome do bean; o tipo de retorno é o que é injetado.",
                '''@Configuration
public class ClockConfig {
    @Bean
    Clock clock() {
        return Clock.systemUTC();
    }
}''',
                "Qualquer bean com um parâmetro Clock no construtor recebe o relógio UTC",
            ),
        ],
        "mistakes": [
            (
                "Usar injeção em campos",
                "A classe não pode ser criada sem reflexão, a dependência fica escondida da API e um campo final é impossível.",
                "Injeta pelo construtor e mantém o campo final.",
            ),
            (
                "Assumir que um bean é criado por pedido",
                "O singleton é o padrão, por isso o estado mutável num bean é partilhado por todos os pedidos.",
                "Mantém os beans sem estado, ou escolhe o âmbito de propósito.",
            ),
        ],
        "challenge": (
            "Porque falha o arranque da app?",
            "Dois beans implementam PaymentGateway e um serviço pede um parâmetro PaymentGateway. O que reporta o contexto, e que opções há?",
            "Há mais do que um candidato para um ponto de injeção.",
            "NoUniqueBeanDefinitionException; resolve com @Primary num dos beans, @Qualifier no ponto de injeção, ou uma condição que deixe só um.",
        ),
        "key_points": [
            "A varredura de componentes transforma classes anotadas em beans.",
            "A injeção pelo construtor é o padrão e a recomendação.",
            "Os beans são singletons a menos que um âmbito diga o contrário.",
            "O @Bean cobre tipos que não podes anotar.",
            "Dois candidatos precisam de @Primary ou @Qualifier.",
        ],
        "questions": [
            ("O que procura a varredura de componentes?", "Classes anotadas com @Component e as suas especializações", ["Todas as classes do pacote", "Só métodos @Bean", "Classes que implementam Serializable"], "O scanner registra os tipos anotados, e é por isso que @Service e @Repository são encontrados sem configuração extra.", 0),
            ("Porque se prefere a injeção pelo construtor?", "A dependência é explícita e o objeto não pode existir a meio", ["É mais rápida no arranque", "Permite dependências nulas", "Remove a necessidade de contentor"], "Um campo final definido no construtor garante uma instância válida e funciona igual num teste unitário simples.", 1),
            ("Qual é o âmbito de bean por omissão?", "Singleton", ["Prototype", "Request", "Session"], "Uma instância por contexto é criada e partilhada, o que só é seguro para beans sem estado.", 2),
            ("Quando precisas de @Qualifier?", "Quando vários beans servem um ponto de injeção", ["Quando um bean é lazy", "Quando o bean é prototype", "Quando a classe não tem interface"], "O qualifier diz qual candidato usar, e o @Primary é a alternativa quando um é o padrão óbvio.", 3),
            ("O que significa o tipo de retorno de um método @Bean para a injeção?", "O bean pode ser injetado por esse tipo", ["O método é chamado por pedido", "A classe não é um componente", "O tipo tem de ser final"], "O contexto registra a instância devolvida com o nome do método e o tipo declarado.", 1),
            ("O que se parte quando um singleton guarda estado de pedido?", "Pedidos concorrentes sobrepõem-se nos dados uns dos outros", ["O contexto cria duas instâncias", "As transações deixam de funcionar", "O bean fica lazy"], "Uma instância é partilhada, por isso os dados por pedido pertencem a uma variável local ou a um bean de âmbito de pedido.", 2),
            ("Porque preferir interfaces nos parâmetros do construtor?", "O serviço depende de um contrato que os testes podem falsificar", ["O Spring não pode injetar classes", "Acelera a criação de proxies", "Remove a necessidade de anotações"], "Um teste pode passar um stub que implementa a interface, por isso o contentor não é preciso para exercitar a lógica.", 3),
            ("Que retorno de ciclo de vida corre depois de todas as dependências injetadas?", "Um método anotado com @PostConstruct", ["O construtor", "O método main", "O primeiro pedido HTTP"], "É o local suportado para inicialização que precisa dos colaboradores injetados.", 0),
        ],
    },
    {
        "title": "Controladores REST e JPA",
        "description": "Expõe endpoints JSON e persiste entidades sem escrever SQL à mão.",
        "reading": [
            "Um @RestController devolve objetos que o Jackson serializa. O @GetMapping, o @PostMapping e os semelhantes mapeiam métodos HTTP, enquanto o ResponseEntity ou o @ResponseStatus definem o estado.",
            "O Spring Data JPA transforma interfaces de repositório em implementações. As entidades são geridas dentro de uma transação, as mudanças são descarregadas no commit, e as associações lazy carregam no primeiro acesso.",
        ],
        "why": "A persistência é onde um controlador deixa de ser um adaptador fino: uma relação lazy serializada fora da transação falha, e uma consulta não planeada por linha transforma um endpoint de lista numa tempestade na base de dados.",
        "use_cases": [
            ("API CRUD", "Um repositório, um serviço e um controlador cobrem os endpoints habituais."),
            ("Modelos de leitura", "Uma consulta de projeção alimenta um painel sem carregar entidades inteiras."),
        ],
        "sections": [
            (
                "Um controlador que define o estado",
                "O cabeçalho location é construído a partir do id criado.",
                '''@RestController
@RequestMapping("/items")
public class ItemController {
    private final ItemService service;

    public ItemController(ItemService service) { this.service = service; }

    @PostMapping
    public ResponseEntity<Item> create(@RequestBody Item item) {
        Item saved = service.create(item);
        return ResponseEntity.created(URI.create("/items/" + saved.getId())).body(saved);
    }
}''',
                "POST /items -> 201 Created, Location: /items/8",
            ),
            (
                "Um repositório com consulta derivada",
                "O nome do método é a consulta; o Spring Data constrói a implementação.",
                '''public interface ItemRepository extends JpaRepository<Item, Long> {
    List<Item> findByPriceGreaterThanOrderByName(double price);
}''',
                "select * from item where price > ? order by name",
            ),
        ],
        "mistakes": [
            (
                "Serializar entidades com relações lazy",
                "O Jackson toca na associação fora da transação e lança LazyInitializationException, ou carrega metade da base de dados.",
                "Devolve DTOs construídos dentro da transação, ou usa um fetch join ou uma projeção.",
            ),
            (
                "Construir uma entidade nova a partir do corpo do pedido",
                "O cliente pode definir o id e sobrepor outra linha.",
                "Mapeia só os campos permitidos e carrega a entidade existente pelo id.",
            ),
        ],
        "challenge": (
            "Porque faz o endpoint de lista 101 consultas?",
            "Um pedido devolve 100 itens e cada um tem uma categoria lazy, e o registo de SQL mostra 101 selects. Qual é a correção?",
            "Uma consulta para a lista mais uma por item.",
            "Carrega a associação com um join fetch (ou um entity graph), ou projeta diretamente num DTO, para ser uma só consulta.",
        ),
        "key_points": [
            "O @RestController serializa o objeto devolvido.",
            "O ResponseEntity define estado, cabeçalhos e corpo.",
            "O JpaRepository dá CRUD e consultas derivadas.",
            "As mudanças são descarregadas no commit dentro da transação.",
            "As associações lazy precisam de um plano de carregamento antes de serializar.",
        ],
        "questions": [
            ("O que acrescenta o @RestController ao @Controller?", "O valor de retorno é escrito como corpo da resposta", ["Ativa transações", "Varre repositórios", "Acrescenta um filtro de segurança"], "Junta o @Controller e o @ResponseBody, por isso um objeto devolvido é serializado em vez de ser resolvido como nome de view.", 0),
            ("Como devolves 201 com um cabeçalho Location?", "ResponseEntity.created(uri).body(entity)", ["Devolver a entidade com @ResponseStatus(CREATED)", "Devolver uma String com a URL", "Lançar uma CreatedException"], "O ResponseEntity dá controlo sobre o estado e os cabeçalhos num só valor de retorno.", 1),
            ("Quando descarrega o JPA as mudanças pendentes?", "No commit da transação, ou antes numa consulta à mesma tabela", ["Em cada chamada a um setter", "Só quando a entidade é apagada", "No encerramento da aplicação"], "O contexto de persistência agrupa as mudanças e descarrega-as antes do commit ou quando uma consulta precisa do novo estado.", 2),
            ("Porque falha uma associação lazy durante a serialização?", "A transação e o contexto de persistência já estão fechados", ["O Jackson não consegue ler coleções", "A entidade é desanexada pela base de dados", "A relação é sempre nula"], "Aceder a um proxy não inicializado fora de um contexto aberto lança LazyInitializationException.", 3),
            ("O que faz um nome de consulta derivada como findByPriceGreaterThan?", "O Spring Data gera a consulta a partir do nome do método", ["Corre uma string SQL nativa", "Guarda o resultado em cache", "Chama um procedimento armazenado"], "O analisador mapeia o nome para uma consulta por critérios, e é por isso que renomear um método muda o SQL.", 1),
            ("Porque construir um DTO em vez de devolver a entidade?", "Controla os campos expostos e a forma da consulta", ["As entidades não podem ser serializadas pelo Jackson", "Os DTOs são exigidos pelo JPA", "Evita a transação"], "Um DTO mantém colunas internas e relações lazy fora do JSON e pode ser preenchido por uma projeção.", 2),
            ("Que anotação marca uma classe como entidade JPA?", "@Entity", ["Só @Table", "@Component", "@Repository"], "O @Entity registra a classe na unidade de persistência; o @Table personaliza o nome da tabela.", 3),
            ("Qual é o risco de confiar no id do corpo do pedido?", "Um cliente pode atualizar um registo diferente do pretendido", ["O id é ignorado pelo JPA", "A transação é revertida", "O Jackson recusa o campo"], "A atribuição em massa deixa quem chama escolher o identificador; carrega a linha pelo id do caminho e mapeia os campos permitidos.", 0),
        ],
    },
    {
        "title": "Configuração e perfis",
        "description": "Externaliza definições com propriedades, configuração tipada e perfis por ambiente.",
        "reading": [
            "O application.properties ou o application.yml tem os valores por omissão, e o application-{profile}.properties sobrepõe-se a eles. Os perfis são ativados por spring.profiles.active ou por uma variável de ambiente.",
            "O @ConfigurationProperties liga um prefixo a uma classe com ligação relaxada, por isso mail.host mapeia para um campo host. As anotações de validação nessa classe param a app quando falta um valor.",
        ],
        "why": "Um valor que difere entre teste e produção não é código, e um valor em falta não deve aparecer como nulo três camadas abaixo. Os perfis mais as propriedades tipadas tornam a diferença visível no arranque.",
        "use_cases": [
            ("Local contra nuvem", "Um perfil dev aponta para localhost, a produção lê a URL do ambiente."),
            ("Interruptores de funcionalidade", "Uma propriedade liga uma integração sem nova compilação."),
        ],
        "sections": [
            (
                "Configuração tipada com validação",
                "Um host em falta falha o contexto com uma mensagem clara.",
                '''@ConfigurationProperties(prefix = "mail")
@Validated
public record MailProperties(
    @NotBlank String host,
    @DefaultValue("587") int port) {}''',
                "mail.host em falta -> a aplicação recusa arrancar, nomeando a propriedade",
            ),
            (
                "Uma sobreposição por perfil",
                "O ficheiro base tem o valor por omissão e o ficheiro do perfil muda-o.",
                '''# application.yml
mail:
  host: smtp.prod.example
  port: 587

# application-dev.yml
mail:
  host: localhost
  port: 1025''',
                "spring.profiles.active=dev -> host localhost, port 1025",
            ),
        ],
        "mistakes": [
            (
                "Ler valores com @Value em todo o lado",
                "As chaves são strings espalhadas pelo código, por isso um nome mudado compila e falha em execução.",
                "Liga um prefixo a uma classe @ConfigurationProperties tipada e injeta essa.",
            ),
            (
                "Guardar credenciais de produção no repositório",
                "O repositório passa a ser a fuga e a rotação obriga a reescrever o histórico.",
                "Mantém os segredos fora dos ficheiros e lê-os do ambiente ou de um gestor de segredos.",
            ),
        ],
        "challenge": (
            "Que valor é usado?",
            "O application.yml define mail.port como 587, o application-prod.yml define 25, e MAIL_PORT=2525 está exportado com o perfil prod ativo. Que porta usa a app?",
            "O Spring Boot tem uma ordem documentada de fontes de propriedades.",
            "2525 - as variáveis de ambiente valem mais do que os ficheiros de perfil, que valem mais do que o ficheiro por omissão.",
        ),
        "key_points": [
            "Os ficheiros de propriedades têm os valores por omissão; os de perfil sobrepõem-se.",
            "A ligação relaxada mapeia chaves em kebab-case para campos.",
            "O @ConfigurationProperties é a forma tipada de ler um prefixo.",
            "A validação na classe de propriedades falha o arranque.",
            "As variáveis de ambiente valem mais do que os ficheiros.",
        ],
        "questions": [
            ("O que ativa o application-prod.yml?", "O perfil prod estar ativo", ["Só o nome do ficheiro", "Um @Profile na classe principal", "A compilação de produção"], "Os ficheiros por perfil só carregam quando o perfil está ativo, através de spring.profiles.active ou de uma variável de ambiente.", 0),
            ("O que é a ligação relaxada?", "Chaves em kebab-case, camelCase ou com underscores mapeiam para o mesmo campo", ["Qualquer chave é aceite sem prefixo", "As propriedades são lidas de forma lazy", "Os valores por omissão são gerados"], "O ligador normaliza os nomes, por isso mail.smtp-host e mail.smtpHost preenchem a mesma propriedade.", 1),
            ("Porque acrescentar @Validated a uma classe @ConfigurationProperties?", "Valores inválidos ou em falta falham o arranque", ["Ativa a cache", "Ativa um perfil", "Recarrega o ficheiro"], "As restrições são verificadas quando as propriedades são ligadas, por isso a má configuração é apanhada antes de servir tráfego.", 2),
            ("Que fonte vale mais do que o application.yml?", "Uma variável de ambiente com a chave correspondente", ["Um valor num campo @Value", "O valor por omissão no código", "Um comentário no ficheiro"], "As variáveis de ambiente entram mais tarde na ordem das fontes, por isso sobrepõem-se aos ficheiros empacotados.", 3),
            ("O que liga @ConfigurationProperties(prefix = \"mail\")?", "Cada chave mail.* aos campos da classe", ["Só mail.host", "Todo o ambiente", "A classe a uma tabela da base de dados"], "O prefixo escolhe a subárvore e os campos mapeiam por nome, o que remove as procuras @Value chave a chave.", 1),
            ("De onde deve vir uma palavra-passe de base de dados em produção?", "Do ambiente ou de um gestor de segredos", ["Do application.yml no repositório", "De uma constante no repositório", "Da pasta de recursos de teste"], "Os ficheiros empacotados são legíveis por quem tenha o artefacto, por isso os segredos vêm do ambiente de execução.", 2),
            ("O que acontece quando falta uma propriedade obrigatória e a validação está ligada?", "A aplicação falha o arranque", ["O campo fica nulo em execução", "A propriedade é saltada", "É registado um aviso"], "Falhar depressa é o objetivo: a publicação para em vez de falhar num pedido que precisa do valor.", 3),
            ("Porque manter um perfil dev em vez de editar o ficheiro principal?", "O mesmo artefacto corre em todo o lado com um perfil diferente", ["Os perfis carregam mais depressa", "O ficheiro principal não pode ter valores por omissão", "Os perfis desativam a validação"], "A configuração fica fora da compilação, e é isso que torna um artefacto publicável em todos os ambientes.", 0),
        ],
    },
    {
        "title": "Validação e tratamento de erros",
        "description": "Rejeita entrada má à entrada e responde a falhas com uma forma JSON consistente.",
        "reading": [
            "As anotações jakarta.validation num corpo de pedido, combinadas com @Valid, fazem o Spring validar antes de o método correr. Uma falha passa a MethodArgumentNotValidException com os erros de campo.",
            "O @RestControllerAdvice junta métodos @ExceptionHandler para a aplicação toda, por isso cada erro sai com o mesmo corpo de detalhes de problema em vez de um rasto de pilha ou de uma página HTML.",
        ],
        "why": "Uma API é julgada pelas suas falhas. Corpos de erro consistentes deixam os clientes mostrar uma mensagem de campo, e um tratador que esconde detalhes internos evita fugas e mantém o rasto no registo.",
        "use_cases": [
            ("APIs de formulário", "Cada erro de campo volta à entrada que o causou."),
            ("Erros de domínio", "Uma exceção de não encontrado ou de conflito passa a 404 ou 409 com mensagem."),
        ],
        "sections": [
            (
                "Validar o corpo",
                "@Valid dispara as anotações; o handler só vê dados válidos.",
                '''public record CreateItem(
    @NotBlank String name,
    @Positive double price) {}

@PostMapping
public ResponseEntity<Item> create(@Valid @RequestBody CreateItem body) { ... }''',
                "POST {\"name\":\"\",\"price\":-1} -> 400 com erros para name e price",
            ),
            (
                "Um tratador para a app toda",
                "O advice interceta a exceção e constrói a resposta.",
                '''@RestControllerAdvice
public class ApiErrors {
    @ExceptionHandler(ItemNotFoundException.class)
    public ProblemDetail notFound(ItemNotFoundException e) {
        ProblemDetail p = ProblemDetail.forStatus(404);
        p.setDetail(e.getMessage());
        return p;
    }
}''',
                "GET /items/99 -> 404 {\"status\":404,\"detail\":\"Item 99 not found\"}",
            ),
        ],
        "mistakes": [
            (
                "Apanhar Exception em todos os controladores",
                "O mesmo código é copiado em todo o lado e uma rota esquecida deixa escapar um rasto de pilha.",
                "Centraliza o mapeamento num @RestControllerAdvice.",
            ),
            (
                "Devolver 200 com um campo de erro",
                "Clientes, proxies e monitorização leem-no como sucesso.",
                "Usa o estado que corresponde ao resultado e guarda a mensagem no corpo.",
            ),
        ],
        "challenge": (
            "Que código para um email repetido?",
            "O payload é válido mas o email já existe. 400, 409 ou 422?",
            "O pedido está bem; o estado não.",
            "409 Conflict, lançado pelo serviço e mapeado no advice.",
        ),
        "key_points": [
            "O @Valid corre a validação de beans antes do método.",
            "Os erros de campo chegam como MethodArgumentNotValidException.",
            "O @RestControllerAdvice centraliza o mapeamento de erros.",
            "O ProblemDetail dá um corpo de erro padrão.",
            "Nunca exponhas rastos de pilha aos clientes.",
        ],
        "questions": [
            ("O que faz @Valid num corpo de pedido?", "Corre as anotações de validação antes de o método executar", ["Converte o corpo em JSON", "Verifica a base de dados", "Acrescenta um filtro de segurança"], "O validador inspeciona o objeto e lança quando uma restrição falha, por isso o handler só recebe dados válidos.", 0),
            ("Que exceção leva os erros de campo de um corpo inválido?", "MethodArgumentNotValidException", ["IllegalArgumentException", "DataIntegrityViolationException", "HttpMessageNotReadableException"], "Embrulha o resultado da ligação, e o tratador por omissão mapeia-a para um 400 com as mensagens de campo.", 1),
            ("A que se aplica o @RestControllerAdvice?", "A tratadores de exceção e ligações em todos os controladores", ["Só ao controlador anotado", "Aos repositórios", "Ao contexto de teste"], "O advice é registado globalmente, e é por isso que uma classe pode definir o contrato de erro da API.", 2),
            ("Que estado serve a uma chave única repetida?", "409 Conflict", ["400 Bad Request", "404 Not Found", "500 Internal Server Error"], "O pedido está bem formado mas entra em conflito com o estado existente, que é o que o 409 exprime.", 3),
            ("O que deve o cliente ver numa exceção inesperada?", "Um corpo 500 genérico, com o rasto só no registo", ["O rasto de pilha", "A instrução SQL", "Um 200 vazio"], "Os detalhes internos ajudam atacantes e confundem clientes; o registo guarda o diagnóstico.", 1),
            ("Porque validar no serviço além do controlador?", "Alguns chamadores não passam pela camada web", ["A validação no controlador é opcional", "A validação de beans não é fiável", "Torna a API mais rápida"], "Uma tarefa agendada ou outro serviço chama o mesmo método, por isso a regra pertence onde o invariante é imposto.", 2),
            ("O que te dá o ProblemDetail?", "Uma forma de erro padrão com estado, título e detalhe", ["Um serializador de rastos de pilha", "Uma política de repetição", "Um grupo de validação"], "Segue o RFC 7807, por isso os clientes podem ler erros de qualquer endpoint da mesma forma.", 3),
            ("Que anotação mapeia uma exceção para uma resposta?", "@ExceptionHandler", ["Só @ResponseStatus", "Só @ControllerAdvice", "@Valid"], "O @ExceptionHandler nomeia a exceção, e devolver um corpo mais um estado produz a resposta.", 0),
        ],
    },
    {
        "title": "Testes com MockMvc e Boot Test",
        "description": "Testes de fatia para a camada web e testes de contexto completo para a ligação.",
        "reading": [
            "O @WebMvcTest carrega só a fatia web: controladores, filtros e o advice, com os serviços falsificados. O MockMvc envia um pedido pelo despachante sem servidor.",
            "O @SpringBootTest arranca o contexto todo para testes de integração, e o @MockitoBean substitui um bean que não deve correr a sério. O Testcontainers dá uma base de dados real quando a consulta importa.",
        ],
        "why": "Dois tipos de teste apanham erros diferentes: o teste de fatia prova o contrato HTTP depressa, e o teste completo prova a ligação. Usar só um deles deixa metade do sistema por verificar.",
        "use_cases": [
            ("Testes de contrato", "Um teste de fatia verifica o corpo 400 de um campo inválido."),
            ("Testes de repositório", "Um teste com contentor prova a consulta derivada e o mapeamento."),
        ],
        "sections": [
            (
                "Um teste da fatia web",
                "O serviço é um falso; o controlador e a serialização são reais.",
                '''@WebMvcTest(ItemController.class)
class ItemControllerTest {
    @Autowired MockMvc mvc;
    @MockitoBean ItemService service;

    @Test
    void missing_item_is_404() throws Exception {
        when(service.find(99)).thenThrow(new ItemNotFoundException(99));
        mvc.perform(get("/items/99"))
           .andExpect(status().isNotFound());
    }
}''',
                "Um teste, sem servidor, sem base de dados",
            ),
            (
                "Um teste de contexto completo",
                "Os beans reais estão ligados e a camada HTTP é exercitada.",
                '''@SpringBootTest(webEnvironment = RANDOM_PORT)
class ItemApiTest {
    @Autowired TestRestTemplate rest;

    @Test
    void creates_an_item() {
        var res = rest.postForEntity("/items", new CreateItem("x", 2.5), Item.class);
        assertThat(res.getStatusCode()).isEqualTo(HttpStatus.CREATED);
        assertThat(res.getHeaders().getLocation()).isNotNull();
    }
}''',
                "A app arranca numa porta aleatória e o pedido é real",
            ),
        ],
        "mistakes": [
            (
                "Usar @SpringBootTest em todos os testes",
                "O arranque do contexto domina a suite e o ciclo de retorno fica lento demais para usar.",
                "Usa um teste de fatia para a camada web ou de dados e guarda o contexto completo para a ligação.",
            ),
            (
                "Falsificar o repositório num teste de integração",
                "O teste não prova nada sobre a consulta nem o mapeamento, que é a parte mais provável de estar errada.",
                "Usa uma base de dados real, de preferência num contentor, para testes de repositório.",
            ),
        ],
        "challenge": (
            "Porque falha o arranque do teste de fatia?",
            "O @WebMvcTest falha porque falta o ItemService, embora ele exista na app. O que se espera aqui?",
            "A fatia não varre serviços.",
            "Declara o colaborador como falso, como @MockitoBean ItemService, para o controlador ter o que injetar.",
        ),
        "key_points": [
            "O @WebMvcTest carrega só a camada web.",
            "O MockMvc exercita o despachante sem servidor.",
            "O @MockitoBean substitui um bean no contexto.",
            "O @SpringBootTest cobre a ligação de ponta a ponta.",
            "Os testes de repositório precisam de uma base de dados real.",
        ],
        "questions": [
            ("O que carrega o @WebMvcTest?", "A camada web, com os restantes beans falsificados", ["A aplicação toda", "Só os repositórios", "Só as propriedades de configuração"], "A fatia mantém o teste rápido ao carregar controladores, filtros e advice sem os serviços nem a base de dados.", 0),
            ("O que faz o MockMvc?", "Envia um pedido pelo despachante e verifica a resposta", ["Arranca um servidor numa porta", "Chama o método do controlador diretamente", "Substitui a base de dados"], "Exercita o encaminhamento, a ligação, a validação e a serialização sem rede.", 1),
            ("Como forneces um serviço falso a um teste de fatia?", "Declaras-lo como @MockitoBean", ["Acrescentas @Component ao teste", "Usas @Autowired com nulo", "Arrancas o contexto completo"], "A anotação registra um falso no contexto de teste, por isso o controlador recebe-o em vez do serviço real.", 2),
            ("Quando é o @SpringBootTest a escolha certa?", "Quando a ligação entre camadas é o que precisas de verificar", ["Para cada método de controlador", "Quando não há camada de serviço", "Para testar um método privado"], "Arranca o contexto, que é exatamente o que prova que os beans e a configuração funcionam juntos.", 3),
            ("Porque testar um repositório com uma base de dados real?", "A tradução da consulta e o mapeamento são o código em teste", ["Os falsos não são permitidos em testes", "O contentor é mais rápido", "O Spring Data precisa de esquema na compilação"], "Um repositório falso não verifica nada sobre a consulta derivada, por isso um contentor dá SQL real e mapeamento real.", 1),
            ("O que verifica status().isBadRequest() no MockMvc?", "Que o código de estado da resposta é 400", ["Que o corpo tem uma mensagem", "Que o pedido foi recusado pela segurança", "Que o controlador não foi chamado"], "O comparador verifica o estado; as verificações do corpo são acrescentadas com jsonPath ou content().", 2),
            ("Qual é o custo de usar o contexto completo em todo o lado?", "Arranque lento por classe de teste e uma suite que desencoraja correr", ["Resultados instáveis", "Cobertura em falta", "Sem acesso aos beans"], "O arranque do contexto domina, por isso uma suite de testes completos fica lenta demais para o ciclo curto.", 3),
            ("Que teste prova que um 201 leva um cabeçalho Location?", "Um pedido completo a verificar o estado e o cabeçalho", ["Um teste unitário do serviço", "Um teste da entidade", "Uma leitura do código do controlador"], "Só a camada HTTP produz o cabeçalho, por isso a verificação tem de acontecer lá.", 0),
        ],
    },
]
