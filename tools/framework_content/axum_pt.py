"""Conteudo do track Axum em pt-PT.

Espelho de axum.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "Um router e extratores construídos sobre tower e tokio."

MODULES = [
    {
        "title": "Router e handlers",
        "description": "Encaminha um pedido para uma função async e devolve uma resposta tipada.",
        "reading": [
            "Um handler axum é uma função async cujos argumentos são extratores e cujo tipo de retorno implementa IntoResponse. Um handler que não cumpra isto simplesmente não compila.",
            "Router::new().route(\"/items\", get(list).post(create)) liga routers de método a um caminho. Os parâmetros de caminho usam chavetas, e um extrator Path<T> converte-os num tipo Rust antes de o handler correr.",
        ],
        "why": "O sistema de tipos faz aqui a maior parte da canalização web: se os extratores e o tipo de resposta concordarem, o pedido já está analisado e a resposta já está certa. Ler esse contrato é ler uma app axum.",
        "use_cases": [
            ("Serviços JSON", "Um handler devolve (StatusCode, Json<T>) e o tipo é o contrato."),
            ("Rotas tipadas", "Um Path<u32> recusa um id não numérico antes de o teu código correr."),
        ],
        "sections": [
            (
                "Uma rota com parâmetro de caminho tipado",
                "As chavetas dão nome ao parâmetro; o extrator converte-o.",
                '''use axum::{extract::Path, http::StatusCode, Json};
use serde::Serialize;

#[derive(Serialize)]
struct Item { id: u32, name: String }

async fn read_item(Path(id): Path<u32>) -> Result<Json<Item>, StatusCode> {
    let item = repo::find(id).await.ok_or(StatusCode::NOT_FOUND)?;
    Ok(Json(item))
}

let app = Router::new().route("/items/{id}", get(read_item));''',
                "GET /items/7  -> 200 {\"id\":7,\"name\":\"x\"}\nGET /items/99 -> 404\nGET /items/abc -> 400",
            ),
            (
                "Dois métodos no mesmo caminho",
                "O router de método encadeia os verbos; cada um tem o seu handler.",
                '''let app = Router::new()
    .route("/items", get(list_items).post(create_item))
    .route("/items/{id}", get(read_item).delete(delete_item));''',
                "GET /items -> 200\nPOST /items -> 201\nPUT /items -> 405 Method Not Allowed",
            ),
        ],
        "mistakes": [
            (
                "Fazer uma chamada bloqueante dentro de um handler",
                "A thread do runtime async fica bloqueada e as outras tarefas nela param.",
                "Usa tokio::task::spawn_blocking ou um cliente async para entrada e saída.",
            ),
            (
                "Registar o mesmo caminho duas vezes",
                "O router entra em panic no arranque porque o caminho já tem um router de método.",
                "Encadeia os verbos numa só chamada route, ou usa merge para routers separados.",
            ),
        ],
        "challenge": (
            "Porque não compila o handler?",
            "async fn read(Path(id): Path<u32>) -> Item devolve a struct diretamente. O que quer o compilador?",
            "O tipo de retorno tem de implementar IntoResponse.",
            "Envolve-a, por exemplo -> Json<Item>, ou devolve (StatusCode::OK, Json(item)).",
        ),
        "key_points": [
            "Um handler é uma função async de extratores que devolve IntoResponse.",
            "O route() recebe um caminho e um router de método.",
            "As chavetas declaram parâmetros de caminho; o Path<T> converte-os.",
            "O Result<_, StatusCode> é um tipo de retorno válido.",
            "Registar um caminho duas vezes dá panic no arranque.",
        ],
        "questions": [
            ("O que tem de implementar o tipo de retorno de um handler?", "IntoResponse", ["Só Serialize", "Clone", "Future<Output = ()>"], "O router converte o valor de retorno numa resposta HTTP, que é o que o trait fornece.", 0),
            ("Como ligas GET e POST ao mesmo caminho?", "get(list).post(create) numa só chamada route", ["Duas chamadas route com o mesmo caminho", "Dois routers com o mesmo caminho", "Um interruptor de middleware"], "O router de método encadeia os verbos; uma segunda chamada route para o mesmo caminho dá panic.", 1),
            ("O que faz Path(id): Path<u32>?", "Converte o segmento de caminho num u32 ou recusa o pedido", ["Lê um parâmetro de query", "Lê o corpo como número", "Converte a resposta"], "O extrator desserializa o segmento capturado; uma falha passa a uma resposta de recusa antes de o handler correr.", 2),
            ("Que runtime usa uma app axum por omissão?", "tokio", ["async-std", "smol", "O runtime da biblioteca padrão"], "O axum é construído sobre hyper e tokio, e os handlers são tarefas tokio.", 3),
            ("O que significa aqui uma resposta 405?", "O caminho existe, mas não para esse método", ["O caminho falta", "O handler entrou em panic", "O corpo era inválido"], "O router de método encontrou o caminho e não achou handler para o verbo.", 1),
            ("O que acontece quando um caminho é registado duas vezes?", "O router entra em panic ao ser construído", ["O último registo ganha", "O pedido devolve 500", "Os dois handlers correm"], "O axum recusa a ambiguidade na construção, o que é uma falha de arranque em vez de uma surpresa em execução.", 2),
            ("Como devolve um handler 201 com corpo?", "(StatusCode::CREATED, Json(item))", ["Json(item) com uma macro de cabeçalho", "Uma String com o estado", "Só StatusCode::CREATED"], "O tuplo implementa IntoResponse: o estado é aplicado e o JSON é serializado como corpo.", 3),
            ("Porque é a ordem dos extratores importante?", "Só o último argumento pode consumir o corpo", ["Os extratores têm de estar por ordem alfabética", "O primeiro define o estado", "O Path não pode vir depois do Query"], "O corpo só pode ser lido uma vez, por isso um extrator que o consome, como o Json, tem de vir no fim.", 0),
        ],
    },
    {
        "title": "Estado, erros e camadas",
        "description": "Partilha um pool, transforma erros em respostas e acrescenta middleware com tower.",
        "reading": [
            "Os handlers são clonados por pedido, por isso o estado partilhado é um Arc<AppState> ou um pool, que já é barato de clonar. O with_state liga-o e o State<Arc<AppState>> extrai-o.",
            "Um tipo de erro próprio passa a resposta HTTP ao implementar IntoResponse: mapeia cada variante para um estado e um corpo JSON. As camadas do tower acrescentam registo, tempos limite e compressão em volta do router.",
        ],
        "why": "O estado e os erros são onde um serviço axum cresce: o compilador obriga o tipo de estado a passar por todas as rotas, e um enum de erro mantém os códigos de estado consistentes entre endpoints.",
        "use_cases": [
            ("Pools de ligações", "sqlx::PgPool no AppState, clonado por handler sem custo."),
            ("Erros consistentes", "Um enum mapeia validação para 400, ausência para 404 e interno para 500."),
        ],
        "sections": [
            (
                "Estado partilhado",
                "O with_state fixa o tipo de estado; o extrator vai buscá-lo.",
                '''#[derive(Clone)]
struct AppState { pool: PgPool }

async fn list(State(state): State<AppState>) -> Result<Json<Vec<Item>>, AppError> {
    let items = sqlx::query_as::<_, Item>("select id, name from items")
        .fetch_all(&state.pool).await?;
    Ok(Json(items))
}

let app = Router::new()
    .route("/items", get(list))
    .with_state(AppState { pool });''',
                "Cada handler recebe um clone do AppState, que partilha o mesmo pool",
            ),
            (
                "Um tipo de erro",
                "O enum é dono do mapeamento de falha para estado.",
                '''enum AppError { NotFound, Db(sqlx::Error) }

impl IntoResponse for AppError {
    fn into_response(self) -> Response {
        let (status, msg) = match self {
            AppError::NotFound => (StatusCode::NOT_FOUND, "not found"),
            AppError::Db(e) => {
                tracing::error!(?e, "database error");
                (StatusCode::INTERNAL_SERVER_ERROR, "internal error")
            }
        };
        (status, Json(serde_json::json!({ "error": msg }))).into_response()
    }
}''',
                "GET /items/99 -> 404 {\"error\":\"not found\"}\nBase de dados em baixo -> 500 {\"error\":\"internal error\"}",
            ),
        ],
        "mistakes": [
            (
                "Devolver a mensagem de erro interna ao cliente",
                "O SQL e os caminhos escapam, e o cliente não pode agir sobre eles.",
                "Regista o detalhe com tracing e devolve uma mensagem genérica.",
            ),
            (
                "Pôr uma camada no sítio errado",
                "Uma camada aplicada depois do with_state ou fora do router não envolve as rotas que esperas.",
                "Aplica layer no router que tem as rotas, antes do with_state quando a camada precisa do estado.",
            ),
        ],
        "challenge": (
            "Que estado para um payload mau?",
            "Um handler recebe JSON válido mas uma quantidade negativa. De onde deve vir o 422?",
            "O tipo foi analisado; o valor está errado.",
            "Da validação do próprio handler, através do enum AppError, não do extrator JSON.",
        ),
        "key_points": [
            "O estado é clonado por pedido, por isso deve ser barato de clonar.",
            "O with_state fixa o tipo de estado do router.",
            "O IntoResponse num enum de erro centraliza o mapeamento de estados.",
            "As camadas acrescentam comportamento transversal em volta das rotas.",
            "Regista detalhes, devolve mensagens genéricas.",
        ],
        "questions": [
            ("Porque é o Arc<AppState> o estado partilhado habitual?", "Cloná-lo é barato e todos os handlers partilham os mesmos dados", ["Torna o estado mutável", "Serializa o estado", "É exigido pelo trait"], "Cada pedido clona o estado, por isso um Arc (ou um pool, que já é um Arc por dentro) evita cópias profundas.", 0),
            ("Como se torna um erro próprio numa resposta HTTP?", "Implementando IntoResponse para ele", ["Derivando Serialize", "Embrulhando-o em anyhow", "Implementando Clone"], "O handler devolve Result<_, AppError>, e o IntoResponse decide o estado e o corpo de cada variante.", 1),
            ("O que acrescenta .layer(TraceLayer::new_for_http())?", "Rastreio de pedido e resposta em cada chamada", ["Análise de JSON", "Um pool de base de dados", "Coincidência de rotas"], "A camada tower-http registra método, caminho, estado e latência, que é a base da observabilidade.", 2),
            ("O que faz .nest(\"/api\", api)?", "Monta as rotas sob o prefixo", ["Junta os routers nos mesmos caminhos", "Acrescenta um middleware", "Renomeia os handlers"], "O nest mantém os caminhos filhos relativos; o merge junta rotas sem prefixo.", 3),
            ("O que faz o with_state ao tipo do router?", "Fixa o tipo de estado para os handlers o poderem extrair", ["Clona o estado por rota", "Arranca o servidor", "Acrescenta uma camada"], "Antes dele o router é genérico sobre o estado; depois, o tipo concreto fica definido.", 1),
            ("Porque devolver uma mensagem 500 genérica?", "Os detalhes internos ajudam atacantes e não ajudam o cliente", ["O cliente não consegue ler JSON", "O axum recusa mensagens longas", "Poupa uma linha de registo"], "O detalhe vai para o registo; o cliente recebe um contrato estável.", 2),
            ("Que erro deve ser 422 em vez de 400?", "Um corpo bem formado cujos valores violam uma regra de negócio", ["Um corpo que não é JSON válido", "Um parâmetro de caminho em falta", "Uma rota desconhecida"], "A sintaxe estava bem, a semântica não, por isso o pedido é não processável em vez de malformado.", 3),
            ("Qual é o risco de uma camada de tempo limite global demasiado curta?", "Pedidos lentos legítimos são cancelados", ["O router deixa de compilar", "As camadas correm duas vezes", "O estado perde-se"], "Um tempo limite é uma decisão de política: apertado demais e pedidos corretos falham com carga normal.", 0),
        ],
    },
    {
        "title": "Extratores e corpos JSON",
        "description": "Consome o corpo uma vez, recusa entrada má com o estado certo e valida o que foi analisado.",
        "reading": [
            "O Json<T> desserializa o corpo com serde e recusa um tipo de conteúdo errado com 415 e um payload malformado com 422. O Query<T> faz o mesmo para a string de query, e ambos indicam o campo que falhou.",
            "O corpo só pode ser consumido uma vez, por isso um extrator de corpo tem de ser o último argumento. Para validação além do serde, implementa FromRequest num newtype ou valida explicitamente no handler.",
        ],
        "why": "A maior parte do tratamento de entrada numa API é analisar e recusar. Usar os extratores integrados mantém esse código fora do handler e dá aos clientes estados de erro consistentes de graça.",
        "use_cases": [
            ("Endpoints de procura", "Query<Search> com campos opcionais e valores por omissão do serde."),
            ("Payloads validados", "Um newtype que recusa uma quantidade negativa antes de o handler a ver."),
        ],
        "sections": [
            (
                "Um corpo tipado e uma query tipada",
                "O serde é dono da forma; os extratores são donos da análise.",
                '''#[derive(Deserialize)]
struct Create { name: String, price: f64 }

#[derive(Deserialize)]
struct Search { page: Option<u32>, q: Option<String> }

async fn create(Json(body): Json<Create>) -> (StatusCode, Json<Create>) {
    (StatusCode::CREATED, Json(body))
}

async fn search(Query(s): Query<Search>) -> Json<u32> {
    Json(s.page.unwrap_or(1))
}''',
                "POST {name,price} -> 201\nPOST text/plain -> 415\nGET /items?page=2 -> 2",
            ),
            (
                "Um extrator que valida",
                "O FromRequest corre a verificação e devolve a recusa.",
                '''struct Positive(f64);

impl<S: Send + Sync> FromRequest<S> for Positive {
    type Rejection = (StatusCode, &'static str);

    async fn from_request(req: Request, state: &S) -> Result<Self, Self::Rejection> {
        let Json(v): Json<f64> = Json::from_request(req, state).await
            .map_err(|_| (StatusCode::BAD_REQUEST, "expected a number"))?;
        if v <= 0.0 {
            return Err((StatusCode::UNPROCESSABLE_ENTITY, "must be positive"));
        }
        Ok(Positive(v))
    }
}''',
                "POST -1 -> 422 {\"detail\":\"must be positive\"}",
            ),
        ],
        "mistakes": [
            (
                "Pôr Json<T> antes de outro extrator",
                "O corpo é consumido e o extrator seguinte não pode correr, por isso o handler não compila.",
                "Mantém o extrator de corpo no fim, e lê cabeçalhos ou estado antes dele.",
            ),
            (
                "Confiar no serde para regras de negócio",
                "A desserialização prova a forma, não que uma quantidade seja positiva ou uma data esteja no futuro.",
                "Valida no handler ou num extrator próprio e mapeia a falha para 422.",
            ),
        ],
        "challenge": (
            "Que estado para o tipo de conteúdo errado?",
            "Um cliente envia dados de formulário para um endpoint que espera Json<T>. Que estado devolve o axum, e porque não 400?",
            "O extrator distingue um tipo não suportado de um corpo malformado.",
            "415 Unsupported Media Type - o corpo pode estar perfeitamente válido, só não é o tipo declarado.",
        ),
        "key_points": [
            "O Json<T> analisa o corpo com serde.",
            "Um tipo de conteúdo errado dá 415; JSON malformado dá 422.",
            "O Query<T> analisa e preenche os valores por omissão da query.",
            "O extrator de corpo tem de ser o último.",
            "Os extratores próprios implementam FromRequest.",
        ],
        "questions": [
            ("Que estado devolve o Json<T> para o tipo de conteúdo errado?", "415 Unsupported Media Type", ["400 Bad Request", "422 Unprocessable Entity", "406 Not Acceptable"], "O extrator verifica o cabeçalho antes de analisar, e o payload pode muito bem ser válido noutro formato.", 0),
            ("Que estado produz um corpo JSON malformado?", "400 Bad Request", ["415 Unsupported Media Type", "500 Internal Server Error", "406 Not Acceptable"], "Um corpo que não pode ser analisado é um erro do cliente na sua sintaxe, que o axum reporta como recusa 400.", 1),
            ("Porque tem o Json<T> de ser o último argumento?", "O corpo só pode ser consumido uma vez", ["Tem de correr depois do State", "O Query precisa do corpo", "A ordem não importa"], "Os extratores que leem o corpo tomam posse dele, por isso nada depois deles o pode ler outra vez.", 2),
            ("O que faz o Query<Search> com um campo opcional ausente?", "Deixa-o como None quando o tipo é Option", ["Falha o pedido", "Usa uma string vazia", "Lê-o do corpo"], "O serde trata o Option como opcional, e é assim que se exprimem valores por omissão e filtros opcionais.", 3),
            ("O que é uma recusa no axum?", "O tipo de erro que um extrator devolve quando a análise falha", ["Um panic no handler", "Uma falha de middleware", "Uma ligação fechada"], "Cada extrator declara a sua recusa, e a implementação por omissão transforma-a numa resposta.", 1),
            ("Quando vale a pena um extrator próprio?", "Quando a mesma validação se aplica a vários handlers", ["Quando o corpo é grande", "Quando a rota tem parâmetro de caminho", "Quando a resposta é JSON"], "Um extrator mantém a regra num só sítio e torna os handlers mais curtos e consistentes.", 2),
            ("O que deve devolver uma violação de regra de negócio?", "422 Unprocessable Entity", ["415 Unsupported Media Type", "301 Moved Permanently", "503 Service Unavailable"], "O pedido é sintaticamente válido e semanticamente recusado, que é o caso do 422.", 3),
            ("O que significa uma resposta 413?", "O corpo excede o limite configurado", ["A rota desapareceu", "O método está errado", "O JSON tem um erro de sintaxe"], "O axum aplica um limite de corpo por omissão, e ultrapassá-lo é recusado antes de o handler correr.", 0),
        ],
    },
    {
        "title": "Testar o router",
        "description": "Chama a app como serviço tower num teste e verifica estado e JSON.",
        "reading": [
            "Um Router implementa tower::Service, por isso um teste pode chamá-lo diretamente com oneshot e um Request. Não se abre porta e a pilha toda corre no processo do teste.",
            "O corpo da resposta é um fluxo: junta-o com http_body_util::BodyExt e depois compara o estado e o JSON analisado. Para testes com estado, constrói a app com um pool de teste e um auxiliar que a devolve.",
        ],
        "why": "Os testes de router correm em milissegundos e apanham os dois erros que importam: uma rota que não está montada e uma forma de resposta que o cliente não consegue analisar.",
        "use_cases": [
            ("Testes de contrato", "Verifica 201 com o cabeçalho Location numa rota de criação."),
            ("Mapeamento de erros", "Verifica que o enum de erro produz o estado e o corpo documentados."),
        ],
        "sections": [
            (
                "Um pedido num teste",
                "O oneshot consome o router, o que serve para um pedido por teste.",
                '''use tower::ServiceExt;
use http_body_util::BodyExt;

#[tokio::test]
async fn missing_item_is_404() {
    let app = test_app().await;
    let res = app
        .oneshot(Request::builder().uri("/items/99").body(Body::empty()).unwrap())
        .await.unwrap();

    assert_eq!(res.status(), StatusCode::NOT_FOUND);
}''',
                "test missing_item_is_404 ... ok",
            ),
            (
                "Verificar o corpo JSON",
                "O fluxo do corpo é juntado em bytes e analisado.",
                '''let res = app.oneshot(req).await.unwrap();
let bytes = res.into_body().collect().await.unwrap().to_bytes();
let body: serde_json::Value = serde_json::from_slice(&bytes).unwrap();
assert_eq!(body["id"], 7);''',
                "A verificação nomeia o campo exato em vez da string toda",
            ),
        ],
        "mistakes": [
            (
                "Testar só a função do handler",
                "Os extratores, o encaminhamento e o mapeamento de erros ficam de fora, que é onde vivem a maioria dos erros.",
                "Envia um Request pelo router para a cadeia real correr.",
            ),
            (
                "Arrancar um servidor numa porta fixa nos testes",
                "Testes em paralelo lutam pela porta e a suite fica instável na CI.",
                "Usa oneshot no router, ou liga à porta 0 quando é preciso um socket real.",
            ),
        ],
        "challenge": (
            "Porque não compila o teste?",
            "O teste chama app.oneshot(...) e o compilador diz que o serviço foi movido. Como se faz um segundo pedido?",
            "O oneshot consome o valor.",
            "Constrói a app outra vez para cada pedido, ou clona o router antes da primeira chamada.",
        ),
        "key_points": [
            "Um Router é um serviço tower e pode ser chamado diretamente.",
            "O oneshot envia um pedido sem socket.",
            "O corpo é um fluxo e tem de ser juntado.",
            "Verifica o estado e o JSON analisado.",
            "Construir a app por teste mantém o estado isolado.",
        ],
        "questions": [
            ("O que faz Router::oneshot?", "Envia um pedido pelo router no mesmo processo", ["Abre uma ligação TCP", "Arranca um servidor em segundo plano", "Chama o handler diretamente"], "O oneshot é um método tower que conduz o serviço uma vez com o pedido dado.", 0),
            ("Porque não é o corpo da resposta já uma string?", "É um fluxo de frames que tem de ser juntado", ["O axum comprime-o", "Está cifrado", "Só o estado está disponível"], "Juntar o corpo com o BodyExt lê todos os frames para bytes.", 1),
            ("O que prova o teste que um teste unitário do handler não prova?", "Encaminhamento, extração e mapeamento de erros em conjunto", ["Só a lógica do handler", "O esquema da base de dados", "A configuração da compilação"], "O pedido passa pelo router, por isso uma rota em falta ou um estado errado é apanhado.", 2),
            ("Porque evitar uma porta fixa nos testes?", "Testes em paralelo colidem e a CI fica instável", ["As portas não são permitidas em testes", "O axum não pode ligar duas vezes", "O router precisa de TLS"], "Ligar a uma porta efémera ou evitar o socket por completo remove o recurso partilhado.", 3),
            ("O que permite um Clone no router?", "Enviar vários pedidos num só teste", ["Partilhar o estado entre processos", "Saltar as camadas", "Guardar respostas em cache"], "Um router clonado trata outro pedido, o que o consumo do oneshot impede de outra forma.", 1),
            ("Como verificas um cabeçalho?", "Lês-lo da resposta com o nome tipado do cabeçalho", ["Analisas o corpo", "Verificas o pedido", "Lês a configuração do router"], "Os cabeçalhos da resposta estão disponíveis no objeto de resposta antes de o corpo ser consumido.", 2),
            ("Que base de dados de teste mantém os testes independentes?", "Um pool novo por teste, muitas vezes em memória ou a partir de um modelo", ["A base de dados de produção", "Um ficheiro partilhado no git", "Um pool global único"], "Estado novo por teste remove efeitos de ordem e torna uma falha reproduzível.", 3),
            ("O que deve verificar um teste de rota de criação?", "201, um cabeçalho Location e o corpo analisado", ["Só o estado", "Só o corpo", "Os registos do servidor"], "Os três juntos são o contrato com que o cliente conta.", 0),
        ],
    },
    {
        "title": "Encerramento e observabilidade",
        "description": "Regista cada pedido, para com limpeza e dá ao orquestrador um sinal fiável.",
        "reading": [
            "O tracing_subscriber constrói o subscritor, e o TraceLayer emite um span por pedido com método, caminho, estado e latência. Um id de pedido num cabeçalho ou numa extensão liga os registos de uma chamada do cliente.",
            "O axum::serve(...).with_graceful_shutdown(signal) deixa de aceitar ligações e espera pelos pedidos em curso. Uma rota de saúde e uma camada de tempo limite completam o básico operacional.",
        ],
        "why": "Um serviço que não pode ser observado nem parar com limpeza é um serviço que perde pedidos em cada publicação. Ambos são poucas linhas em axum, por isso não há razão para os saltar.",
        "use_cases": [
            ("Kubernetes", "O SIGTERM dispara um encerramento limpo enquanto a prontidão esvazia o tráfego."),
            ("Depuração", "Um id de pedido liga o registo de acesso ao erro da base de dados."),
        ],
        "sections": [
            (
                "Rastreio e um tempo limite",
                "O subscritor é inicializado uma vez; as camadas envolvem todas as rotas.",
                '''tracing_subscriber::fmt()
    .with_env_filter(EnvFilter::from_default_env())
    .init();

let app = Router::new()
    .route("/health", get(|| async { StatusCode::OK }))
    .layer(TraceLayer::new_for_http())
    .layer(TimeoutLayer::new(Duration::from_secs(10)));''',
                "INFO request{method=GET path=/items status=200 latency=12ms}",
            ),
            (
                "Encerramento limpo",
                "O future resolve no SIGTERM e o servidor esvazia.",
                '''let listener = tokio::net::TcpListener::bind("0.0.0.0:3000").await?;
axum::serve(listener, app)
    .with_graceful_shutdown(async {
        tokio::signal::ctrl_c().await.ok();
    })
    .await?;''',
                "Ctrl+C -> sem ligações novas, os pedidos em curso terminam, o processo sai",
            ),
        ],
        "mistakes": [
            (
                "Registar o corpo de todos os pedidos",
                "Os corpos têm tokens e dados pessoais, e registá-los é um problema de conformidade.",
                "Regista método, caminho, estado e latência, e oculta cabeçalhos sensíveis.",
            ),
            (
                "Sair imediatamente no SIGTERM",
                "Os pedidos em curso são cortados e os clientes vêem ligações reiniciadas durante uma publicação.",
                "Usa with_graceful_shutdown e dá ao orquestrador um período de tolerância.",
            ),
        ],
        "challenge": (
            "Porque aparecem 502 nas publicações?",
            "Cada publicação progressiva produz alguns 502 do pod antigo. Quais são as duas causas prováveis?",
            "Tráfego e encerramento.",
            "A prontidão não é esvaziada antes do SIGTERM, e o processo sai sem esperar pelos pedidos em curso.",
        ),
        "key_points": [
            "O tracing_subscriber é inicializado uma vez no arranque.",
            "O TraceLayer registra método, caminho, estado e latência.",
            "Um id de pedido liga registos entre serviços.",
            "O with_graceful_shutdown esvazia os pedidos em curso.",
            "Nunca registes corpos de pedido com credenciais.",
        ],
        "questions": [
            ("O que emite TraceLayer::new_for_http?", "Um span por pedido com método, caminho, estado e latência", ["Um registo de consultas à base de dados", "O corpo da resposta", "Um painel de métricas"], "A camada instrumenta o ciclo do pedido, que é a base dos registos de acesso e da análise de latência.", 0),
            ("O que faz o with_graceful_shutdown?", "Deixa de aceitar ligações e espera pelos pedidos em curso", ["Mata o processo de imediato", "Reinicia o servidor", "Fecha o pool de base de dados logo"], "O servidor esvazia, por isso uma publicação não corta uma resposta a meio.", 1),
            ("Porque não registar corpos de pedido?", "Têm credenciais e dados pessoais", ["São grandes demais para o terminal", "O tracing não consegue registar strings", "Atrasa o router"], "Os registos são copiados, enviados e guardados, por isso payloads sensíveis nunca os devem alcançar.", 2),
            ("Para que serve um id de pedido?", "Correlaciona os registos de um pedido do cliente", ["Autentica o utilizador", "Guarda a resposta em cache", "Encaminha o pedido"], "Um id em cabeçalho ou extensão é anexado a cada linha de registo, por isso a sequência é reconstruível.", 3),
            ("O que faz uma camada de tempo limite quando dispara?", "Devolve uma resposta de tempo limite e cancela o future do handler", ["Repete o pedido", "Regista e continua à espera", "Fecha o servidor"], "O future é descartado, por isso o handler tem de ser seguro a cancelamento para isso ser correto.", 1),
            ("Que endpoint deve um orquestrador consultar para vivacidade?", "Uma rota barata que prove que o processo responde", ["Uma rota que consulta a base de dados", "O endpoint de negócio mais lento", "Uma rota que escreve uma linha"], "A vivacidade é sobre o processo, por isso não pode depender de um serviço a jusante.", 2),
            ("Porque tem um handler cancelado de ser seguro a cancelamento?", "Um future pode ser descartado entre pontos de await", ["O cancelamento dá panic por omissão", "O tokio volta a correr o handler", "O corpo perde-se"], "Descartar o future deixa o trabalho a meio como está, por isso a limpeza não pode depender do fim da função.", 3),
            ("Como se configura o filtro de registo a partir do ambiente?", "EnvFilter::from_default_env com RUST_LOG", ["Uma flag de funcionalidade no Cargo.toml", "Uma constante no main", "O número da porta"], "O RUST_LOG define o nível por crate sem nova compilação, e é isso que torna a depuração em produção possível.", 0),
        ],
    },
]
