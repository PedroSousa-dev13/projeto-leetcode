"""Conteudo do track Laravel em pt-PT.

Espelho de laravel.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "O framework web de PHP com Eloquent, Blade e uma caixa de ferramentas completa."

MODULES = [
    {
        "title": "Rotas e controllers",
        "description": "Liga uma URL a uma ação de controller e lê os dados do pedido que chegam.",
        "reading": [
            "Uma rota é uma ligação entre um verbo HTTP mais um URI e um método de controller. O Route::get, o Route::post e afins registam a regra; o framework compara o pedido recebido com o mapa e envia para o gestor.",
            "Os controllers agrupam ações relacionadas e recebem o pedido através de parâmetros injectados ou da facade Request. A ligação de modelo de rota transforma um segmento do caminho num modelo Eloquent automaticamente, por isso a ação recebe um objeto pronto.",
        ],
        "why": "O encaminhamento é a porta de entrada da aplicação: um mapa claro e previsível de URLs para ações mantém o resto do código organizado e torna a API fácil de perceber.",
        "use_cases": [
            ("Rotas de recurso", "O Route::resource regista as sete ações CRUD padrão para um controller numa só linha."),
            ("Rotas nomeadas", "Dar um nome a uma rota permite gerar o seu URL com route() em vez de fixar caminhos."),
        ],
        "sections": [
            (
                "Uma ação de controller com ligação de modelo",
                "O segmento {post} é resolvido para um modelo Eloquent antes do método correr.",
                "Route::get('/posts/{post}', [PostController::class, 'show']);\n\nclass PostController extends Controller\n{\n    public function show(Post $post)\n    {\n        return view('posts.show', compact('post'));\n    }\n}",
                "GET /posts/7 -> renderiza posts.show com $post carregado da base de dados",
            ),
            (
                "Ler a entrada do pedido",
                "O objeto Request expõe query, corpo e ficheiros através de uma só API.",
                "$title = $request->input('title');\n$tags = $request->input('tags', []);\n$file = $request->file('avatar');\n\nif ($request->isMethod('post')) {\n    // ...\n}",
                "input devolve o valor ou o valor por omissão; file devolve um UploadedFile",
            ),
        ],
        "mistakes": [
            (
                "Pôr lógica de negócio no fecho da rota",
                "O fecho cresce até ser impossível de testar e duplicado entre rotas.",
                "Move a lógica para um controller ou uma classe de serviço e mantém a rota numa só linha.",
            ),
            (
                "Esquecer de nomear rotas referenciadas nas views",
                "Os templates Blade e os redirecionamentos fixam caminhos que partem quando o URI muda.",
                "Dá nome a cada rota e gera URLs com route('posts.show', $post).",
            ),
        ],
        "challenge": (
            "404 ou 405?",
            "Existe uma rota para /posts só como Route::post. O que devolve GET /posts, e porquê?",
            "O URI coincide; o verbo não.",
            "405 Method Not Allowed, porque o router coincidiu com o caminho e recusou o verbo, enviando um cabeçalho Allow.",
        ),
        "key_points": [
            "As rotas ligam um verbo HTTP mais um URI a uma ação de controller.",
            "A ligação de modelo de rota injecta um modelo Eloquent a partir de um segmento do caminho.",
            "As rotas nomeadas mantêm os URLs fora dos templates e dos controllers.",
            "O Route::resource gera as sete ações CRUD padrão.",
            "O objeto Request é o ponto de entrada único para a entrada.",
        ],
        "questions": [
            ("O que gera o Route::resource?", "As sete ações CRUD padrão para um controller", ["Uma única view", "Só a ação index", "Uma migração e um seeder"], "O Route::resource regista index, create, store, show, edit, update e destroy numa só chamada.", 0),
            ("Como lês um parâmetro de query com valor por omissão 1?", "$request->input('page', 1)", ["$request->query('page')", "$request->get('page', 1, 'int')", "$request->param('page')"], "O input aceita uma chave e um valor por omissão, e funciona para query, corpo e payloads JSON.", 1),
            ("O que despoleta o {post} no URI da rota?", "Ligação de modelo de rota que injecta um modelo Eloquent", ["Um parâmetro string", "Um redirecionamento para /posts", "Um 404 quando falta"], "O Laravel resolve o segmento para uma instância de modelo antes de chamar o método do controller.", 2),
            ("Porque nomear uma rota em vez de fixar o caminho?", "O URL acompanha a regra se ela mudar", ["É mais curto de escrever", "Acrescenta cache", "Ativa o HTTPS"], "O route() resolve o nome pelo mapa de rotas, por isso um URI renomeado não parte as ligações.", 3),
            ("O que restringe o Route::get?", "A regra só responde a pedidos GET", ["A rota só devolve JSON", "A rota é só de leitura na base de dados", "A rota salta a autenticação"], "Os auxiliares por método registam a regra com esse verbo, por isso os outros verbos recebem 405.", 1),
            ("Que objeto dá acesso ao pedido recebido dentro de um controller?", "A instância Request injectada ou o auxiliar request()", ["Um array global partilhado por todos os pedidos", "O objeto config", "O objeto response"], "O pedido está ligado ao ciclo de vida do pedido atual, não a uma global partilhada.", 2),
            ("O que faz abort(404) dentro de um controller?", "Para a execução e devolve uma resposta 404", ["Devolve null ao cliente", "Redireciona para a página inicial", "Regista e continua"], "O abort lança uma HttpException que o Laravel renderiza como a resposta de erro correspondente.", 3),
            ("Porque devolve uma rota só POST um 405 ao GET?", "O caminho existe, mas não para esse verbo", ["A rota tem um erro de escrita", "O cliente não enviou corpo", "O Flask guarda o erro em cache"], "O router distingue um caminho desconhecido (404) de um caminho conhecido com verbo errado (405).", 0),
        ],
    },
    {
        "title": "Eloquent ORM",
        "description": "Mapeia linhas da base de dados para objetos e exprime consultas através de um construtor fluente.",
        "reading": [
            "O Eloquent é um ORM de active record: cada modelo envolve uma tabela e as instâncias representam linhas. Relações como hasMany e belongsTo são declaradas como métodos e carregadas de forma preguiçosa ou antecipada.",
            "As consultas são construídas com uma API fluente: Model::where(...)->orderBy(...)->get(). Os scopes, accessors e mutators mantêm a lógica de transformação junto dos dados que afecta.",
        ],
        "why": "Um bom ORM remove SQL repetitivo mantendo as consultas legíveis e testáveis, e as convenções do Eloquent tornam os casos comuns quase gratuitos.",
        "use_cases": [
            ("Listagem com filtros", "Um controller constrói uma consulta a partir dos parâmetros do pedido e pagina o resultado."),
            ("Dados aninhados", "O carregamento antecipado de modelos relacionados evita o problema N+1 numa página de listagem."),
        ],
        "sections": [
            (
                "Um modelo e uma relação",
                "O hasMany devolve uma relação que pode ser consultada ou carregada.",
                "class Post extends Model\n{\n    protected $fillable = ['title', 'body'];\n\n    public function comments()\n    {\n        return $this->hasMany(Comment::class);\n    }\n}\n\n$posts = Post::with('comments')->get();",
                "Carrega posts e os seus comentários em duas consultas",
            ),
            (
                "Consulta fluente",
                "As restrições encadeiam-se numa única instrução SQL.",
                "$users = User::where('active', true)\n    ->where('created_at', '>', now()->subMonth())\n    ->orderBy('name')\n    ->paginate(15);",
                "SELECT ... FROM users WHERE active = 1 AND created_at > ? ORDER BY name",
            ),
        ],
        "mistakes": [
            (
                "Consultas N+1 num ciclo",
                "Aceder a uma relação dentro de um foreach despoleta uma consulta por linha.",
                "Usa with() para carregar a relação antecipadamente na consulta original.",
            ),
            (
                "Atribuição em massa sem $fillable ou $guarded",
                "Um pedido manipulado pode definir colunas que não tinhas intenção de expor.",
                "Declara $fillable explicitamente e valida a entrada antes de preencher.",
            ),
        ],
        "challenge": (
            "Porque ajuda o with('comments')?",
            "Uma listagem mostra 50 posts e a contagem dos seus comentários. Compara o número de consultas com e sem with().",
            "Conta as consultas, não as linhas.",
            "Sem with(): 1 + 50 consultas. Com with(): 2 consultas (posts, depois comentários desses posts).",
        ),
        "key_points": [
            "Os modelos envolvem tabelas e as instâncias envolvem linhas.",
            "As relações são métodos que devolvem objetos de relação.",
            "O carregamento antecipado evita consultas N+1.",
            "O $fillable protege a atribuição em massa.",
            "Os scopes encapsulam restrições de consulta reutilizáveis.",
        ],
        "questions": [
            ("O que faz o Post::with('comments')?", "Carrega antecipadamente a relação comments", ["Apaga os comentários", "Cria um comentário", "Renomeia a tabela"], "O with() carrega os modelos relacionados no mesmo plano de consulta, evitando consultas extra mais tarde.", 0),
            ("Como evitas vulnerabilidades de atribuição em massa?", "Declarando as colunas $fillable explicitamente", ["Desactivar o CSRF", "Usar SQL em bruto", "Guardar a entrada na sessão"], "A atribuição em massa só preenche colunas listadas em $fillable (ou todas excepto $guarded).", 1),
            ("O que é o problema N+1?", "Uma consulta para a lista mais uma por linha para uma relação", ["Um índice em falta", "Um join lento", "Um impasse de transacção"], "Aceder a uma relação preguiçosa dentro de um ciclo emite uma consulta por iteração.", 2),
            ("Que método pagina um resultado de consulta?", "paginate(15)", ["limit(15)->get()", "chunk(15)", "slice(15)"], "O paginate devolve um paginador com metadados e renderiza ligações de página automaticamente.", 3),
            ("Onde vivem as restrições de consulta reutilizáveis?", "Em scopes locais ou globais no modelo", ["No controller", "Num view composer", "Num middleware"], "Os scopes mantêm a lógica de consulta com o modelo e encadeiam como qualquer outro método.", 1),
            ("O que substitui o $table?", "O nome da tabela da base de dados inferido a partir do modelo", ["A chave primária", "A ligação", "A lista fillable"], "Por omissão o Laravel pluraliza o nome da classe; o $table define-o explicitamente.", 2),
            ("Como crias uma linha a partir de entrada validada?", "Model::create($validated)", ["new Model; $m->save()", "DB::insert(...)", "Model::fill($validated)"], "O create instancia e guarda numa só chamada quando a atribuição em massa é permitida.", 3),
            ("Para que serve um accessor?", "Transformar um atributo quando é lido", ["Renomear uma coluna", "Acrescentar um índice", "Fazer cache de uma consulta"], "O getFooAttribute corre quando se lê $model->foo, mantendo a formatação no modelo.", 0),
        ],
    },
    {
        "title": "Templates Blade",
        "description": "Renderiza HTML com herança, componentes e saída segura.",
        "reading": [
            "O Blade é o motor de templates do Laravel. Compila para PHP puro e faz cache do resultado, por isso não há sobrecarga em tempo de execução. Os templates usam {{ }} para saída escapada e {!! !!} para saída em bruto.",
            "Os layouts partilham-se através de @extends e @section, enquanto os componentes e os slots mantêm as peças reutilizáveis pequenas. As directivas como @if, @foreach e @auth mantêm o controlo de fluxo legível.",
        ],
        "why": "Os templates são onde os dados encontram a marcação. A herança e os componentes do Blade mantêm os layouts num só sítio e evitam a duplicação que torna uma interface difícil de mudar.",
        "use_cases": [
            ("Layout partilhado", "Um layout tem a navegação e cada página preenche a secção de conteúdo."),
            ("Componentes reutilizáveis", "Um componente de cartão renderiza a mesma marcação para posts, produtos e utilizadores."),
        ],
        "sections": [
            (
                "Herança em dois ficheiros",
                "O filho declara que secções preenche; o resto vem do pai.",
                "{{-- layouts/app.blade.php --}}\n<html><body>\n    @yield('content')\n</body></html>\n\n{{-- posts/show.blade.php --}}\n@extends('layouts.app')\n@section('content')\n    <h1>{{ $post->title }}</h1>\n@endsection",
                "Renderiza o layout com o título do post dentro de content",
            ),
            (
                "Escape e saída em bruto",
                "As chavetas duplas escapam; a forma {!! !!} emite HTML em bruto e precisa de entrada de confiança.",
                "{{ $user->name }}          {{-- escapado --}}\n{!! $trustedHtml !!}       {{-- em bruto, perigoso com entrada do utilizador --}}\n<x-alert type=\"error\" :message=\"$msg\" />",
                "&lt;script&gt; vs <script>",
            ),
        ],
        "mistakes": [
            (
                "Desactivar o escape por conveniência",
                "Qualquer valor controlado pelo utilizador passa a ser script, o que é XSS guardado.",
                "Mantém {{ }} para dados do utilizador e reserva {!! !!} para HTML que geraste tu.",
            ),
            (
                "Consultar a base de dados dentro de um template",
                "Os templates ficam difíceis de testar e escondem consultas lentas na camada de apresentação.",
                "Prepara os dados no controller e passa uma estrutura simples à view.",
            ),
        ],
        "challenge": (
            "Que valor é escapado?",
            "Um controller passa comment='<b>hi</b>' e o template usa {{ $comment }}. O que chega ao browser?",
            "O escape automático está ligado por omissão para {{ }}.",
            "&lt;b&gt;hi&lt;/b&gt; - as etiquetas aparecem como texto, não são interpretadas.",
        ),
        "key_points": [
            "O Blade compila para PHP e faz cache do resultado.",
            "O @extends e o @section partilham um layout entre páginas.",
            "O {{ }} escapa a saída; o {!! !!} não escapa.",
            "Os componentes e os slots mantêm as peças reutilizáveis pequenas.",
            "As directivas mantêm o controlo de fluxo legível.",
        ],
        "questions": [
            ("Onde procura o Blade templates por omissão?", "Na pasta resources/views", ["Na pasta public", "Na pasta storage", "Na pasta routes"], "As views vivem em resources/views, e a notação por pontos mapeia para subpastas.", 0),
            ("O que faz @extends('layouts.app')?", "Faz o template atual preencher as secções do pai", ["Copia o pai para a página", "Importa uma macro", "Inclui um parcial nesse ponto"], "O extends monta a herança: o pai renderiza e o filho fornece as secções que substitui.", 1),
            ("O que acontece a uma variável com <b>hi</b> em {{ }}?", "É impressa como texto escapado", ["Fica a negrito", "É removida", "Dá um erro de template"], "O Blade escapa o valor, por isso as etiquetas aparecem como texto visível.", 2),
            ("Quando é aceitável o {!! !!}?", "Só em HTML que geraste ou limpaste tu", ["Em qualquer comentário de utilizador", "Em todas as variáveis para renderizar mais depressa", "Nunca, porque não existe"], "A saída em bruto marca um valor como marcação de confiança; usá-la em entrada do utilizador cria XSS.", 3),
            ("Como percorre um template Blade uma lista?", "@foreach ($items as $item) ... @endforeach", ["{{ foreach $items }}", "{% for item in items %}", "@loop $items"], "O controlo de fluxo usa directivas com @, enquanto {{ }} só mostra valores.", 1),
            ("Porque manter as consultas fora dos templates?", "Os templates só devem formatar dados que o controller preparou", ["O Blade não pode chamar funções PHP", "As consultas são mais lentas em HTML", "O Laravel proíbe-o no arranque"], "Um template que vai buscar dados não é testável e esconde a latência.", 2),
            ("O que guarda normalmente a pasta public?", "CSS, JavaScript e imagens servidos ao browser", ["Templates", "Migrações", "Módulos PHP"], "Os assets em public são servidos directamente pelo servidor web.", 3),
            ("Que directiva renderiza um componente?", "<x-alert /> ou @component", ["@include('alert')", "@yield('alert')", "{{ alert }}"], "Os componentes são invocados como etiquetas ou com @component e recebem dados através de props.", 0),
        ],
    },
    {
        "title": "Middleware e pedidos",
        "description": "Corre código antes e depois de um pedido e protege rotas com guardas.",
        "reading": [
            "O middleware é uma camada em torno do pedido: corre antes do controller e pode alterar a resposta no caminho de saída. Autenticação, CORS, limitação de taxa e registo são todos middleware.",
            "O Laravel traz uma pilha no kernel, e registás o teu com um fecho ou uma classe. O middleware pode ser global, atribuído a rotas ou agrupado, e recebe o pedido mais um fecho que chama a camada seguinte.",
        ],
        "why": "As preocupações transversais pertencem ao middleware, não aos controllers. Centralizá-las mantém as ações pequenas e torna o pipeline de pedidos explícito e testável.",
        "use_cases": [
            ("Guarda de autenticação", "Um middleware redireciona visitantes para a página de login antes do controller correr."),
            ("Registo de pedidos", "Um middleware regista o método, o caminho e a duração de cada pedido."),
        ],
        "sections": [
            (
                "Um middleware baseado em classe",
                "O handle recebe o pedido e um fecho para continuar o pipeline.",
                "class EnsureTokenIsValid\n{\n    public function handle(Request $request, Closure $next)\n    {\n        if (! $request->bearerToken()) {\n            return response('Unauthorized', 401);\n        }\n        return $next($request);\n    }\n}",
                "Devolve 401 quando não há token bearer, caso contrário continua",
            ),
            (
                "Atribuir middleware a rotas",
                "O middleware pode ser ligado por nome, classe ou grupo.",
                "Route::get('/admin', [AdminController::class, 'index'])\n    ->middleware('auth', 'verified');\n\nRoute::middleware(['web'])->group(function () {\n    Route::get('/dashboard', ...);\n});",
                "A rota corre só depois de auth e verified passarem",
            ),
        ],
        "mistakes": [
            (
                "Fazer trabalho pesado em middleware global",
                "Todos os pedidos pagam o custo, mesmo assets e verificações de saúde.",
                "Limita o middleware às rotas que precisam dele e salta caminhos estáticos.",
            ),
            (
                "Esquecer de chamar $next($request)",
                "O pipeline para e o controller nunca corre, devolvendo uma resposta vazia.",
                "Devolve sempre o resultado de $next($request) quando o pedido deve continuar.",
            ),
        ],
        "challenge": (
            "Porque importa a ordem?",
            "Um middleware de registo envolve um middleware de autenticação. Em que ordem correm na entrada e na saída?",
            "O middleware aninha-se como camadas de cebola.",
            "Na entrada: registo, depois autenticação. Na saída: autenticação, depois registo.",
        ),
        "key_points": [
            "O middleware envolve o pedido antes e depois do controller.",
            "O middleware global, de rota e de grupo cobrem âmbitos diferentes.",
            "O handle recebe o pedido e um fecho $next.",
            "Devolver cedo interrompe o pipeline.",
            "A ordenação determina a execução aninhada.",
        ],
        "questions": [
            ("O que envolve o middleware?", "A ação do controller e a resposta", ["Só a consulta à base de dados", "Só a renderização da view", "Só o encaminhamento"], "O middleware envolve todo o ciclo de vida do pedido, incluindo o controller.", 0),
            ("Como anexas middleware a uma única rota?", "->middleware('auth')", ["->guard('auth')", "->use('auth')", "->protect('auth')"], "O método middleware aceita nomes, classes ou grupos.", 1),
            ("O que acontece se o handle não chamar $next?", "O controller nunca corre e o return do middleware passa a ser a resposta", ["O Laravel lança uma exceção", "O pedido é repetido", "A sessão é limpa"], "Devolver sem continuar interrompe o pipeline.", 2),
            ("Onde vivem os middleware globais?", "No array $middleware do kernel HTTP", ["Em routes/web.php", "Num construtor de controller", "Em .env"], "O kernel lista o middleware que corre em todos os pedidos.", 3),
            ("Porque manter o middleware pequeno?", "Corre em todos os pedidos coincidentes", ["Porque o PHP é de thread única", "Porque o Blade não o pode chamar", "Porque substitui controllers"], "Trabalho pesado em middleware global abranda todos os endpoints.", 1),
            ("O que é um grupo de middleware?", "Um conjunto nomeado de middleware aplicado em conjunto", ["Uma transacção de base de dados", "Uma fila de jobs", "Uma etiqueta de cache"], "Grupos como 'web' e 'api' juntam middleware comum para um tipo de rota.", 2),
            ("Como lê o middleware o corpo do pedido?", "Através do parâmetro Request como um controller", ["Através de $_POST apenas", "Através de uma variável global", "Através da sessão"], "O mesmo objeto Request é injectado no handle.", 3),
            ("Qual é o uso típico de um middleware terminador?", "Correr código depois da resposta ser enviada", ["Bloquear o pedido", "Renderizar uma view", "Abrir uma transacção"], "O terminate corre depois da resposta, útil para profiling ou limpeza.", 0),
        ],
    },
    {
        "title": "Migrações e seeders",
        "description": "Versiona o esquema da base de dados e preenche-a com dados de teste.",
        "reading": [
            "Uma migração é uma classe PHP com métodos up() e down() que descrevem uma alteração ao esquema. Correr php artisan migrate aplica as migrações pendentes por ordem e regista-as na tabela migrations.",
            "Os seeders povoam tabelas com dados iniciais ou de teste, e as factories geram linhas realistas para testes. Juntos tornam a base de dados reproduzível entre máquinas e ambientes.",
        ],
        "why": "Um esquema versionado é a única forma de uma equipa alterar a base de dados em segurança. As migrações e os seeders transformam 'funciona na minha máquina' numa configuração repetível.",
        "use_cases": [
            ("Acrescentar uma coluna", "Uma migração acrescenta colunas anuláveis sem tempo de paragem numa tabela pequena."),
            ("Dados de teste", "Um seeder mais uma factory dá a cada teste um estado inicial conhecido."),
        ],
        "sections": [
            (
                "Uma migração",
                "O up aplica a alteração, o down reverte-a.",
                "Schema::create('posts', function (Blueprint $table) {\n    $table->id();\n    $table->string('title');\n    $table->text('body');\n    $table->foreignId('user_id')->constrained();\n    $table->timestamps();\n});",
                "Cria a tabela posts com um id auto-incremento e timestamps",
            ),
            (
                "Uma factory e um seeder",
                "As factories definem como construir um modelo; os seeders chamam-nas.",
                "class PostFactory extends Factory\n{\n    public function definition()\n    {\n        return ['title' => $this->faker->sentence(), 'body' => $this->faker->paragraph()];\n    }\n}\n\nPost::factory()->count(50)->create();",
                "Insere 50 posts com conteúdo falso",
            ),
        ],
        "mistakes": [
            (
                "Editar uma migração já executada",
                "Outros developers e a produção já aplicaram a versão antiga, por isso a alteração diverge em silêncio.",
                "Cria uma nova migração que altera a tabela em vez de editar a antiga.",
            ),
            (
                "Esquecer o down() ou torná-lo destrutivo",
                "Os rollbacks falham ou destroem dados que não podem ser recuperados.",
                "Implementa o down() para reverter a alteração, e evita drops destrutivos em rollbacks de produção.",
            ),
        ],
        "challenge": (
            "Porque não editar a base de dados à mão?",
            "Um developer acrescenta uma coluna directamente na sua base de dados local. O que parte quando o código é publicado?",
            "O esquema vive no código, não na base de dados.",
            "Falta a migração, por isso outros ambientes e a publicação em produção nunca recebem a coluna e a app parte.",
        ),
        "key_points": [
            "As migrações versionam o esquema no código.",
            "O up aplica e o down reverte.",
            "Os seeders povoam dados iniciais ou de teste.",
            "As factories geram linhas realistas.",
            "Nunca edites uma migração que já correu.",
        ],
        "questions": [
            ("O que fazem up() e down()?", "O up aplica a alteração, o down reverte-a", ["O up lê, o down escreve", "O up cria, o down renomeia", "O up valida, o down comete"], "Uma migração é reversível: o up avança, o down recua.", 0),
            ("Onde são registadas as migrações aplicadas?", "Na tabela migrations", ["Num ficheiro JSON", "Em .env", "Na cache"], "O Laravel regista que migrações correram para aplicar só as novas.", 1),
            ("Para que serve uma factory?", "Gerar instâncias de modelo com dados falsos", ["Compilar assets", "Correr testes", "Fazer cache de consultas"], "As factories definem atributos realistas e criam linhas para testes e seeders.", 2),
            ("Porque evitar editar uma migração que já correu?", "Outros ambientes já aplicaram a versão antiga", ["É mais lento", "Parte o Blade", "Limpa a cache"], "Editar causa divergência silenciosa entre os esquemas local e de produção.", 3),
            ("O que faz php artisan migrate:fresh?", "Apaga todas as tabelas e re-corre todas as migrações", ["Reverte um passo", "Popula a base de dados", "Faz cache da configuração"], "O fresh reconstrói o esquema do zero, útil em desenvolvimento.", 1),
            ("Como acrescentas uma coluna a uma tabela existente?", "Uma nova migração a chamar Schema::table", ["Editar a migração de criação", "Correr um ALTER em bruto via tinker", "Mudar só o modelo"], "Uma nova migração mantém a alteração versionada e reversível.", 2),
            ("O que faz tipicamente um seeder?", "Insere linhas iniciais ou de teste", ["Compilar views", "Limpar caches", "Correr migrações"], "Os seeders povoam tabelas com dados necessários para correr ou testar a app.", 3),
            ("Porque usar factories em testes?", "Cada teste obtém um estado inicial conhecido e isolado", ["Para acelerar consultas", "Para evitar migrações", "Para fazer cache de modelos"], "Factories mais uma base de dados fresca removem a instabilidade por estado residual.", 0),
        ],
    },
]
