"""Conteudo do track Symfony em pt-PT.

Espelho de symfony.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "O framework PHP componentizado: routing, Doctrine, Twig e injeccao de dependencias."

MODULES = [
    {
        "title": "Routing e controllers",
        "description": "Liga uma URL a uma ação de controller e lê os dados do pedido que chegam.",
        "reading": [
            "O routing do Symfony liga um pedido HTTP a um controller. As rotas podem ser declaradas com atributos nos métodos do controller, em YAML ou em XML, e o router compara o caminho, o método e o host antes de enviar.",
            "Os controllers são serviços: são instanciados pelo container e podem receber dependências através do construtor. O objeto Request transporta parâmetros, ficheiros e cabeçalhos, e os parâmetros de rota tornam-se argumentos do método automaticamente.",
        ],
        "why": "Uma camada de routing previsível mantém os URLs estáveis e os controllers focados em tratar um pedido em vez de o analisar.",
        "use_cases": [
            ("Rotas por atributo", "Um método de controller carrega a sua rota directamente acima dele, mantendo a ligação visível."),
            ("Conversores de parâmetro", "Um segmento do caminho torna-se numa entidade Doctrine antes da ação correr."),
        ],
        "sections": [
            (
                "Um controller com rota por atributo",
                "O atributo declara o caminho e o método; o parâmetro é convertido automaticamente.",
                "#[Route('/posts/{id}', name: 'post_show', methods: ['GET'])]\npublic function show(Post $post): Response\n{\n    return $this->render('posts/show.html.twig', ['post' => $post]);\n}",
                "GET /posts/7 -> renderiza posts/show.html.twig com $post carregado",
            ),
            (
                "Ler a entrada do pedido",
                "O objeto Request expõe query, request e ficheiros.",
                "public function search(Request $request): Response\n{\n    $q = $request->query->get('q', '');\n    $page = $request->query->getInt('page', 1);\n    return $this->render('search.html.twig', ['q' => $q, 'page' => $page]);\n}",
                "query->get devolve o valor ou o valor por omissão; getInt converte para int",
            ),
        ],
        "mistakes": [
            (
                "Pôr lógica de negócio no controller",
                "O controller cresce até ser impossível de testar e a lógica partilhada é duplicada.",
                "Move a lógica para um serviço e mantém o controller como um adaptador fino.",
            ),
            (
                "Fixar caminhos em vez de usar nomes de rota",
                "Os templates e os redirecionamentos partem quando um URI muda.",
                "Dá nome a cada rota e gera URLs com path('post_show', ['id' => $post->getId()]).",
            ),
        ],
        "challenge": (
            "404 ou 405?",
            "Existe uma rota para /posts só como POST. O que devolve GET /posts, e porquê?",
            "O caminho coincide; o método não.",
            "405 Method Not Allowed, porque o router coincidiu com o caminho e recusou o método.",
        ),
        "key_points": [
            "As rotas ligam um pedido a uma ação de controller.",
            "Os atributos mantêm a ligação junto do código.",
            "Os conversores de parâmetro transformam segmentos do caminho em objetos.",
            "As rotas nomeadas mantêm os URLs fora dos templates.",
            "O objeto Request é o ponto de entrada único para a entrada.",
        ],
        "questions": [
            ("O que declara um atributo Route?", "O caminho, o método e o nome de uma rota", ["Uma consulta à base de dados", "Um template", "Um serviço"], "O atributo regista a ligação directamente no método do controller.", 0),
            ("Como lês um parâmetro de query com valor por omissão 1?", "$request->query->get('page', 1)", ["$request->get('page')", "$request->input('page', 1)", "$_GET['page'] ?? 1"], "A bolsa query expõe get com valor por omissão e auxiliares tipados como getInt.", 1),
            ("O que faz um conversor de parâmetro?", "Transforma um segmento do caminho num objeto antes da ação correr", ["Valida o token CSRF", "Renderiza um template", "Abre uma transacção"], "Conversores como o DoctrineParamConverter carregam a entidade da base de dados.", 2),
            ("Porque nomear uma rota em vez de fixar o caminho?", "O URL acompanha a regra se ela mudar", ["É mais curto de escrever", "Acrescenta cache", "Ativa o HTTPS"], "O path() resolve o nome pelo mapa de rotas.", 3),
            ("O que restringe methods: ['GET']?", "A regra só responde a pedidos GET", ["A rota só devolve JSON", "A rota é só de leitura na base de dados", "A rota salta a autenticação"], "Os outros verbos recebem uma resposta 405 do router.", 1),
            ("Que objeto dá acesso ao pedido recebido?", "O Request injectado na ação", ["Um array global partilhado por todos os pedidos", "O container", "O objeto response"], "O pedido está ligado ao ciclo de vida do pedido actual.", 2),
            ("O que faz lançar NotFoundHttpException?", "Para a execução e devolve uma resposta 404", ["Devolve null", "Redireciona para o início", "Regista e continua"], "A exceção é convertida no erro HTTP correspondente pelo kernel.", 3),
            ("Porque devolve uma rota só POST um 405 ao GET?", "O caminho existe, mas não para esse método", ["A rota tem um erro de escrita", "O cliente não enviou corpo", "O router guarda o erro em cache"], "O router distingue um caminho desconhecido de um caminho conhecido com método errado.", 0),
        ],
    },
    {
        "title": "Doctrine ORM",
        "description": "Mapeia linhas da base de dados para objetos e consulta-as com o entity manager.",
        "reading": [
            "O Doctrine é um data mapper: as entidades são objetos PHP puros e a persistência é tratada pelo EntityManager. Ao contrário do active record, as entidades não sabem como são guardadas.",
            "As consultas passam pelo QueryBuilder ou por DQL. Os repositórios encapsulam consultas comuns, e as associações são carregadas de forma preguiçosa ou com fetch joins para evitar consultas extra.",
        ],
        "why": "Separar o modelo de domínio da persistência mantém as entidades testáveis e torna a base de dados um detalhe de implementação em vez do centro do código.",
        "use_cases": [
            ("Listagem com filtros", "Um repositório constrói um QueryBuilder a partir dos parâmetros do pedido e pagina o resultado."),
            ("Dados aninhados", "Um fetch join carrega uma associação na mesma consulta."),
        ],
        "sections": [
            (
                "Uma entidade e um repositório",
                "A entidade é um objeto puro; o repositório consulta-a.",
                "#[ORM\\Entity]\n#[ORM\\Table(name: 'posts')]\nclass Post\n{\n    #[ORM\\Id, ORM\\GeneratedValue]\n    private ?int $id = null;\n\n    #[ORM\\Column]\n    private string $title;\n\n    #[ORM\\OneToMany(targetEntity: Comment::class, mappedBy: 'post')]\n    private Collection $comments;\n}",
                "Mapeia a classe Post para a tabela posts",
            ),
            (
                "Consultar com o QueryBuilder",
                "As restrições encadeiam-se em DQL que se torna SQL.",
                "$qb = $this->createQueryBuilder('p')\n    ->where('p.published = :pub')\n    ->setParameter('pub', true)\n    ->orderBy('p.createdAt', 'DESC')\n    ->setMaxResults(15);\n\n$posts = $qb->getQuery()->getResult();",
                "SELECT p FROM Post p WHERE p.published = :pub ORDER BY p.createdAt DESC",
            ),
        ],
        "mistakes": [
            (
                "Consultas N+1 num ciclo",
                "Aceder a uma associação preguiçosa dentro de um foreach despoleta uma consulta por linha.",
                "Usa um fetch join ou fetch=\"EAGER\" na associação.",
            ),
            (
                "Pôr lógica de consulta nos controllers",
                "As consultas duplicam-se e são difíceis de testar isoladamente.",
                "Move-as para métodos de repositório nomeados pelo caso de uso.",
            ),
        ],
        "challenge": (
            "Porque ajuda um fetch join?",
            "Uma listagem mostra 50 posts e o seu autor. Compara o número de consultas com e sem o join.",
            "Conta as consultas, não as linhas.",
            "Sem o join: 1 + 50 consultas. Com fetch join: 1 consulta.",
        ),
        "key_points": [
            "As entidades são objetos PHP puros.",
            "O EntityManager persiste e carrega-as.",
            "Os repositórios encapsulam consultas.",
            "Os fetch joins evitam consultas N+1.",
            "O DQL é SQL orientado a objetos.",
        ],
        "questions": [
            ("Qual é o estilo de mapeamento do Doctrine?", "Data mapper: as entidades são objetos puros", ["Active record", "Só SQL em bruto", "Armazenamento chave-valor"], "As entidades não sabem como são persistidas; o EntityManager trata disso.", 0),
            ("Como evitas consultas N+1?", "Usando um fetch join ou carregamento antecipado", ["Desactivar o carregamento preguiçoso", "Acrescentar um índice", "Fazer cache da entidade"], "Um fetch join carrega a associação na mesma consulta.", 1),
            ("O que produz o QueryBuilder?", "DQL que é convertido para SQL", ["PHP em bruto", "Uma migração", "Um template"], "O construtor compõe DQL, que o ORM traduz para SQL do driver.", 2),
            ("Onde pertencem as consultas reutilizáveis?", "Em métodos de repositório", ["Em controllers", "Em templates", "Em middleware"], "Os repositórios mantêm a lógica de consulta nomeada e testável.", 3),
            ("Qual é o papel do EntityManager?", "Persistir e carregar entidades", ["Renderizar views", "Encaminhar pedidos", "Fazer cache da configuração"], "É o serviço central para interacção com a base de dados.", 1),
            ("Como persistes uma nova entidade?", "$entityManager->persist($entity); $entityManager->flush();", ["$entity->save()", "DB::insert(...)", "$entityManager->create($entity)"], "O persist agenda a inserção; o flush executa-a.", 2),
            ("O que faz uma ferramenta de migrações como o Doctrine Migrations?", "Versiona alterações ao esquema no código", ["Compila templates", "Corre testes", "Faz cache de consultas"], "As migrações tornam as alterações ao esquema repetíveis entre ambientes.", 3),
            ("Porque manter as entidades livres de código de persistência?", "Para se manterem testáveis e reutilizáveis", ["Porque o PHP é lento", "Porque o Doctrine proíbe", "Porque os templates precisam"], "Um objeto puro pode ser testado sem base de dados.", 0),
        ],
    },
    {
        "title": "Templates Twig",
        "description": "Renderiza HTML com herança, filtros e saída segura.",
        "reading": [
            "O Twig é o motor de templates do Symfony. Compila para PHP e faz cache do resultado. Os templates usam {{ }} para saída, que é auto-escapada, e {% %} para controlo de fluxo.",
            "Os layouts partilham-se através de extends e block, enquanto os includes e as macros mantêm as peças reutilizáveis pequenas. Os filtros e as funções formatam valores sem código PHP extra.",
        ],
        "why": "Os templates são onde os dados encontram a marcação. O auto-escape e a herança do Twig mantêm os layouts num só sítio e evitam a duplicação e o XSS que assolam o PHP escrito à mão.",
        "use_cases": [
            ("Layout partilhado", "Um template base tem a navegação e cada página preenche o bloco de conteúdo."),
            ("Formatar valores", "Os filtros transformam datas, dinheiro e listas em texto legível."),
        ],
        "sections": [
            (
                "Herança em dois ficheiros",
                "O filho declara que blocos preenche; o resto vem do pai.",
                "{# templates/base.html.twig #}\n<html><body>\n    {% block content %}{% endblock %}\n</body></html>\n\n{# templates/posts/show.html.twig #}\n{% extends 'base.html.twig' %}\n{% block content %}\n    <h1>{{ post.title }}</h1>\n{% endblock %}",
                "Renderiza o layout base com o título do post dentro de content",
            ),
            (
                "Escape e filtros",
                "Uma variável é escapada; o filtro raw abre exceção e precisa de entrada de confiança.",
                "{{ user_comment }}          {# escapado #}\n{{ user_comment|raw }}     {# HTML em bruto, perigoso #}\n{{ total|number_format(2) }}  {# 12.35 #}",
                "&lt;b&gt;hi&lt;/b&gt; vs <b>hi</b>",
            ),
        ],
        "mistakes": [
            (
                "Desactivar o auto-escape por conveniência",
                "Qualquer valor controlado pelo utilizador passa a ser script, o que é XSS guardado.",
                "Mantém o auto-escape ligado e reserva o |raw para HTML que geraste tu.",
            ),
            (
                "Consultar a base de dados dentro de um template",
                "Os templates ficam difíceis de testar e escondem consultas lentas na camada de apresentação.",
                "Prepara os dados no controller e passa uma estrutura simples ao template.",
            ),
        ],
        "challenge": (
            "Que valor é escapado?",
            "Um controller passa comment='<b>hi</b>' e o template usa {{ comment }}. Que HTML chega ao browser?",
            "O auto-escape está ligado por omissão para {{ }}.",
            "&lt;b&gt;hi&lt;/b&gt; - as etiquetas aparecem como texto, não são interpretadas.",
        ),
        "key_points": [
            "O Twig compila para PHP e faz cache do resultado.",
            "O extends e o block partilham um layout entre páginas.",
            "O {{ }} escapa a saída; o |raw não escapa.",
            "Os filtros formatam valores sem código PHP extra.",
            "As macros e os includes mantêm as peças reutilizáveis pequenas.",
        ],
        "questions": [
            ("Onde procura o Twig templates por omissão?", "Na pasta templates", ["Na pasta public", "Na pasta var", "Na pasta src"], "Os templates vivem em templates/, e os nomes usam o caminho da pasta.", 0),
            ("O que faz {% extends 'base.html.twig' %}?", "Faz o template actual preencher os blocos do pai", ["Copia o pai para a página", "Importa uma macro", "Inclui um parcial nesse ponto"], "O extends monta a herança: o pai renderiza e o filho fornece os blocos que substitui.", 1),
            ("O que acontece a uma variável com <b>hi</b> em {{ }}?", "É impressa como texto escapado", ["Fica a negrito", "É removida", "Dá um erro de template"], "O Twig escapa o valor, por isso as etiquetas aparecem como texto visível.", 2),
            ("Quando é aceitável o filtro raw?", "Só em HTML que geraste ou limpaste tu", ["Em qualquer comentário de utilizador", "Em todas as variáveis para renderizar mais depressa", "Nunca, porque não existe"], "O raw marca um valor como marcação de confiança; usá-lo em entrada do utilizador cria XSS.", 3),
            ("Como percorre um template Twig uma lista?", "{% for item in items %} ... {% endfor %}", ["{{ for item in items }}", "{% loop items %}", "{% each items as item %}"], "O controlo de fluxo usa blocos de instrução com sinais de percentagem, enquanto as chavetas duplas só mostram valores.", 1),
            ("Porque manter as consultas fora dos templates?", "Os templates só devem formatar dados que o controller preparou", ["O Twig não pode chamar funções PHP", "As consultas são mais lentas em HTML", "O Symfony proíbe-o no arranque"], "Um template que vai buscar dados não é testável e esconde a latência.", 2),
            ("O que guarda normalmente a pasta public?", "CSS, JavaScript e imagens servidos ao browser", ["Templates", "Migrações", "Módulos PHP"], "Os assets em public/ são servidos directamente pelo servidor web.", 3),
            ("Que etiqueta inclui outro template?", "{% include 'partial.html.twig' %}", ["{% extends ... %}", "{% import ... %}", "{{ include(...) }}"], "O include renderiza um parcial no lugar, partilhando o contexto actual.", 0),
        ],
    },
    {
        "title": "Serviços e injeccao de dependencias",
        "description": "Liga classes através do container em vez de usar new.",
        "reading": [
            "O container de serviços do Symfony constrói e injecta objetos. Os serviços são declarados em configuração ou descobertos por autowiring, e um controller recebe-os através de argumentos do construtor.",
            "O autowiring resolve dependências pelo type-hint, enquanto a autoconfiguration aplica tags e interfaces automaticamente. Isto mantém a ligação declarativa e torna fácil trocar implementações.",
        ],
        "why": "A injeccao de dependencias torna o código testável e desacoplado: uma classe declara o que precisa, e o container fornece-o, por isso os testes podem passar fakes sem tocar na ligação de produção.",
        "use_cases": [
            ("Classes de serviço", "Um serviço de mailer é injectado em controllers e comandos por igual."),
            ("Ligação de interface", "Liga uma interface a uma implementação num só sítio e troca-a por ambiente."),
        ],
        "sections": [
            (
                "Um serviço e a sua injeccao",
                "O controller declara a dependência; o container fornece-a.",
                "class Mailer\n{\n    public function send(string $to, string $subject): void { ... }\n}\n\nclass UserController extends AbstractController\n{\n    public function __construct(private Mailer $mailer) {}\n\n    #[Route('/users', methods: ['POST'])]\n    public function create(): Response\n    {\n        $this->mailer->send('a@b.com', 'Welcome');\n        return new Response('ok');\n    }\n}",
                "O Mailer é construído uma vez e injectado no controller",
            ),
            (
                "Autowiring e tags",
                "As interfaces são ligadas a implementações em configuração.",
                "# config/services.yaml\nservices:\n    _defaults:\n        autowire: true\n        autoconfigure: true\n    App\\Service\\MailerInterface:\n        class: App\\Service\\SmtpMailer",
                "Qualquer construtor que peça MailerInterface recebe SmtpMailer",
            ),
        ],
        "mistakes": [
            (
                "Usar new dentro de um serviço",
                "A dependência fica fixa, por isso os testes não a podem substituir e a configuração é ignorada.",
                "Declara a dependência como argumento do construtor e deixa o container injectá-la.",
            ),
            (
                "Tornar os serviços com estado",
                "O estado partilhado fuga entre pedidos e parte a concorrência.",
                "Mantém os serviços sem estado; passa dados específicos do pedido como argumentos de método.",
            ),
        ],
        "challenge": (
            "Porque preferir injeccao pelo construtor?",
            "Um serviço precisa de um logger. Compara a injeccao pelo construtor com obtê-lo de um container global.",
            "Pensa na testabilidade e no ciclo de vida.",
            "A injeccao pelo construtor torna a dependência visível e substituível nos testes; uma busca global esconde-a e acopla o código ao container.",
        ),
        "key_points": [
            "O container constrói e injecta objetos.",
            "O autowiring resolve dependências pelo type-hint.",
            "A autoconfiguration aplica tags e interfaces.",
            "A injeccao pelo construtor mantém as dependências visíveis.",
            "Os serviços devem ser sem estado.",
        ],
        "questions": [
            ("O que faz o autowiring?", "Resolve dependências do construtor pelo type-hint", ["Compila templates", "Corre migrações", "Faz cache da configuração"], "O container lê os type-hints e fornece os serviços correspondentes.", 0),
            ("Porque evitar new dentro de um serviço?", "Fixa a dependência e bloqueia os testes", ["Porque o PHP é lento", "Porque o Symfony proíbe", "Por causa da cache"], "Dependências fixas não podem ser substituídas por fakes nos testes.", 1),
            ("Como recebe um controller um serviço?", "Através do seu construtor", ["Através de uma variável global", "Através de $_SESSION", "Através de um template"], "A injeccao pelo construtor torna a dependência explícita e injectável.", 2),
            ("O que faz a autoconfiguration?", "Aplica tags e interfaces automaticamente", ["Renomeia serviços", "Compila assets", "Corre seeders"], "Reduz o código repetitivo ao detectar interfaces e marcar serviços.", 3),
            ("Onde se declaram as ligações de serviço?", "Em services.yaml ou configuração PHP", ["No controller", "Num template", "Em .env"], "A configuração liga interfaces a implementações.", 1),
            ("Porque manter os serviços sem estado?", "Para evitar fugas de estado entre pedidos", ["Por causa dos limites de memória", "Por causa da cache", "Por causa dos templates"], "Estado mutável partilhado parte a concorrência e os testes.", 2),
            ("Para que serve uma tag de serviço?", "Marcar um serviço para um fim específico", ["Renomeá-lo", "Fazer cache dele", "Apagá-lo"], "As tags permitem ao container encontrar todos os serviços de um tipo, como subscritores de eventos.", 3),
            ("Como trocas uma implementação por ambiente?", "Ligando a interface de forma diferente em cada configuração", ["Editar o código", "Usar uma variável global", "Renomear a classe"], "A ligação orientada por configuração mantém o código inalterado entre ambientes.", 0),
        ],
    },
    {
        "title": "Console e comandos",
        "description": "Corre tarefas a partir do terminal com o Symfony Console.",
        "reading": [
            "O Symfony Console constrói ferramentas de linha de comandos. Um comando estende Command, declara os seus argumentos e opções em configure(), e corre a sua lógica em execute().",
            "Os comandos são registados no container e invocados através de bin/console. Podem ler entrada, escrever saída formatada e devolver um código de saída, o que os torna scriptáveis.",
        ],
        "why": "Tarefas em segundo plano, importações e trabalhos de manutenção precisam de um ponto de entrada CLI. Os comandos de consola dão-lhes estrutura, ajuda e códigos de saída gratuitamente.",
        "use_cases": [
            ("Importação de dados", "Um comando lê um CSV e cria entidades em lotes."),
            ("Manutenção", "Um comando limpa caches ou reconstrói índices de pesquisa."),
        ],
        "sections": [
            (
                "Um comando com argumentos",
                "O configure declara a entrada; o execute corre a lógica.",
                "class ImportUsersCommand extends Command\n{\n    protected function configure(): void\n    {\n        $this->setName('app:import-users')\n            ->addArgument('file', InputArgument::REQUIRED);\n    }\n\n    protected function execute(InputInterface $input, OutputInterface $output): int\n    {\n        $file = $input->getArgument('file');\n        // import ...\n        $output->writeln('Done');\n        return Command::SUCCESS;\n    }\n}",
                "bin/console app:import-users users.csv -> Done",
            ),
            (
                "Saída formatada",
                "O auxiliar SymfonyStyle imprime tabelas e barras de progresso.",
                "$io = new SymfonyStyle($input, $output);\n$io->title('Importing');\n$io->progressStart(100);\n// ...\n$io->progressFinish();\n$io->success('Imported 100 users');",
                "Imprime um título, uma barra de progresso e uma mensagem de sucesso",
            ),
        ],
        "mistakes": [
            (
                "Devolver 0 em caso de falha",
                "Os scripts e o CI não conseguem saber que o comando falhou.",
                "Devolve Command::FAILURE (ou um código não-zero) em caso de erro.",
            ),
            (
                "Fazer trabalho pesado no construtor",
                "O comando corre lógica mesmo quando só se pede ajuda.",
                "Mantém o configure() declarativo e põe o trabalho em execute().",
            ),
        ],
        "challenge": (
            "Porque devolver um código de saída?",
            "Um job de cron corre bin/console app:reindex todas as noites. Porque é que o comando tem de devolver um código não-zero em caso de falha?",
            "O cron e o CI baseiam-se em códigos de saída.",
            "Um código de saída não-zero diz ao cron e ao CI que o job falhou, para que alertas e repetições possam disparar.",
        ),
        "key_points": [
            "Os comandos estendem Command e implementam configure e execute.",
            "Os argumentos e as opções são declarados, não analisados à mão.",
            "O execute devolve um código de saída.",
            "O SymfonyStyle formata a saída.",
            "Os comandos são registados através do container.",
        ],
        "questions": [
            ("Onde fica a lógica de um comando?", "No método execute()", ["No construtor", "Em configure()", "Num template"], "O configure() só declara a entrada; o execute() corre o trabalho.", 0),
            ("O que deve o execute() devolver em caso de sucesso?", "Command::SUCCESS (0)", ["Command::FAILURE", "null", "true"], "O código de retorno sinaliza sucesso ou falha à shell.", 1),
            ("Como declaras um argumento obrigatório?", "addArgument('file', InputArgument::REQUIRED)", ["addOption('file')", "$argv[1]", "new Argument('file')"], "Os argumentos são posicionais; as opções usam flags.", 2),
            ("Porque evitar trabalho no construtor?", "Corre mesmo quando só se pede ajuda", ["Porque o PHP é lento", "Por causa da cache", "Por causa dos templates"], "Os construtores devem ser baratos e sem efeitos secundários.", 3),
            ("O que fornece o SymfonyStyle?", "Saída formatada como tabelas e barras de progresso", ["Acesso à base de dados", "Routing", "Templating"], "Envolve os streams de entrada/saída com auxiliares.", 1),
            ("Como se invoca um comando?", "bin/console app:command-name", ["php command.php", "composer run", "symfony serve"], "O ponto de entrada da consola descobre os comandos registados.", 2),
            ("Que código de saída indica falha?", "Um código não-zero como Command::FAILURE", ["0", "1 só para erros de sintaxe", "null"], "Um código não-zero diz ao cron e ao CI que o comando falhou.", 3),
            ("Porque usar comandos para importações?", "São scriptáveis e devolvem códigos de saída", ["Porque os controllers não podem ler ficheiros", "Por causa da cache", "Por causa do routing"], "As tarefas CLI precisam de estrutura e códigos de saída fiáveis.", 0),
        ],
    },
]
