"""Conteudo do track Flask em pt-PT.

Espelho de flask.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "O pequeno framework web de Python: rotas, templates e sessões sem magia."

MODULES = [
    {
        "title": "Rotas e views",
        "description": "Regista uma regra de URL, lê o pedido e responde com o estado certo.",
        "reading": [
            "Uma app Flask é um chamável WSGI construído a partir de decoradores. O @app.route liga uma regra de URL a uma função view, e o valor que a função devolve passa a ser o corpo da resposta.",
            "O pedido é um proxy local ao contexto: dentro de uma view, request.args, request.form e request.get_json() descrevem o que chegou, enquanto o url_for constrói URLs a partir de nomes de endpoint em vez de caminhos fixos.",
        ],
        "why": "O encaminhamento é a porta de entrada de qualquer app web: acerta na regra, no método e no estado e o resto do código tem uma forma previsível para crescer.",
        "use_cases": [
            ("Endpoints JSON", "Uma view que devolve um dict é serializada para JSON, o que basta para uma API pequena."),
            ("Páginas renderizadas no servidor", "Uma view junta dados e entrega-os a um template, que escreve o HTML."),
        ],
        "sections": [
            (
                "Uma regra com parâmetro de caminho",
                "Os parênteses angulares capturam o segmento e passam-no como argumento nomeado da view.",
                "@app.get(\"/items/<int:item_id>\")\ndef read_item(item_id):\n    item = repo.get(item_id)\n    if item is None:\n        abort(404)\n    return {\"id\": item.id, \"name\": item.name}",
                "GET /items/7  ->  200 {\"id\": 7, \"name\": \"x\"}\nGET /items/99 ->  404",
            ),
            (
                "Parâmetros de query e url_for",
                "Os valores depois do ponto de interrogação vivem em request.args; o url_for mantém as ligações certas quando a regra muda.",
                "@app.get(\"/items\")\ndef list_items():\n    page = request.args.get(\"page\", 1, type=int)\n    return {\"page\": page, \"next\": url_for(\"list_items\", page=page + 1)}",
                "GET /items?page=2  ->  {\"page\": 2, \"next\": \"/items?page=3\"}",
            ),
        ],
        "mistakes": [
            (
                "Devolver um dict simples e esperar negociação de JSON",
                "O Flask serializa um dict para JSON só porque o trata como resposta JSON, o que surpreende clientes que pedem HTML.",
                "Devolve jsonify(...) para uma API e render_template(...) para uma página, para a intenção ser explícita.",
            ),
            (
                "Fixar caminhos nos redirecionamentos e nos templates",
                "A ligação parte no dia em que a regra muda ou a app é montada sob um prefixo.",
                "Constrói cada URL com url_for, que lê a regra do mapa.",
            ),
        ],
        "challenge": (
            "404 ou 405?",
            "Existe uma regra para /items mas só como @app.post. O que devolve GET /items, e porquê?",
            "A URL coincide; o método não.",
            "405 Method Not Allowed, porque o Werkzeug encontrou a regra e recusou o método, e ainda envia um cabeçalho Allow.",
        ),
        "key_points": [
            "Uma view devolve o corpo, ou um tuplo corpo/estado/cabeçalhos.",
            "Os segmentos de caminho passam a argumentos da view pela regra.",
            "request.args, request.form e get_json() leem as três fontes de entrada.",
            "O url_for constrói URLs a partir de nomes de endpoint.",
            "O abort() para a view com o erro HTTP correspondente.",
        ],
        "questions": [
            ("O que passa a ser o corpo da resposta HTTP quando uma view devolve um dict?", "Um corpo JSON produzido pelo tratamento de JSON do Flask", ["Um template renderizado", "Nada, o dict é descartado", "Uma tabela HTML das chaves"], "O Flask converte um dict devolvido numa resposta JSON, e é por isso que APIs pequenas não precisam de serializador próprio.", 0),
            ("Como lês o parâmetro de query page com valor por omissão 1?", "request.args.get(\"page\", 1)", ["request.form[\"page\"]", "request.query.get(\"page\")", "request.params[\"page\"]"], "As strings de query estão em request.args, e o get() aceita um valor por omissão e um conversor de tipo opcional.", 1),
            ("O que restringe @app.get(\"/items\")?", "A regra só responde a pedidos GET", ["A rota só devolve JSON", "A rota é só de leitura na base de dados", "A rota salta a autenticação"], "Os decoradores por método registam a regra com esse método, por isso os outros métodos recebem 405.", 2),
            ("Porque preferir url_for(\"list_items\") a \"/items\"?", "A URL acompanha a regra se ela mudar", ["É mais curto de escrever", "Escapa o HTML", "Acrescenta um cabeçalho de cache"], "O url_for resolve o endpoint pelo mapa de URLs, por isso uma regra renomeada ou um prefixo de montagem não partem as ligações.", 3),
            ("O que faz abort(404) dentro de uma view?", "Para a view e devolve uma resposta 404", ["Devolve None ao cliente", "Redireciona para a página inicial", "Regista o pedido e continua"], "O abort lança uma HTTPException que o Flask transforma na resposta de erro correspondente, saltando o resto da view.", 1),
            ("Que objeto dá acesso ao pedido recebido dentro de uma view?", "O proxy request do pedido atual", ["Um dict global partilhado por todos os pedidos", "O objeto app.config", "O objeto response"], "O request está ligado ao contexto do pedido atual, por isso só é válido enquanto um pedido está a ser tratado.", 2),
            ("O que garante o conversor <int:item_id>?", "O segmento tem de ser um inteiro ou a regra não coincide", ["A view recebe uma string", "O valor é verificado na base de dados", "A rota aceita qualquer texto"], "Os conversores validam e convertem o segmento, por isso um valor não numérico simplesmente não coincide com a regra.", 3),
            ("Porque devolve GET numa regra só POST um 405 em vez de 404?", "O caminho existe, mas não para esse método", ["O Flask guarda o erro em cache", "A regra tem um erro de escrita", "O cliente não enviou corpo"], "O Werkzeug distingue um caminho desconhecido (404) de um caminho conhecido com método errado (405) e anuncia os métodos permitidos.", 0),
        ],
    },
    {
        "title": "Templates e Jinja",
        "description": "Renderiza HTML com herança, escape automático e os filtros que mantêm a marcação segura.",
        "reading": [
            "O render_template carrega um ficheiro da pasta templates e avalia o Jinja com o contexto que passas. O Jinja não é Python disfarçado: tem expressões, filtros e blocos, e nenhuma instrução além do controlo de fluxo.",
            "O escape automático está ligado nos templates .html, por isso as variáveis são escapadas em HTML a menos que sejam marcadas como seguras. A herança com extends e block mantém o layout num ficheiro e o conteúdo da página noutro.",
        ],
        "why": "A maioria das apps Flask ainda renderiza HTML. Perceber o escape e a herança é o que separa um template seguro e fácil de manter de um que deixa escapar marcação do utilizador ou repete o layout em cada ficheiro.",
        "use_cases": [
            ("Layout partilhado", "O base.html tem a navegação e cada página preenche o bloco de conteúdo."),
            ("Formatar valores", "Os filtros transformam datas, dinheiro e listas em texto legível sem um módulo auxiliar."),
        ],
        "sections": [
            (
                "Herança em dois ficheiros",
                "O filho declara que blocos preenche; o resto vem do pai.",
                "<!-- base.html -->\n<html><body>\n{% block content %}{% endblock %}\n</body></html>\n\n<!-- items.html -->\n{% extends \"base.html\" %}\n{% block content %}\n<ul>{% for item in items %}<li>{{ item.name }}</li>{% endfor %}</ul>\n{% endblock %}",
                "O items.html renderiza o layout base com a lista dentro de content",
            ),
            (
                "Escape e filtros",
                "Uma variável é escapada; o filtro safe abre exceção e só deve ser usado em HTML de confiança.",
                "{{ user_comment }}          {# escapado #}\n{{ user_comment|safe }}     {# HTML cru, perigoso #}\n{{ total|round(2) }}        {# 12.35 #}",
                "&lt;b&gt;hi&lt;/b&gt;  vs  <b>hi</b>",
            ),
        ],
        "mistakes": [
            (
                "Desligar o escape automático por conveniência",
                "Qualquer valor controlado pelo utilizador passa a ser script, o que é um XSS guardado à espera de acontecer.",
                "Mantém o escape automático ligado e passa HTML já construído por Markup só depois de o limpar.",
            ),
            (
                "Fazer consultas dentro do template",
                "Os templates ficam mais difíceis de testar e uma consulta lenta esconde-se na camada de apresentação.",
                "Prepara os dados na view e passa uma estrutura simples ao render_template.",
            ),
        ],
        "challenge": (
            "Que valor é escapado?",
            "Uma view passa comment='<b>hi</b>' e o template usa {{ comment }}. Que HTML chega ao browser?",
            "O escape automático está ligado para .html por omissão.",
            "&lt;b&gt;hi&lt;/b&gt; - as etiquetas aparecem como texto, não são interpretadas.",
        ),
        "key_points": [
            "O render_template carrega ficheiros da pasta templates.",
            "extends e block partilham o layout entre páginas.",
            "O escape automático está ligado nos templates .html.",
            "O |safe contorna o escape e precisa de entrada de confiança.",
            "Os filtros formatam valores sem código Python extra.",
        ],
        "questions": [
            ("Onde procura o render_template ficheiros por omissão?", "Na pasta templates junto do pacote da app", ["Na pasta static", "No diretório de trabalho atual", "Na pasta instance"], "O Flask configura o carregador do Jinja com uma pasta templates ao lado do módulo da app, e o carregador pode ser mudado.", 0),
            ("O que faz {% extends \"base.html\" %}?", "Faz o template atual preencher os blocos do base.html", ["Copia o base.html para a página", "Importa uma macro", "Inclui um parcial nesse ponto"], "O extends monta a herança: o pai renderiza e o filho só fornece os blocos que substitui.", 1),
            ("O que acontece a uma variável com <b>hi</b> num template HTML?", "É impressa como texto escapado", ["Fica a negrito", "É removida", "Dá um erro de template"], "O Jinja escapa o valor porque o escape automático está ligado, por isso as etiquetas aparecem como texto visível.", 2),
            ("Quando é aceitável o filtro safe?", "Só em HTML que geraste ou limpaste tu", ["Em qualquer comentário de utilizador", "Em todas as variáveis para renderizar mais depressa", "Nunca, porque não existe"], "O safe marca um valor como marcação de confiança; usá-lo em entrada do utilizador transforma o template num vetor de XSS.", 3),
            ("Como percorre um template uma lista?", "{% for item in items %} ... {% endfor %}", ["{{ for item in items }}", "{% loop items %}", "{% each items as item %}"], "O controlo de fluxo no Jinja usa blocos de instrução com sinais de percentagem, enquanto as chavetas duplas só mostram valores.", 1),
            ("Porque manter as consultas fora dos templates?", "Os templates só devem formatar dados que a view preparou", ["O Jinja não pode chamar funções Python", "As consultas são mais lentas em HTML", "O Flask proíbe-o no arranque"], "Um template que vai buscar dados não é testável e esconde a latência; a view é dona do carregamento.", 2),
            ("O que guarda normalmente a pasta static?", "CSS, JavaScript e imagens referidas pelas páginas", ["Templates", "Migrações da base de dados", "Módulos Python"], "Os ficheiros estáticos são servidos em /static, e o url_for('static', filename=...) constrói as suas URLs.", 3),
            ("Que filtro mostra um número com duas casas decimais?", "{{ total|round(2) }}", ["{{ total|int(2) }}", "{{ total|float }}", "{{ total|format(2) }}"], "O round recebe o número de casas decimais, e muitos outros filtros como length e join funcionam da mesma forma.", 0),
        ],
    },
    {
        "title": "Sessões, configuração e erros",
        "description": "Guarda estado por utilizador, carrega configuração por ambiente e responde a falhas com limpeza.",
        "reading": [
            "A sessão do Flask é um cookie assinado: os dados viajam para o cliente e voltam, protegidos pela SECRET_KEY. Isso torna-a ótima para um id de utilizador e péssima para segredos ou objetos grandes.",
            "A configuração é um mapa na app, preenchido a partir de uma classe, de um ficheiro ou de variáveis de ambiente. Os tratadores de erro e as mensagens flash tornam falhas e avisos pontuais numa experiência consistente.",
        ],
        "why": "Uma SECRET_KEY errada invalida todas as sessões em silêncio, e uma exceção não tratada mostra um rasto de pilha ao utilizador. A configuração e o tratamento de erros são a diferença entre uma demo e algo que podes publicar.",
        "use_cases": [
            ("Estado de sessão", "A sessão guarda o id do utilizador, e cada pedido lê-o para construir o utilizador atual."),
            ("Avisos flash", "Depois de um redirecionamento, o flash() mostra uma mensagem uma vez na página seguinte."),
        ],
        "sections": [
            (
                "Escrever e ler a sessão",
                "Os valores têm de ser serializáveis em JSON; o cookie é assinado, não cifrado.",
                "app.secret_key = os.environ[\"SECRET_KEY\"]\n\n@app.post(\"/login\")\ndef login():\n    session[\"user_id\"] = authenticate(request.form)\n    return redirect(url_for(\"index\"))",
                "Set-Cookie: session=eyJ1c2VyX2lkIjo3fQ...; HttpOnly; Path=/",
            ),
            (
                "Um tratador de erro JSON",
                "Os tratadores podem devolver outra forma para APIs e manter o código de estado.",
                "@app.errorhandler(404)\ndef not_found(error):\n    if request.path.startswith(\"/api\"):\n        return {\"error\": \"not found\"}, 404\n    return render_template(\"404.html\"), 404",
                "GET /api/items/99  ->  404 {\"error\": \"not found\"}",
            ),
        ],
        "mistakes": [
            (
                "Guardar segredos ou objetos grandes na sessão",
                "O cookie é assinado mas legível, e viaja em todos os pedidos.",
                "Guarda um id de utilizador na sessão e põe os dados na base de dados ou num armazenamento do servidor.",
            ),
            (
                "Carregar a SECRET_KEY de um valor por omissão no repositório",
                "Uma chave partilhada deixa qualquer pessoa forjar um cookie de sessão para qualquer utilizador.",
                "Lê a chave do ambiente e falha no arranque quando ela falta.",
            ),
        ],
        "challenge": (
            "Porque ficam todos os utilizadores sem sessão?",
            "Depois de uma publicação, todas as sessões deixam de funcionar embora o código de login não tenha mudado. O que verificar primeiro?",
            "O cookie é assinado com uma chave.",
            "A SECRET_KEY mudou (ou é gerada por processo), por isso as assinaturas existentes já não verificam.",
        ),
        "key_points": [
            "A sessão é um cookie assinado, não armazenamento cifrado.",
            "A SECRET_KEY tem de ser estável e secreta.",
            "A configuração é um mapa que pode vir do ambiente.",
            "Os tratadores de erro devolvem uma resposta mais o código de estado.",
            "O flash mostra uma mensagem uma vez, normalmente depois de um redirecionamento.",
        ],
        "questions": [
            ("O que protege o cookie de sessão contra alterações?", "Uma assinatura feita com a SECRET_KEY", ["Cifra com a palavra-passe do utilizador", "A política de mesma origem do browser", "Um carimbo de validade"], "O Flask assina o cookie; mudar o conteúdo invalida a assinatura, mas quem souber a chave pode forjar um.", 0),
            ("Porque é que mudar a SECRET_KEY tira a sessão a todos?", "Os cookies existentes já não verificam", ["As sessões são apagadas da base de dados", "O nome do cookie muda", "O Flask limpa a sessão no arranque"], "A assinatura depende da chave, por isso uma chave nova rejeita todos os cookies assinados com a antiga.", 1),
            ("O conteúdo da sessão é legível pelo cliente?", "Sim - é assinado mas não cifrado", ["Não, é cifrado no servidor", "Só se o utilizador tiver sessão iniciada", "Só por HTTPS"], "O JSON em base64 é visível no cookie; a assinatura prova que não foi alterado, não que seja secreto.", 2),
            ("Qual é o sítio certo para um carrinho de compras grande?", "A base de dados ou um armazenamento do servidor, com um id na sessão", ["O cookie de sessão", "Um parâmetro na string de query", "Uma variável global"], "Os cookies têm limites de tamanho e viajam em todos os pedidos, por isso só lá cabe uma referência.", 3),
            ("O que devolve um errorhandler?", "Um corpo de resposta e, normalmente num tuplo, o código de estado", ["Uma string que o Flask embrulha em 500", "Um dict simples que salta o erro", "Uma exceção para relançar"], "O tratador produz a resposta para esse erro; devolver o tuplo mantém o estado explícito.", 1),
            ("Que padrão de configuração lê valores por ambiente?", "Classes ou variáveis de ambiente carregadas para app.config", ["Editar o código antes de cada publicação", "Um bloco JSON em cada view", "Constantes fixas no modelo"], "As classes de configuração com from_envvar ou from_prefixed_env mantêm as diferenças de publicação fora do código.", 2),
            ("O que faz flash(\"Saved\")?", "Guarda uma mensagem que a próxima página renderizada mostra uma vez", ["Escreve na consola", "Escreve na sessão para sempre", "Devolve uma resposta 201"], "As mensagens flash vivem na sessão até serem consumidas pelo get_flashed_messages num template.", 3),
            ("Porque falhar no arranque quando falta a SECRET_KEY?", "Uma chave aleatória por processo invalidaria as sessões a cada reinício", ["O Flask recusa correr sem ela de qualquer forma", "Acelera as importações", "Desativa o HTTPS"], "Um valor por omissão silencioso cria um erro que só aparece depois de uma publicação, por isso a app deve recusar arrancar.", 0),
        ],
    },
    {
        "title": "Blueprints e a fábrica da app",
        "description": "Divide uma app a crescer em módulos e constrói-a com create_app.",
        "reading": [
            "Um Blueprint é um conjunto de rotas, templates e tratadores registados mais tarde numa app. Tem um nome e um url_prefix, e deixa uma funcionalidade viver no seu próprio módulo sem importar a app.",
            "A fábrica da app (create_app) constrói e configura uma app por chamada. Remove importações circulares, deixa os testes criar apps isoladas e dá às extensões um sítio para serem inicializadas com init_app.",
        ],
        "why": "Qualquer projeto Flask cresce para além de um ficheiro. Os blueprints e a fábrica são os dois padrões que mantêm as importações sem ciclos e deixam testes e publicações configurar o mesmo código de forma diferente.",
        "use_cases": [
            ("Módulos por funcionalidade", "Um blueprint de loja é dono das rotas /shop, dos templates e das páginas de erro."),
            ("Isolamento nos testes", "Cada teste constrói uma app nova com uma base de dados temporária e a sua configuração."),
        ],
        "sections": [
            (
                "Um blueprint com prefixo",
                "As rotas dentro do blueprint são relativas; o prefixo é aplicado no registo.",
                "bp = Blueprint(\"shop\", __name__, url_prefix=\"/shop\")\n\n@bp.get(\"/cart\")\ndef cart():\n    return render_template(\"shop/cart.html\")\n\n# app.py\napp.register_blueprint(bp)",
                "GET /shop/cart -> a página do carrinho",
            ),
            (
                "A fábrica",
                "A app é criada dentro de uma função, por isso testes e comandos podem construí-la com configurações diferentes.",
                "def create_app(config=None):\n    app = Flask(__name__)\n    app.config.from_object(config or \"config.Prod\")\n    db.init_app(app)\n    app.register_blueprint(shop_bp)\n    return app",
                "create_app(\"config.Test\") devolve uma app de teste isolada",
            ),
        ],
        "mistakes": [
            (
                "Importar o objeto app dentro do blueprint",
                "Essa importação circular só funciona por acaso e parte logo que a fábrica corra duas vezes.",
                "Importa current_app dentro do pedido, ou passa da fábrica o que precisas.",
            ),
            (
                "Registar o mesmo blueprint duas vezes",
                "O Flask dá um erro de nome repetido, e os endpoints colidiriam de qualquer forma.",
                "Regista cada blueprint uma vez, no create_app, com o seu nome único.",
            ),
        ],
        "challenge": (
            "Onde vai o url_prefix?",
            "Dois blueprints definem @bp.get(\"/\"). Como evitam colidir, e como ficam as URLs finais?",
            "O prefixo faz parte do blueprint, não da regra.",
            "Cada blueprint recebe o seu url_prefix, como /shop e /admin, por isso as URLs finais diferem embora as duas regras sejam \"/\".",
        ),
        "key_points": [
            "Um Blueprint agrupa rotas para registar mais tarde.",
            "O url_prefix mantém as URLs de uma funcionalidade num só sítio.",
            "O create_app constrói uma app nova por chamada.",
            "As extensões usam init_app dentro da fábrica.",
            "O current_app substitui o objeto app importado.",
        ],
        "questions": [
            ("O que é um Blueprint no Flask?", "Um grupo de rotas e tratadores registado mais tarde numa app", ["Uma segunda app Flask", "Uma pasta de templates", "Uma migração da base de dados"], "É um objeto de registo adiado: as rotas são declaradas nele e ligadas quando a app o registra.", 0),
            ("Porque usar uma fábrica da app?", "Evita importações circulares e deixa os testes construir apps isoladas", ["Torna o Flask multi-thread", "Remove a necessidade de rotas", "Acelera o carregamento de templates"], "A fábrica adia a criação da app, por isso os módulos podem importar blueprints sem importar uma app a meio de ser construída.", 1),
            ("Onde é aplicado o url_prefix de um blueprint?", "Quando o blueprint é registado na app", ["Em cada decorador de rota", "Na importação do módulo", "Na configuração do servidor WSGI"], "O prefixo é um argumento do blueprint ou do register_blueprint, por isso as rotas ficam relativas.", 2),
            ("Como recebe a app uma extensão como uma biblioteca de base de dados?", "Através do init_app chamado dentro do create_app", ["Importando a global app", "Lendo uma variável de ambiente", "Só através de app.config"], "O init_app é o padrão moderno das extensões: o objeto existe na importação e é ligado a cada app na fábrica.", 3),
            ("O que substitui `from app import app` dentro de um blueprint?", "O current_app, importado do flask", ["Uma cópia de app ao nível do módulo", "O objeto request", "Um dict de configuração global"], "O current_app é um proxy para a app que trata o pedido atual, por isso não é precisa importação circular.", 1),
            ("O que acontece se dois blueprints usarem o mesmo nome?", "O registo falha porque os nomes de endpoint colidiriam", ["O segundo substitui o primeiro em silêncio", "O Flask renomeia-o automaticamente", "Os dois funcionam sob prefixos diferentes"], "O nome do blueprint prefixa os seus endpoints, por isso os duplicados são recusados em vez de esconderem rotas.", 2),
            ("Como registas um blueprint em /admin?", "app.register_blueprint(bp, url_prefix=\"/admin\")", ["bp.url = \"/admin\"", "app.add_url_rule(bp)", "Só Blueprint(\"bp\", prefix=\"/admin\")"], "O register_blueprint aceita o prefixo, e o próprio blueprint também pode declarar um por omissão.", 3),
            ("Qual é o benefício prático da fábrica para os testes?", "Cada teste pode construir uma app com configuração de teste e base de dados nova", ["Os testes partilham a app de produção", "Os testes deixam de precisar de cliente", "Os templates ficam em cache entre testes"], "A fábrica mais um objeto de configuração dão a cada teste uma app isolada, e é isso que torna a suite fiável.", 0),
        ],
    },
    {
        "title": "Testes e o contexto do pedido",
        "description": "Conduz a app com test_client, falsifica a base de dados e verifica estado e corpo.",
        "reading": [
            "O Flask traz um cliente de teste: client.get e client.post chamam a app WSGI no mesmo processo, com cookies e sessões tratados por ti. Não há servidor nem porta envolvidos.",
            "Há código que precisa de um contexto de pedido ou de app fora de uma view, como um comando de linha de comandos ou um teste unitário de um auxiliar que usa current_app. O app.test_request_context e o app.app_context empurram esses contextos explicitamente.",
        ],
        "why": "Os testes são a única forma barata de saber que um redirecionamento, uma mensagem flash e um 404 continuam a comportar-se bem depois de uma refatoração, e o cliente de teste torna cada um deles uma verificação de duas linhas.",
        "use_cases": [
            ("Testes de rota", "Envia um formulário de login e verifica o redirecionamento e o cookie de sessão."),
            ("Testes de auxiliares", "Empurra um contexto de app para ler a configuração sem arrancar um servidor."),
        ],
        "sections": [
            (
                "Um teste de rota",
                "O cliente segue o encaminhamento, a view e o template reais.",
                "def test_login_redirects(client):\n    r = client.post(\"/login\", data={\"user\": \"ana\", \"pw\": \"x\"})\n    assert r.status_code == 302\n    assert r.headers[\"Location\"].endswith(\"/\")",
                "1 passed",
            ),
            (
                "Um contexto de app explícito",
                "O código que lê current_app fora de um pedido precisa do contexto empurrado.",
                "def test_config_reads_env(app):\n    with app.app_context():\n        assert current_app.config[\"ENV\"] == \"test\"",
                "1 passed",
            ),
        ],
        "mistakes": [
            (
                "Testar com a base de dados de produção",
                "A suite escreve linhas reais e falha numa máquina com dados ou sem rede.",
                "Aponta a configuração de teste para SQLite num ficheiro temporário ou em memória e cria o esquema por teste.",
            ),
            (
                "Verificar só o código de estado",
                "Um 200 com uma página de erro ou com o utilizador errado passa o teste.",
                "Verifica também o corpo ou o destino do redirecionamento, que é o que o utilizador vê.",
            ),
        ],
        "challenge": (
            "Porque falha o current_app fora de uma view?",
            "Um auxiliar usa current_app.config e dá RuntimeError: Working outside of application context. O que falta?",
            "O proxy precisa de um contexto para apontar.",
            "Um contexto de aplicação: envolve a chamada em `with app.app_context():` para o current_app ter uma app para resolver.",
        ),
        "key_points": [
            "O test_client conduz a app no mesmo processo.",
            "A configuração de teste isola a base de dados e liga o TESTING.",
            "Sessões e cookies funcionam através do cliente.",
            "O app_context é preciso para o current_app fora de um pedido.",
            "Verifica o corpo e o redirecionamento, não só o 200.",
        ],
        "questions": [
            ("O que evita o app.test_client()?", "Abrir uma porta de rede real", ["Compilar templates", "Correr a função view", "Ler a configuração"], "O cliente chama a app WSGI diretamente, por isso toda a cadeia corre sem processo servidor.", 0),
            ("Porque definir TESTING na configuração?", "Mostra os erros em vez de renderizar uma página de erro", ["Desativa o encaminhamento", "Liga a cache", "Remove a necessidade de chave secreta"], "Com TESTING a exceção chega ao teste, por isso uma falha mostra um rasto em vez de uma página 500.", 1),
            ("O que significa uma resposta 302 num teste de login?", "A view redirecionou, normalmente para a página seguinte", ["O login falhou", "A sessão expirou", "Falta a base de dados"], "Um 302 é o redirecionamento depois de um formulário aceite; o cabeçalho Location indica o destino.", 2),
            ("Quando precisas de app.app_context()?", "Quando código que usa current_app corre fora de um pedido", ["Antes de cada client.get", "Só em produção", "Quando a app tem blueprints"], "Os proxies resolvem através de contextos; um comando de linha de comandos ou um teste de auxiliar tem de empurrar um explicitamente.", 3),
            ("Porque usar uma base de dados temporária nos testes?", "Para os testes não dependerem nem alterarem dados reais", ["Porque o SQLite é mais rápido do que o Postgres", "Porque o Flask não pode usar Postgres em testes", "Para saltar as migrações"], "O isolamento torna a suite repetível em qualquer máquina e evita erros destrutivos.", 1),
            ("O que deve um teste verificar além do código de estado?", "O corpo ou o destino do redirecionamento", ["O tempo de atividade do servidor", "O número de templates", "A versão de Python"], "Só o estado passa na página errada; o corpo ou o Location provam o comportamento.", 2),
            ("Como mantém o cliente a sessão entre pedidos num teste?", "O mesmo objeto cliente guarda os cookies", ["Passar o cookie à mão em cada pedido", "Definir session.permanent", "Usar um cliente novo por pedido"], "O cliente trata dos cookies, por isso um pedido de login seguido de outro pedido continua com sessão iniciada.", 3),
            ("Que falha evita uma fixture com base de dados temporária?", "Um teste que passa localmente e falha na CI por causa de linhas antigas", ["Um erro de sintaxe no template", "Um erro de escrita numa rota", "Uma dependência em falta"], "O estado deixado para trás é a causa clássica de testes instáveis; um esquema novo por teste remove-o.", 0),
        ],
    },
]
