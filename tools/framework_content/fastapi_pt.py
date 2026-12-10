"""Conteudo do track FastAPI em pt-PT.

Espelho de fastapi.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "As anotações de tipo tornam-se validação, serialização e documentação automática."

MODULES = [
    {
        "title": "Endpoints e Pydantic",
        "description": "Declara uma rota com uma assinatura tipada e deixa o Pydantic validar a entrada.",
        "reading": [
            "Uma rota FastAPI é uma função simples decorada com @app.get ou @app.post. Os parâmetros da assinatura são o contrato: caminho, query, corpo e cabeçalhos são todos inferidos a partir dos tipos.",
            "Os modelos Pydantic descrevem o corpo. O FastAPI valida o payload contra o modelo, converte os tipos e devolve 422 com os erros de campo quando algo não encaixa.",
        ],
        "why": "As assinaturas tipadas eliminam quase toda a análise manual: o framework lê a anotação e decide de onde vem cada valor, e o Pydantic rejeita payloads maus antes de o teu código correr.",
        "use_cases": [
            ("APIs JSON", "Um modelo por pedido e por resposta mantém o contrato explícito e documentado em /docs."),
            ("Entrada tipo formulário", "Parâmetros de query com valores por omissão cobrem filtros e paginação sem análise extra."),
        ],
        "sections": [
            (
                "Caminho, query e corpo numa só assinatura",
                "O FastAPI separa as origens pelo tipo: um modelo Pydantic é o corpo, os escalares são query ou caminho.",
                "@app.get(\"/items/{item_id}\")\ndef read_item(item_id: int, q: str | None = None):\n    return {\"item_id\": item_id, \"q\": q}",
                "GET /items/7?q=abc  ->  {\"item_id\": 7, \"q\": \"abc\"}",
            ),
            (
                "Validar o corpo",
                "O modelo é o esquema; os erros de validação voltam como 422 com o campo em falta.",
                "class Item(BaseModel):\n    name: str\n    price: float = Field(gt=0)\n\n@app.post(\"/items\")\ndef create(item: Item):\n    return item",
                "POST {\"name\": \"x\", \"price\": -1}  ->  422 price: Input should be greater than 0",
            ),
        ],
        "mistakes": [
            (
                "Analisar o corpo à mão com request.json()",
                "O modelo já valida e converte; a análise manual perde o relatório 422 e a documentação.",
                "Declara um parâmetro com um modelo Pydantic e lê os seus campos.",
            ),
            (
                "Usar um valor mutável por omissão num parâmetro de query",
                "Uma lista por omissão é partilhada entre pedidos e deixa escapar estado.",
                "Usa None por omissão (ou Query(default_factory=list)) e constrói a lista dentro da função.",
            ),
        ],
        "challenge": (
            "De onde vem o item_id?",
            "Em @app.get(\"/items/{item_id}\") com def read(item_id: int, limit: int = 10), que valor é caminho e que valor é query?",
            "O modelo do caminho dá nome ao parâmetro de caminho; os restantes são parâmetros de query.",
            "item_id é o parâmetro de caminho; limit é um parâmetro de query com valor por omissão 10.",
        ),
        "key_points": [
            "A assinatura é o contrato do pedido.",
            "Os modelos Pydantic validam e convertem o corpo.",
            "Entrada inválida devolve 422 com os erros de campo.",
            "O Field() acrescenta restrições como gt e max_length.",
            "Os mesmos tipos geram o esquema em /docs.",
        ],
        "questions": [
            ("Como sabe o FastAPI que um parâmetro é o corpo do pedido?", "O tipo dele é um modelo Pydantic", ["É o primeiro parâmetro", "O nome dele é body", "Tem um valor por omissão"], "As anotações de modelo são tratadas como o corpo; os escalares no modelo do caminho são parâmetros de caminho e os restantes são parâmetros de query.", 0),
            ("Que código de estado devolve um erro de validação por omissão?", "422 Unprocessable Entity", ["400 Bad Request", "404 Not Found", "500 Internal Server Error"], "O FastAPI mapeia RequestValidationError para 422 e inclui a lista de erros de campo no corpo da resposta.", 1),
            ("O que faz Field(gt=0) no price?", "Rejeita valores que não sejam maiores do que zero", ["Arredonda o valor", "Torna o campo opcional", "Guarda-o como texto"], "As restrições do Field são impostas pelo Pydantic antes de o handler correr, por isso a função só vê valores válidos.", 2),
            ("Que decorador declara uma rota GET?", "@app.get(\"/path\")", ["@app.route(\"/path\")", "@app.get_route(\"/path\")", "@route.get(\"/path\")"], "O FastAPI usa decoradores com o nome do método: get, post, put, patch e delete.", 3),
            ("Um parâmetro chamado q sem tipo de modelo é o quê?", "Um parâmetro de query", ["O corpo", "Um parâmetro de caminho", "Um cabeçalho"], "O FastAPI trata parâmetros escalares sem anotação de modelo como parâmetros de query e usa o valor por omissão quando faltam.", 1),
            ("O que acontece quando o corpo não é JSON válido?", "O FastAPI devolve 422 com um erro de análise", ["O handler recebe uma string vazia", "O servidor cai", "O FastAPI repete o pedido"], "O analisador do corpo falha antes da validação e o erro é reportado pelo mesmo caminho 422.", 2),
            ("Como serves um modelo de resposta diferente do modelo de entrada?", "Anotas o tipo de retorno ou usas response_model", ["Devolves um dicionário com chaves extra", "Usas uma segunda rota", "Defines uma flag global"], "O response_model (ou a anotação de retorno) filtra e valida o que sai do endpoint, o que também molda a documentação.", 3),
            ("Porque é um modelo Pydantic melhor do que um dict para o corpo?", "Valida, converte e documenta os campos", ["É mais rápido a serializar em qualquer tamanho", "Evita o JSON por completo", "Salta o caminho 422"], "O modelo é a fonte única para validação, conversão de tipos e o esquema OpenAPI gerado.", 0),
        ],
    },
    {
        "title": "Dependências, routers e async",
        "description": "Partilha lógica com Depends, divide a app com APIRouter e escolhe handlers sync ou async.",
        "reading": [
            "O Depends declara um chamável que corre antes do handler. O resultado pode ser uma sessão de base de dados, o utilizador atual ou um objeto de configuração, e compõe-se com outras dependências.",
            "O APIRouter agrupa rotas com um prefixo e etiquetas; o include_router liga o grupo à app. As substituições nos testes trocam uma dependência sem tocar no código.",
        ],
        "why": "As dependências são a resposta do FastAPI à sopa de middleware e às globais: cada rota diz do que precisa, e os testes podem trocar o fornecedor por um falso sem alterar o resto do mundo.",
        "use_cases": [
            ("Sessão de base de dados por pedido", "Uma dependência abre a sessão e fecha-a depois da resposta."),
            ("Rotas autenticadas", "Uma dependência descodifica o token e devolve o utilizador atual; as rotas só a pedem."),
        ],
        "sections": [
            (
                "Uma cadeia de dependências",
                "As dependências podem depender de outras dependências; o FastAPI guarda uma instância por pedido.",
                "def get_db():\n    db = Session()\n    try:\n        yield db\n    finally:\n        db.close()\n\n@app.get(\"/items\")\ndef list_items(db: Session = Depends(get_db)):\n    return db.query(Item).all()",
                "Uma sessão criada e fechada por pedido",
            ),
            (
                "Router com prefixo",
                "O prefixo e as etiquetas ficam num só sítio; a app só inclui o router.",
                "router = APIRouter(prefix=\"/items\", tags=[\"items\"])\n\n@router.get(\"\")\ndef list_items(): ...\n\napp.include_router(router)",
                "GET /items e a documentação agrupada na etiqueta items",
            ),
        ],
        "mistakes": [
            (
                "Chamar a dependência em vez de a declarar",
                "db: Session = get_db() corre uma vez na importação e partilha a sessão entre pedidos.",
                "Usa Depends(get_db) para o FastAPI a chamar em cada pedido.",
            ),
            (
                "Trabalho bloqueante dentro de um handler async",
                "Uma chamada bloqueante congela o ciclo de eventos e todos os pedidos concorrentes esperam.",
                "Usa um handler def sync para bibliotecas bloqueantes, ou corre a chamada num pool de threads.",
            ),
        ],
        "challenge": (
            "Por pedido ou por importação?",
            "O get_settings() lê variáveis de ambiente. As rotas devem chamá-lo diretamente ou através de Depends, e porquê?",
            "Pensa nos testes que mudam o ambiente.",
            "Através de Depends: uma chamada por pedido que pode ser guardada e substituída nos testes com dependency_overrides.",
        ),
        "key_points": [
            "O Depends corre antes do handler e pode ceder um recurso.",
            "As dependências compõem-se e são guardadas por pedido.",
            "O APIRouter agrupa rotas com um prefixo e etiquetas.",
            "Os handlers async não podem bloquear o ciclo de eventos.",
            "O dependency_overrides é a porta para os testes.",
        ],
        "questions": [
            ("O que faz Depends(get_db)?", "Corre o get_db e injeta o resultado antes do handler", ["Importa o módulo no arranque", "Corre o get_db uma vez na importação", "Salta o handler"], "O Depends é avaliado em cada pedido, e uma dependência geradora corre o seu bloco finally depois da resposta.", 0),
            ("Como partilhas rotas sob o prefixo /items?", "Crias um APIRouter com prefix=\"/items\" e incluis-lo", ["Renomeias todas as funções", "Defines uma string PREFIX global", "Usas um middleware"], "O APIRouter mantém os caminhos relativos e a app inclui o router uma vez com o prefixo e as etiquetas.", 1),
            ("Porque deve um handler async evitar chamadas bloqueantes?", "Congelam o ciclo de eventos e atrasam todos os pedidos concorrentes", ["Dão um erro de sintaxe", "São ignoradas pelo FastAPI", "Devolvem sempre 500"], "O async def corre no ciclo de eventos; uma chamada bloqueante pára todas as outras corrotinas até retornar.", 2),
            ("Como substituem os testes uma dependência?", "app.dependency_overrides[get_db] = fake", ["Editar o código temporariamente", "Definir uma variável de ambiente", "Apagar a rota"], "O dependency_overrides é verificado antes do chamável real, por isso o falso é usado sem tocar no código de produção.", 3),
            ("O que faz uma dependência que usa yield depois da resposta?", "Corre o código depois do yield, como fechar a sessão", ["Nada - o gerador é descartado", "Corre o handler outra vez", "Lança StopIteration para o cliente"], "O FastAPI retoma o gerador depois do pedido, que é o local documentado para a limpeza.", 1),
            ("Que tipo de parâmetro recebe o utilizador atual de uma dependência?", "O tipo de retorno da função de dependência", ["Uma string chamada user", "Um cabeçalho chamado Current-User", "Uma global do módulo"], "O handler declara o parâmetro e o Depends nomeia o chamável; o tipo é o que esse chamável devolver.", 2),
            ("Qual é a diferença entre handlers sync e async no FastAPI?", "Os sync correm num pool de threads; os async correm no ciclo de eventos", ["Os sync não são suportados", "Os async são sempre mais rápidos", "Os sync não podem usar dependências"], "O FastAPI passa os def sync para um pool de threads, por isso as bibliotecas bloqueantes são seguras; os async def têm de ceder ao ciclo.", 3),
            ("Onde deve um router ser incluído?", "Uma vez, na fábrica da app ou no módulo que constrói a app", ["Em cada função de rota", "Na dependência", "Só no teste"], "O include_router regista as rotas uma vez; incluí-lo duas vezes duplica os caminhos.", 0),
        ],
    },
    {
        "title": "Erros e códigos de estado",
        "description": "Responde com o estado certo, lança HTTPException e evita expor detalhes internos.",
        "reading": [
            "Uma API REST comunica por códigos de estado: 200 para um resultado, 201 para uma criação, 204 para sem conteúdo, 404 quando o recurso falta e 409 para um conflito.",
            "A HTTPException leva um código de estado e um detalhe; o FastAPI serializa-a como JSON. As exceções não tratadas passam a 500 e não devem mostrar rastros de pilha aos clientes.",
        ],
        "why": "Os clientes decidem pelos códigos de estado, não por ler mensagens em inglês. Um código errado transforma um problema repetível num problema permanente, por isso o mapeamento faz parte do contrato.",
        "use_cases": [
            ("Endpoints de criação", "201 com um cabeçalho Location diz ao cliente onde vive o novo recurso."),
            ("Validação de regras de negócio", "409 para um email repetido é mais claro do que um 400 genérico."),
        ],
        "sections": [
            (
                "Lançar um não encontrado",
                "A HTTPException para o handler e devolve o detalhe em JSON com o código escolhido.",
                "@app.get(\"/items/{item_id}\")\ndef read(item_id: int):\n    item = repo.get(item_id)\n    if item is None:\n        raise HTTPException(status_code=404, detail=\"Item not found\")\n    return item",
                "HTTP/1.1 404 Not Found\n{\"detail\": \"Item not found\"}",
            ),
            (
                "Escolher o código de criação",
                "O status_code no decorador define o código de sucesso; o corpo continua a ser o modelo de resposta.",
                "@app.post(\"/items\", status_code=201)\ndef create(item: Item):\n    return repo.add(item)",
                "HTTP/1.1 201 Created\n{\"name\": \"x\", \"price\": 3.0, ...}",
            ),
        ],
        "mistakes": [
            (
                "Devolver 200 com uma mensagem de erro",
                "Clientes e proxies tratam-no como sucesso; as repetições e a cache correm mal.",
                "Usa o código de estado que corresponde ao resultado e guarda o detalhe para a mensagem.",
            ),
            (
                "Expor o texto da exceção nas respostas 500",
                "Caminhos internos, SQL e segredos podem escapar para quem chama.",
                "Regista a exceção no servidor e devolve um detalhe genérico.",
            ),
        ],
        "challenge": (
            "Que código para um email repetido?",
            "POST /users com um email que já existe: 400, 409 ou 422?",
            "O payload está bem formado; o conflito é com o estado atual.",
            "409 Conflict - o 422 serve para validação de esquema e o 400 é genérico demais para um conflito de estado.",
        ),
        "key_points": [
            "Os códigos de estado fazem parte do contrato da API.",
            "A HTTPException define o código e o detalhe em JSON.",
            "201 para criação, 204 para sem corpo, 404 para ausente.",
            "O 409 exprime um conflito com o estado atual.",
            "Nunca devolvas rastros de pilha aos clientes.",
        ],
        "questions": [
            ("Que código significa que o recurso foi criado?", "201 Created", ["200 OK", "204 No Content", "202 Accepted"], "O 201 sinaliza criação e a resposta leva normalmente um cabeçalho Location.", 0),
            ("O que produz HTTPException(404, detail=...)?", "Uma resposta JSON com o código 404 e o detalhe", ["Uma página de erro 500", "Uma resposta vazia", "Um redirecionamento para a documentação"], "O FastAPI apanha a HTTPException e serializa o detalhe como JSON com o código de estado dado.", 1),
            ("Quando é o 204 a resposta certa?", "Quando a operação teve sucesso e não há corpo para devolver", ["Quando o recurso falta", "Quando a entrada é inválida", "Quando o servidor está ocupado"], "O 204 significa explicitamente sucesso sem conteúdo, comum em DELETE.", 2),
            ("Um email repetido em POST /users exprime-se melhor com que código?", "409 Conflict", ["400 Bad Request", "422 Unprocessable Entity", "500 Internal Server Error"], "O pedido é válido; entra em conflito com o estado existente, que é exatamente para o que serve o 409.", 3),
            ("Em que estado se torna uma exceção não tratada?", "500 Internal Server Error", ["400 Bad Request", "404 Not Found", "503 Service Unavailable"], "Os erros não tratados são 500; o cliente deve receber um detalhe genérico enquanto o registo guarda o rasto.", 1),
            ("Que código serve a um cliente que envia um corpo JSON mal formado?", "422 Unprocessable Entity", ["201 Created", "301 Moved Permanently", "409 Conflict"], "O corpo falha a validação ou a análise, que o FastAPI reporta como 422 com os erros de campo.", 2),
            ("Porque evitar devolver 200 com {\"error\": ...}?", "Proxies e clientes tratam-no como sucesso e podem guardar ou repetir mal", ["O JSON não pode ter uma chave de erro", "O FastAPI recusa-o no arranque", "Parte sempre a documentação"], "Os códigos de estado guiam repetições, cache e monitorização; esconder um erro num 200 estraga os três.", 3),
            ("O que significa 404 numa API REST?", "O recurso endereçado não existe", ["O cliente não está autenticado", "O método não é permitido", "O corpo do pedido é inválido"], "O 404 é sobre o recurso alvo; o 401 e o 403 cobrem identidade e permissão, o 405 o método.", 0),
        ],
    },
    {
        "title": "Testes e arranque",
        "description": "Testa endpoints com TestClient, substitui dependências e corre o arranque em segurança.",
        "reading": [
            "O TestClient corre a app ASGI no mesmo processo: os pedidos passam pelo mesmo encaminhamento, validação e respostas sem abrir uma porta.",
            "O lifespan (ou os eventos de arranque) é onde os pools e os clientes são criados e libertados. Os testes podem entrar no cliente como gestor de contexto para correr esse ciclo.",
        ],
        "why": "Uma API sem testes é um contrato que ninguém verifica. O TestClient torna a pilha real testável, por isso o 422, o 404 e o 201 são verificados em conjunto.",
        "use_cases": [
            ("Testes de regressão", "Cada erro passa a ser um pedido mais uma verificação do estado e do corpo."),
            ("Testes de contrato", "Os mesmos testes correm na CI e documentam o comportamento esperado."),
        ],
        "sections": [
            (
                "Um pedido num teste",
                "O cliente chama a app diretamente; não é preciso um processo servidor.",
                "from fastapi.testclient import TestClient\n\nclient = TestClient(app)\n\ndef test_create_item():\n    r = client.post(\"/items\", json={\"name\": \"x\", \"price\": 3})\n    assert r.status_code == 201",
                "1 passed",
            ),
            (
                "Substituir uma dependência",
                "A substituição devolve um repositório falso, por isso o teste não toca na base de dados.",
                "app.dependency_overrides[get_db] = lambda: FakeDb()\nclient = TestClient(app)",
                "Os pedidos vão ao FakeDb; a substituição é limpa no teardown",
            ),
        ],
        "mistakes": [
            (
                "Testar contra um serviço externo real",
                "A suite fica lenta e instável e falha quando a rede falha.",
                "Substitui a dependência por um falso e guarda a chamada real para um teste de integração separado.",
            ),
            (
                "Ignorar o lifespan nos testes",
                "Os pools criados no arranque faltam, por isso o primeiro pedido falha.",
                "Usa `with TestClient(app) as client:` para correr o arranque e o encerramento.",
            ),
        ],
        "challenge": (
            "Como testas o 422?",
            "Escreve o pedido que prova que um preço negativo é rejeitado e o estado é 422.",
            "Envia um payload que viole a restrição do Field.",
            "client.post(\"/items\", json={\"name\": \"x\", \"price\": -1}).status_code == 422",
        ),
        "key_points": [
            "O TestClient exercita a pilha ASGI real no mesmo processo.",
            "O dependency_overrides troca fornecedores nos testes.",
            "O cliente como gestor de contexto corre o lifespan.",
            "Verifica o código de estado e o corpo, não só o 200.",
            "Mantém os testes de integração separados dos unitários.",
        ],
        "questions": [
            ("O que evita o TestClient abrir?", "Uma porta de rede real", ["O interpretador Python", "O motor de templates", "O controlador da base de dados"], "O TestClient fala com a app ASGI no mesmo processo, por isso não precisa de processo servidor nem de socket.", 0),
            ("Como se substitui uma dependência num teste?", "app.dependency_overrides[dep] = fake", ["Editar o handler", "Definir uma variável de ambiente", "Apagar a rota"], "A tabela de substituições é consultada antes da dependência real, e os testes devem limpá-la depois.", 1),
            ("Porque usar `with TestClient(app)` num teste?", "Para o arranque e o encerramento do lifespan correrem", ["Para ativar HTTPS", "Para saltar a validação", "Para correr o servidor noutro processo"], "Entrar no contexto dispara o arranque e sair dispara o encerramento, que é onde os pools são criados e fechados.", 2),
            ("O que deve um teste de criação verificar primeiro?", "O código de estado 201", ["O comprimento da resposta", "A ausência de cabeçalhos", "O tempo de atividade do servidor"], "O estado é o contrato; as verificações do corpo vêm depois.", 3),
            ("Como forças um 422 num teste?", "Envias um corpo que viole a restrição do modelo", ["Chamas a rota duas vezes", "Envias um cabeçalho vazio", "Reinicias o cliente"], "Restrições como Field(gt=0) falham a validação e produzem a resposta 422.", 1),
            ("Porque manter os testes de integração separados?", "São mais lentos e dependem de serviços reais", ["Não podem usar pytest", "Partem o FastAPI", "Nunca falham"], "Os testes unitários com falsos ficam rápidos; os de integração provam a ligação real num ambiente controlado.", 2),
            ("O que devolve o TestClient em client.get(...)?", "Uma Response com status_code e json()", ["Um socket cru", "Um dicionário", "Um processo servidor"], "A resposta imita o httpx: status_code, headers, text e json().", 3),
            ("Qual é um bom primeiro teste de regressão para um erro?", "O pedido exato que o reproduziu, a verificar a resposta corrigida", ["Um teste de uma rota sem relação", "Uma captura de ecrã", "Uma lista manual"], "Guardar a reprodução impede o erro de voltar e documenta o comportamento esperado.", 0),
        ],
    },
    {
        "title": "Tarefas em segundo plano e streaming",
        "description": "Responde depressa e termina o trabalho lento depois, ou envia uma resposta grande em fluxo.",
        "reading": [
            "O BackgroundTasks corre um chamável depois de a resposta ser enviada. Serve para trabalho de melhor esforço, como enviar um email, não para trabalho que tem de ser repetido com garantia.",
            "O StreamingResponse envia pedaços à medida que são produzidos; é a ferramenta certa para registos, ficheiros grandes e eventos enviados pelo servidor. Um gerador lento mantém a ligação aberta.",
        ],
        "why": "Manter um pedido aberto por um efeito secundário lento ocupa trabalhadores e esconde falhas. Saber o que pertence à resposta, a uma tarefa em segundo plano ou a uma fila é o que mantém uma API responsiva.",
        "use_cases": [
            ("Email de boas-vindas", "O endpoint devolve 202 e o email é enviado depois da resposta."),
            ("Exportações grandes", "Um StreamingResponse escreve linhas à medida que são geradas em vez de guardar o ficheiro todo."),
        ],
        "sections": [
            (
                "Uma tarefa em segundo plano",
                "A tarefa corre depois da resposta; o cliente não espera por ela.",
                "from fastapi import BackgroundTasks\n\n@app.post(\"/signup\", status_code=202)\ndef signup(email: str, tasks: BackgroundTasks):\n    tasks.add_task(send_welcome, email)\n    return {\"queued\": True}",
                "HTTP/1.1 202 Accepted\n{\"queued\": true}  (email enviado depois da resposta)",
            ),
            (
                "Enviar uma resposta em fluxo",
                "O gerador cede pedaços; o cliente começa a receber antes do fim.",
                "from fastapi.responses import StreamingResponse\n\ndef rows():\n    for row in query():\n        yield f\"{row}\\n\"\n\n@app.get(\"/export\")\ndef export():\n    return StreamingResponse(rows(), media_type=\"text/plain\")",
                "HTTP/1.1 200 OK\nContent-Type: text/plain (os pedaços chegam aos poucos)",
            ),
        ],
        "mistakes": [
            (
                "Usar BackgroundTasks para trabalho crítico",
                "Se o processo morre, a tarefa perde-se; não há repetição nem persistência.",
                "Usa uma fila a sério (Celery, RQ, uma fila na nuvem) para trabalho que tem de acontecer.",
            ),
            (
                "Enviar em fluxo a partir de um gerador bloqueante",
                "Bloqueia o ciclo de eventos entre pedaços e atrasa os outros pedidos.",
                "Usa um gerador async ou corre a fonte bloqueante numa thread.",
            ),
        ],
        "challenge": (
            "Qual deles precisa de uma fila?",
            "Um email de boas-vindas e uma fatura que tem de ser emitida exatamente uma vez: qual pode ser uma tarefa em segundo plano?",
            "Um deles tem de sobreviver a uma falha.",
            "O email pode ser de melhor esforço; a fatura precisa de uma fila durável com repetições.",
        ),
        "key_points": [
            "O BackgroundTasks corre depois de a resposta ser enviada.",
            "É de melhor esforço, não durável.",
            "O StreamingResponse cede pedaços ao cliente.",
            "Os geradores async mantêm o ciclo de eventos livre.",
            "Trabalho crítico pertence a uma fila a sério.",
        ],
        "questions": [
            ("Quando corre uma tarefa do BackgroundTasks?", "Depois de a resposta ser enviada", ["Antes do handler", "Na importação", "Só em caso de erro"], "O FastAPI agenda a tarefa depois de enviar a resposta, por isso o cliente não espera por ela.", 0),
            ("Para que não serve o BackgroundTasks?", "Para trabalho que tem de sobreviver a uma falha ou ser repetido", ["Enviar um email de boas-vindas", "Escrever uma linha de registo", "Aquecer uma cache"], "Não há persistência nem repetição: um processo morto perde a tarefa, por isso o trabalho crítico precisa de uma fila.", 1),
            ("De que precisa o StreamingResponse?", "De um iterador ou iterador async de pedaços", ["De uma string completa", "De um caminho de ficheiro", "De um modelo JSON"], "A resposta percorre a fonte e escreve cada pedaço, e é isso que torna a transferência incremental.", 2),
            ("Porque é um gerador bloqueante um problema no streaming?", "Bloqueia o ciclo de eventos entre pedaços", ["Comprime a saída", "Fecha a ligação", "Envia os pedaços duas vezes"], "O ciclo não pode servir outros pedidos enquanto o gerador bloqueia; usa async ou passa o trabalho para fora.", 3),
            ("Que código de estado serve a uma tarefa em segundo plano aceite?", "202 Accepted", ["201 Created", "204 No Content", "304 Not Modified"], "O 202 diz que o pedido foi aceite para processamento, o que encaixa numa tarefa em fila.", 1),
            ("O que acontece às tarefas em segundo plano se o trabalhador reiniciar?", "As tarefas por terminar perdem-se", ["Retomam automaticamente", "São repetidas uma vez", "Passam para a base de dados"], "O BackgroundTasks vive só na memória; a durabilidade exige uma fila externa.", 2),
            ("Que tipo de media serve eventos enviados pelo servidor?", "text/event-stream", ["application/json", "text/html", "multipart/form-data"], "O SSE usa text/event-stream e mantém a ligação aberta enquanto os eventos são empurrados.", 3),
            ("Quando deve um endpoint devolver 202 em vez de 200?", "Quando o trabalho continua depois da resposta", ["Quando o recurso foi criado", "Quando o corpo está vazio", "Quando o cliente não está autenticado"], "O 202 comunica que o processamento ainda está em curso, o que encaixa no trabalho em segundo plano.", 0),
        ],
    },
]
