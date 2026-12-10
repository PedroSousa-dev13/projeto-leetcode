"""Conteudo do track Actix Web em pt-PT.

Espelho de actix.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "Um framework web rápido em Rust, construído sobre o modelo de atores."

MODULES = [
    {
        "title": "Servidor e handlers",
        "description": "Arranca um servidor, registra rotas e devolve respostas tipadas.",
        "reading": [
            "Uma app Actix Web é um App construído dentro de HttpServer::new, com serviços registados por rota e método. O servidor liga um endereço, corre um trabalhador por núcleo e entrega cada pedido à fábrica da app.",
            "Um handler é uma função async cujos argumentos implementam FromRequest e cujo tipo de retorno implementa Responder. O HttpResponse constrói o estado e o corpo, e o impl Responder deixa um handler devolver formas diferentes.",
        ],
        "why": "O Actix Web é rápido porque o modelo de trabalhadores e os responders tipados evitam trabalho em tempo de pedido. Conhecer a fábrica e o contrato do responder é o que mantém uma rota previsível sob concorrência.",
        "use_cases": [
            ("Serviços JSON", "HttpResponse::Ok().json(item) é o caminho todo da resposta."),
            ("Respostas mistas", "O impl Responder deixa um handler responder com JSON ou com um redirecionamento."),
        ],
        "sections": [
            (
                "Um servidor com duas rotas",
                "A closure corre uma vez por trabalhador, por isso cada trabalhador constrói o seu App.",
                '''#[actix_web::main]
async fn main() -> std::io::Result<()> {
    HttpServer::new(|| {
        App::new()
            .route("/", web::get().to(index))
            .route("/items/{id}", web::get().to(read_item))
    })
    .bind(("127.0.0.1", 8080))?
    .run()
    .await
}

async fn index() -> impl Responder {
    HttpResponse::Ok().body("hello")
}''',
                "GET /        -> 200 hello\nGET /items/7 -> 200 {\"id\":7,...}",
            ),
            (
                "Um parâmetro de caminho e um estado",
                "O web::Path converte o segmento; a resposta define o estado.",
                '''async fn read_item(path: web::Path<u32>) -> impl Responder {
    match repo::find(path.into_inner()).await {
        Some(item) => HttpResponse::Ok().json(item),
        None => HttpResponse::NotFound().finish(),
    }
}''',
                "GET /items/7  -> 200 {\"id\":7}\nGET /items/99 -> 404",
            ),
        ],
        "mistakes": [
            (
                "Construir a app com estado mutável partilhado fora da closure",
                "A closure move o valor, por isso tem de ser clonado ou embrulhado em web::Data.",
                "Cria o objeto partilhado uma vez e clona um Arc ou Data para dentro da fábrica.",
            ),
            (
                "Bloquear dentro de um handler",
                "A thread do trabalhador fica bloqueada e as outras ligações que ele serve esperam.",
                "Usa web::block ou um cliente async para ficheiros e base de dados.",
            ),
        ],
        "challenge": (
            "Porque não compila a closure?",
            "HttpServer::new(|| App::new().app_data(pool)) não compila porque o pool é movido. Qual é a correção?",
            "A closure corre por trabalhador.",
            "Embrulha o pool em web::Data e clona-o dentro da closure, para cada trabalhador receber um handle.",
        ),
        "key_points": [
            "O HttpServer::new recebe uma fábrica que corre por trabalhador.",
            "As rotas ligam um caminho e um método a um handler.",
            "Os handlers devolvem impl Responder.",
            "O web::Path converte o segmento capturado.",
            "Nunca bloqueies a thread do trabalhador.",
        ],
        "questions": [
            ("Quantas vezes corre a closure do HttpServer::new?", "Uma vez por thread de trabalho", ["Uma vez por pedido", "Uma vez por rota", "Só no arranque"], "Cada trabalhador constrói o seu App, e é por isso que o estado partilhado tem de ser clonado para dentro da closure.", 0),
            ("O que tem um handler de devolver?", "Um tipo que implementa Responder", ["Sempre uma String", "Só um HttpResponse", "Um Future<Output = ()>"], "O trait responder converte o valor na resposta HTTP, e é isso que faz o impl Responder funcionar.", 1),
            ("O que faz web::Path<u32>?", "Converte o segmento de caminho num u32", ["Lê a string de query", "Analisa o corpo JSON", "Lê um cabeçalho"], "O extrator falha o pedido com um 400 quando o segmento não converte.", 2),
            ("Que chamada devolve 404 com corpo vazio?", "HttpResponse::NotFound().finish()", ["HttpResponse::Ok().json(None)", "HttpResponse::BadRequest().body(\"\")", "HttpResponse::NoContent().finish()"], "O finish envia o estado sem payload, que é a forma certa para um não encontrado.", 3),
            ("Porque deve um handler evitar entrada e saída bloqueante?", "Bloqueia o trabalhador que serve outras ligações", ["O Actix não pode fazer await", "Bloquear dá panic", "O router recusa"], "Cada trabalhador conduz muitas ligações, por isso uma chamada bloqueante atrasa todas.", 1),
            ("O que faz .bind((\"127.0.0.1\", 8080))?", "Reserva o endereço e a porta para o servidor", ["Liga a uma base de dados", "Registra uma rota", "Arranca um trabalhador"], "O bind devolve o construtor do servidor, e o run começa a aceitar ligações.", 2),
            ("Como devolve um handler tipos de conteúdo diferentes?", "Devolve impl Responder e constrói a resposta por ramo", ["Devolve só uma String", "Usa duas rotas", "Converte o corpo"], "O impl Responder aceita qualquer ramo que implemente o trait, como JSON ou um estado vazio.", 3),
            ("Qual é o número de trabalhadores por omissão?", "O número de núcleos disponíveis", ["Um", "Dois por núcleo", "Sessenta e quatro"], "Um trabalhador por núcleo é o padrão, e o workers(n) sobrepõe-se quando a carga é sobretudo de entrada e saída.", 0),
        ],
    },
    {
        "title": "Extratores, estado e erros",
        "description": "Partilha estado com web::Data, consome corpos e mapeia erros para respostas.",
        "reading": [
            "O web::Data embrulha o estado partilhado num Arc e é clonado para a app. Um handler pede Data<AppState> e recebe a mesma instância em todos os trabalhadores.",
            "Os extratores correm pela ordem dos argumentos: web::Path, web::Query, web::Json e web::Form falham cada um com o seu estado. Implementar ResponseError no teu tipo de erro dá o mesmo tratamento às falhas de domínio.",
        ],
        "why": "O estado e os erros são as duas metades de um handler que não é um brinquedo: um decide o que todos os pedidos partilham, o outro decide o que se diz ao cliente quando algo falha.",
        "use_cases": [
            ("Pools de ligações", "Data<Pool> é clonado por trabalhador e partilhado com todos os handlers."),
            ("Erros de domínio", "Um enum mapeia não encontrado para 404 e conflito para 409."),
        ],
        "sections": [
            (
                "Estado partilhado com Data",
                "O estado é construído uma vez e clonado para a fábrica.",
                '''let pool = sqlx::PgPool::connect(&dsn).await?;

HttpServer::new(move || {
    App::new()
        .app_data(web::Data::new(pool.clone()))
        .route("/items", web::get().to(list))
})

async fn list(pool: web::Data<sqlx::PgPool>) -> Result<web::Json<Vec<Item>>, MyError> {
    let items = sqlx::query_as!(Item, "select id, name from items")
        .fetch_all(pool.get_ref()).await?;
    Ok(web::Json(items))
}''',
                "Cada trabalhador clona um handle para o mesmo pool",
            ),
            (
                "Um erro de domínio como resposta",
                "O ResponseError define o estado; o corpo fica teu.",
                '''#[derive(Debug)]
enum MyError { NotFound, Db(sqlx::Error) }

impl ResponseError for MyError {
    fn status_code(&self) -> StatusCode {
        match self {
            MyError::NotFound => StatusCode::NOT_FOUND,
            MyError::Db(_) => StatusCode::INTERNAL_SERVER_ERROR,
        }
    }

    fn error_response(&self) -> HttpResponse {
        HttpResponse::build(self.status_code())
            .json(serde_json::json!({ "error": self.to_string() }))
    }
}''',
                "Um handler que devolve Err(MyError::NotFound) produz 404 com o corpo JSON",
            ),
        ],
        "mistakes": [
            (
                "Guardar dados por pedido no estado partilhado",
                "O estado é partilhado entre trabalhadores e pedidos, por isso os valores sobrepõem-se.",
                "Mantém os valores por pedido no handler e usa extensões para dados de âmbito de pedido.",
            ),
            (
                "Devolver o texto cru do erro da base de dados",
                "O cliente fica a saber o esquema e a consulta, e o detalhe não lhe serve para nada.",
                "Regista o erro com tracing e devolve um corpo genérico.",
            ),
        ],
        "challenge": (
            "Que erro recebe 409?",
            "Um handler de criação falha porque o email único já existe. Que variante e estado o exprimem?",
            "O pedido é válido; o estado entra em conflito.",
            "Uma variante Conflict mapeada para 409, lançada pelo handler e registada à parte dos erros de validação.",
        ),
        "key_points": [
            "O web::Data embrulha o estado partilhado num Arc.",
            "A fábrica da app clona o handle por trabalhador.",
            "Os extratores falham com os seus próprios códigos de estado.",
            "O ResponseError mapeia um erro de domínio para uma resposta.",
            "Dados por pedido nunca pertencem ao estado partilhado.",
        ],
        "questions": [
            ("O que contém o web::Data?", "Um Arc em volta do estado partilhado", ["Uma global mutável", "Uma cópia por pedido", "Uma string de ligação à base de dados"], "O Data é o valor partilhado idiomático, clonado sem custo para cada trabalhador e handler.", 0),
            ("Que extrator analisa o corpo JSON?", "web::Json<T>", ["web::Query<T>", "web::Form<T>", "web::Path<T>"], "Desserializa com serde e recusa um payload mau com o erro de cliente correspondente.", 1),
            ("O que dá implementar ResponseError a um tipo de erro?", "Um estado e uma resposta quando o handler devolve Err", ["Repetições automáticas", "Serialização para o corpo", "Uma transação de base de dados"], "O Result do handler é convertido pelo trait, por isso o mapeamento vive num só sítio.", 2),
            ("Porque é um erro guardar dados por pedido em web::Data?", "O estado é partilhado entre pedidos e trabalhadores", ["O Data é imutável", "Não pode ter structs", "É libertado depois do primeiro pedido"], "Pedidos concorrentes sobrepor-se-iam nos valores uns dos outros, o que é uma corrida de dados na lógica.", 3),
            ("O que deixa o error_response personalizar?", "O corpo e os cabeçalhos da resposta de erro", ["Só o estado", "O nível de registo", "A política de repetição"], "O método do trait constrói a resposta toda, e é aí que se escolhe a forma JSON.", 1),
            ("Que estado serve a um corpo JSON malformado?", "400 Bad Request", ["415 Unsupported Media Type", "409 Conflict", "501 Not Implemented"], "O extrator reporta um payload que não consegue analisar como erro do cliente.", 2),
            ("O que deve o cliente ver numa falha interna da base de dados?", "Uma mensagem 500 genérica", ["A instrução SQL", "A string de ligação", "Um rasto de pilha"], "O detalhe pertence ao registo; a resposta fica estável e segura.", 3),
            ("Como reportam os extratores as suas falhas?", "Através do tipo de erro do extrator, que passa a resposta", ["Entrando em panic", "Devolvendo uma String", "Só através de um tratador global"], "Cada extrator tem um erro que implementa ResponseError, por isso um caminho ou corpo mau nunca chega ao handler.", 0),
        ],
    },
    {
        "title": "Middleware e âmbitos",
        "description": "Agrupa rotas num âmbito e envolve-as com registo, compressão e guardas.",
        "reading": [
            "O web::scope agrupa serviços sob um prefixo, por isso /api/users é declarado uma vez. As guardas decidem se uma rota coincide de todo, que é como se exprime uma condição de anfitrião ou de cabeçalho.",
            "O middleware envolve o serviço: wrap com uma fábrica de middleware para trabalho a sério, wrap_fn para uma closure num teste ou numa app pequena. A ordem de registo é a ordem por que o pedido passa por eles.",
        ],
        "why": "Sem âmbitos e middleware, cada rota repete o seu prefixo e o seu código transversal. Com eles, a app tem um sítio para a superfície da API e um sítio para registo e compressão.",
        "use_cases": [
            ("API com versões", "web::scope(\"/api/v1\") mantém o prefixo fora de cada handler."),
            ("Registos de acesso", "O middleware Logger escreve uma linha por pedido."),
        ],
        "sections": [
            (
                "Um âmbito com uma guarda",
                "Só os pedidos para esse anfitrião chegam ao âmbito.",
                '''App::new()
    .service(
        web::scope("/api/v1")
            .service(web::resource("/items").route(web::get().to(list)))
    )
    .wrap(middleware::Logger::default())
    .wrap(middleware::Compress::default())''',
                "GET /api/v1/items -> 200\nGET /items        -> 404",
            ),
            (
                "Um middleware de closure",
                "O wrap_fn vê o pedido e pode cortar o caminho antes do handler.",
                '''App::new()
    .wrap_fn(|req, srv| {
        let started = std::time::Instant::now();
        let fut = srv.call(req);
        async move {
            let res = fut.await?;
            tracing::info!("{}ms", started.elapsed().as_millis());
            Ok(res)
        }
    })''',
                "Cada pedido registra a sua duração depois de o handler terminar",
            ),
        ],
        "mistakes": [
            (
                "Envolver depois do serviço que devia proteger",
                "O middleware aplica-se aos serviços registados antes do wrap em alguns casos e a nenhum noutros, por isso a rota fica desprotegida.",
                "Regista o wrap uma vez no App ou no âmbito, e confirma com um pedido.",
            ),
            (
                "Usar uma guarda para autorização",
                "Uma guarda decide a coincidência, não a permissão, e o erro é um 404 em vez de um 403.",
                "Verifica a permissão dentro do handler ou de um middleware e devolve o estado certo.",
            ),
        ],
        "challenge": (
            "Porque aparece a linha de registo antes do handler?",
            "Um wrap_fn registra e depois chama srv.call(req) sem await. A linha aparece antes do trabalho. Porquê?",
            "O future ainda não foi conduzido.",
            "O srv.call devolve um future; o registo tem de acontecer depois do fut.await dentro do bloco async.",
        ),
        "key_points": [
            "O web::scope prefixa as rotas uma vez.",
            "As guardas decidem se uma rota coincide.",
            "O wrap aplica um middleware à app ou ao âmbito.",
            "O wrap_fn é a forma de closure para casos pequenos.",
            "Uma guarda não é uma verificação de autorização.",
        ],
        "questions": [
            ("O que faz web::scope(\"/api\")?", "Prefixa as rotas registadas lá dentro", ["Acrescenta uma verificação de autorização", "Cria um servidor novo", "Acrescenta um cabeçalho"], "O âmbito constrói o caminho completo a partir do prefixo e dos caminhos dos recursos interiores.", 0),
            ("O que decide se uma rota coincide de todo?", "Uma guarda", ["Um middleware", "Um responder", "Um extrator"], "As guardas são predicados sobre o pedido, avaliados antes de o handler ser escolhido.", 1),
            ("Onde deve a autorização ser imposta?", "No handler ou num middleware, com uma resposta 403", ["Numa guarda, que devolve 404", "Na tabela de rotas", "No cliente"], "Uma guarda esconde a rota (404), que é uma resposta diferente de uma permissão negada (403).", 2),
            ("O que acontece quando um middleware é registado com wrap?", "Envolve os serviços dessa app ou âmbito", ["Cria um trabalhador novo", "Substitui o handler", "Corre uma vez no arranque"], "A cadeia corre em volta do serviço encontrado, pela ordem de registo.", 3),
            ("Porque tem um middleware de closure de fazer await à chamada interior?", "O future não faz trabalho até ser conduzido", ["O Actix exige duas chamadas", "O pedido é clonado", "O handler corre de imediato"], "O srv.call devolve um future; sem await o trabalho nunca acontece e a ordem parece errada.", 1),
            ("O que escreve o middleware::Logger?", "Uma linha de acesso por pedido com estado e tempo", ["O corpo da resposta", "As consultas à base de dados", "Um rasto de pilha"], "É o registo de acesso padrão, e costuma ser a primeira camada de observabilidade a acrescentar.", 2),
            ("O que faz o Compress?", "Comprime as respostas quando o cliente aceita", ["Comprime a base de dados", "Comprime o binário", "Comprime os registos"], "Negocia a codificação a partir do Accept-Encoding e aplica-a ao corpo da resposta.", 3),
            ("Porque agrupar rotas num âmbito em vez de repetir o prefixo?", "Um só sítio é dono do prefixo e do middleware partilhado", ["Os âmbitos são mais rápidos", "Os handlers não podem ter caminhos", "As guardas exigem um âmbito"], "Um nome mudado ou um middleware novo toca numa linha em vez de em todas as rotas.", 0),
        ],
    },
    {
        "title": "Testar a app",
        "description": "Arranca a app no mesmo processo, envia TestRequests e verifica estado e JSON.",
        "reading": [
            "O actix_web::test expõe init_service e call_service, mais construtores TestRequest. A app é criada no processo do teste, por isso não há socket nem pool de trabalhadores.",
            "O corpo da resposta é lido com test::read_body ou test::read_body_json. Para um handler que precisa de estado, constrói o serviço com o mesmo app_data da produção, normalmente um pool de teste.",
        ],
        "why": "Os testes no mesmo processo correm em milissegundos e exercitam o encaminhamento, os extratores e o mapeamento de erros reais, que é exatamente a camada onde os erros de Actix Web se escondem.",
        "use_cases": [
            ("Testes de rota", "Verifica um 404 e um 200 sem arrancar um servidor."),
            ("Testes de corpo", "Verifica o JSON campo a campo com read_body_json."),
        ],
        "sections": [
            (
                "Um pedido pela app",
                "O serviço é inicializado uma vez por teste e o pedido é construído pelo auxiliar de teste.",
                '''#[actix_web::test]
async fn missing_item_is_404() {
    let app = test::init_service(
        App::new().route("/items/{id}", web::get().to(read_item))
    ).await;

    let req = test::TestRequest::get().uri("/items/99").to_request();
    let res = test::call_service(&app, req).await;
    assert_eq!(res.status(), StatusCode::NOT_FOUND);
}''',
                "test missing_item_is_404 ... ok",
            ),
            (
                "Verificar o JSON",
                "O corpo é desserializado no mesmo tipo que o cliente usaria.",
                '''let body: Item = test::read_body_json(res).await;
assert_eq!(body.id, 7);''',
                "A verificação nomeia o campo, não a string crua",
            ),
        ],
        "mistakes": [
            (
                "Testar com base de dados e rede reais",
                "A suite fica lenta, instável e insegura de correr contra produção.",
                "Registra um pool de teste no app_data e mantém as chamadas externas atrás de um trait.",
            ),
            (
                "Verificar a string do corpo toda",
                "A ordem dos campos e os espaços partem o teste por uma mudança inofensiva.",
                "Desserializa o corpo e verifica os campos que importam.",
            ),
        ],
        "challenge": (
            "Porque fica o teste pendurado?",
            "Um teste chama test::call_service num serviço cujo handler consulta uma base de dados inalcançável. Porque não falha depressa?",
            "Não há tempo limite no equipamento de teste.",
            "Aponta o app_data para um pool de teste, e mantém um tempo limite para uma dependência pendurada falhar o teste em vez de o bloquear.",
        ),
        "key_points": [
            "O init_service constrói a app no mesmo processo.",
            "O TestRequest constrói um pedido sem socket.",
            "O call_service devolve a resposta.",
            "O read_body_json desserializa num tipo.",
            "O estado de teste espelha o estado de produção.",
        ],
        "questions": [
            ("O que faz test::init_service?", "Constrói a app dentro do processo do teste", ["Arranca um servidor TCP", "Corre as migrações", "Arranca um pool de trabalhadores"], "O serviço é conduzido diretamente pelo teste, o que mantém o teste rápido e isolado.", 0),
            ("Como se constrói um pedido num teste?", "test::TestRequest::get().uri(...).to_request()", ["http::Request::new(())", "TestRequest::new().send()", "Uma escrita crua num socket"], "O construtor define o método, o URI, os cabeçalhos e o corpo, e depois converte num Request.", 1),
            ("O que faz test::read_body_json?", "Junta o corpo e desserializa-o no tipo alvo", ["Analisa a string de query", "Lê os cabeçalhos", "Devolve o estado"], "Junta o fluxo e aplica o serde, e é por isso que a verificação é tipada.", 2),
            ("Porque se registra um pool de teste no app_data?", "Os handlers precisam da mesma forma de estado que em produção", ["Os testes não podem usar Data", "Acelera o router", "Desativa o logger"], "Um handler que extrai Data<Pool> precisa desse dado presente, senão o pedido falha antes da lógica.", 3),
            ("O que devolve o call_service?", "Um ServiceResponse com o estado e o corpo", ["Uma String", "Um Future que tem de ser lançado", "Um handle de trabalhador"], "A resposta é esperada e depois inspecionada para o estado e, se quiseres, para o corpo.", 1),
            ("Que verificação resiste à ordem dos campos?", "Desserializar o JSON e comparar campos", ["Comparar a string crua", "Comparar o comprimento do conteúdo", "Comparar a ordem dos cabeçalhos"], "Uma comparação tipada ignora a formatação e a ordem, por isso só falha numa mudança real.", 2),
            ("Porque evitar uma rede real nos testes?", "Torna a suite lenta e dependente de um ambiente", ["O Actix não pode usar a rede em testes", "O router exige HTTPS", "Os sockets não são permitidos"], "Os testes no mesmo processo são determinísticos e correm em qualquer lado, incluindo na CI sem serviços.", 3),
            ("O que deve verificar um teste de rota de criação?", "201, o cabeçalho Location e o corpo", ["Só o estado", "Só o corpo", "O registo de acesso"], "Os três juntos são aquilo de que um cliente depende.", 0),
        ],
    },
    {
        "title": "Trabalhadores, trabalho bloqueante e encerramento",
        "description": "Dimensiona o pool de trabalhadores, tira as chamadas bloqueantes dele e para o servidor com limpeza.",
        "reading": [
            "O HttpServer corre workers(n), um por núcleo por omissão, e cada trabalhador é um runtime de uma só thread que multiplexa as suas ligações. Uma chamada bloqueante nessa thread para todas as ligações que o trabalhador serve.",
            "O web::block envia uma closure para o pool bloqueante, que é o sítio para ficheiros e bibliotecas síncronas. O shutdown_timeout dá aos pedidos em curso um período de tolerância no SIGTERM.",
        ],
        "why": "O desempenho de um serviço Actix Web é decidido pelo que corre nas threads de trabalho. Uma chamada bloqueante transforma um servidor rápido num que empanca sob concorrência trivial.",
        "use_cases": [
            ("Trabalho pesado de CPU", "web::block para hashing ou processamento de imagens, mantendo o trabalhador responsivo."),
            ("Publicações progressivas", "Um tempo limite de encerramento deixa os pedidos em curso terminar."),
        ],
        "sections": [
            (
                "Trabalho bloqueante fora do trabalhador",
                "A closure corre no pool bloqueante; o handler espera pelo resultado.",
                '''async fn hash(body: web::Bytes) -> Result<String, actix_web::Error> {
    let digest = web::block(move || expensive_hash(&body))
        .await
        .map_err(actix_web::error::ErrorInternalServerError)?;
    Ok(digest)
}''',
                "O trabalhador continua a servir outros pedidos enquanto o hash corre",
            ),
            (
                "Um encerramento com tempo limite",
                "O servidor deixa de aceitar e espera até ao tempo limite.",
                '''HttpServer::new(app)
    .bind(("0.0.0.0", 8080))?
    .workers(4)
    .shutdown_timeout(30)
    .run()
    .await''',
                "SIGTERM -> ligações novas recusadas, pedidos em curso têm 30 segundos",
            ),
        ],
        "mistakes": [
            (
                "Usar std::fs dentro de um handler",
                "A thread de trabalho bloqueia no disco e as suas outras ligações esperam.",
                "Usa tokio::fs ou web::block para acesso síncrono a ficheiros.",
            ),
            (
                "Definir um número alto de trabalhadores numa máquina pequena",
                "A sobrecarga acrescenta trocas de contexto e memória sem débito.",
                "Começa com o valor por núcleo e afina com um teste de carga.",
            ),
        ],
        "challenge": (
            "Porque colapsa o débito com dez clientes?",
            "Um handler chama uma biblioteca síncrona que dorme 100 ms, e o servidor tem dois trabalhadores. O que acontece com dez pedidos concorrentes?",
            "Cada trabalhador fica preso no sono.",
            "Os pedidos fazem fila atrás de dois trabalhadores bloqueados; envolver a chamada em web::block mantém os trabalhadores livres.",
        ),
        "key_points": [
            "Um trabalhador por núcleo por omissão.",
            "Um trabalhador é de uma só thread e multiplexa ligações.",
            "O web::block passa trabalho bloqueante para um pool.",
            "O shutdown_timeout esvazia os pedidos em curso.",
            "Afina o número de trabalhadores com um teste de carga.",
        ],
        "questions": [
            ("Quantos trabalhadores arranca o HttpServer por omissão?", "Um por núcleo disponível", ["Exatamente um", "Um por ligação", "Um por rota"], "O padrão acompanha os núcleos, e o workers(n) sobrepõe-se para cargas com muita entrada e saída.", 0),
            ("O que acontece quando um handler bloqueia o seu trabalhador?", "Todas as ligações desse trabalhador esperam", ["Só esse pedido espera", "Arranca um trabalhador novo", "O pedido é repetido"], "O trabalhador é de uma só thread, por isso uma chamada bloqueante empanca todas as suas ligações.", 1),
            ("O que faz web::block?", "Corre uma closure no pool de threads bloqueantes", ["Lança um trabalhador novo", "Repete a closure", "Bloqueia quem chama"], "O handler espera pelo resultado enquanto o trabalhador continua a servir, que é a forma suportada de fazer trabalho síncrono.", 2),
            ("O que controla o shutdown_timeout?", "Quanto tempo os pedidos em curso podem terminar durante o encerramento", ["O tempo limite do pedido", "O tempo de inatividade da ligação", "O número de trabalhadores"], "Dá um período de tolerância no SIGTERM, por isso uma publicação não corta respostas.", 3),
            ("Que chamada é segura para ficheiros num handler?", "tokio::fs", ["std::fs::read_to_string", "Um ciclo bloqueante", "std::thread::sleep"], "A variante async cede ao runtime em vez de bloquear a thread de trabalho.", 1),
            ("Porque pode um número maior de trabalhadores ser mais lento?", "As trocas de contexto e a memória crescem sem mais paralelismo", ["Os trabalhadores partilham um lock por omissão", "O Actix limita o pool a quatro", "Cada trabalhador abre todas as portas"], "O desempenho vem dos núcleos; a sobrecarga acrescenta custo sem débito.", 2),
            ("O que devolve web::block?", "Um future que resolve no resultado da closure", ["O resultado diretamente", "Um handle de trabalhador", "Um join handle"], "A chamada é assíncrona, por isso o handler espera por ela e mapeia o erro.", 3),
            ("O que é um handler seguro a cancelamento no Actix?", "Um que não deixa trabalho a meio se o future for descartado", ["Um que nunca faz await", "Um que devolve sempre 200", "Um que usa um lock global"], "Um future descartado não pode deixar um lock tomado ou um ficheiro a meio de escrita.", 0),
        ],
    },
]
