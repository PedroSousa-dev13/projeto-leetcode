"""Conteudo do track Django em pt-PT.

Espelho de django.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "O framework web com tudo incluído: ORM, admin e templates numa só caixa."

MODULES = [
    {
        "title": "Do pedido à resposta",
        "description": "Segue um pedido HTTP pelo URLconf, pela view e pelo template.",
        "reading": [
            "O Django chama ao seu padrão MTV: Model (dados), Template (HTML) e View (a função que decide o que responder). É MVC com outros nomes — a view do Django é o controlador.",
            "urls.py é o URLconf: uma lista de entradas path() que ligam um padrão de URL a uma função view. Nada mais no framework decide que código corre para um URL.",
            "Uma view recebe o HttpRequest e devolve um HttpResponse. render() é um atalho que carrega um template, preenche-o com um dicionário de contexto e devolve esse HttpResponse por ti.",
        ],
        "why": "Todos os pedidos em Django passam por este caminho: URLconf, view, resposta. Perceber a ordem explica erros de rotas, 404s e porque é que uma view nunca chega a correr.",
        "use_cases": [
            ("Páginas públicas", "Um blogue ou um site de marketing renderiza templates com dados obtidos na view."),
            ("APIs JSON", "A mesma view pode devolver JsonResponse e servir uma app móvel ou um frontend."),
        ],
        "sections": [
            (
                "Do path à view",
                "O URLconf é uma tabela de rotas. O Django percorre-a por ordem e chama a primeira view que coincide, passando os segmentos capturados como argumentos nomeados.",
                "from django.urls import path\nfrom . import views\n\nurlpatterns = [\n    path(\"articles/<int:pk>/\", views.detail),\n]",
                "GET /articles/42/  ->  views.detail(request, pk=42)",
            ),
            (
                "Uma view constrói a resposta",
                "render() junta o template e o contexto. Devolver uma string simples não basta: o Django precisa de um objeto HttpResponse.",
                "from django.shortcuts import render\n\ndef detail(request, pk):\n    return render(request, \"articles/detail.html\", {\"pk\": pk})",
                "HTTP 200 OK\nContent-Type: text/html; charset=utf-8",
            ),
        ],
        "mistakes": [
            (
                "Esquecer a app em INSTALLED_APPS",
                "O Django nunca carrega os modelos, templates ou registos no admin dessa app, por isso as tabelas e páginas parecem desaparecer.",
                "Acrescenta o AppConfig da app a INSTALLED_APPS em settings.py e reinicia o servidor.",
            ),
            (
                "Devolver uma string de uma view",
                "Uma str não é um HttpResponse; o Django levanta TypeError em vez de enviar uma página.",
                "Envolve-a em HttpResponse(...) ou usa render() quando há template.",
            ),
        ],
        "challenge": (
            "Que conversor deve apanhar um slug de artigo?",
            "O URL /articles/hello-world/ tem de chegar a detail(request, slug=\"hello-world\"). Escreve a entrada path() e diz porque <int:pk> falharia.",
            "Slugs são letras minúsculas, dígitos e hífenes — não inteiros.",
            "path(\"articles/<slug:slug>/\", views.detail) — <int:pk> só aceita dígitos e nunca coincidiria com hello-world.",
        ),
        "key_points": [
            "O URLconf é a única tabela de rotas; a ordem conta.",
            "Uma view recebe um HttpRequest e tem de devolver um HttpResponse.",
            "Os conversores de path validam e convertem o segmento capturado.",
            "render() é um atalho para template + contexto + HttpResponse.",
            "INSTALLED_APPS decide que apps o Django carrega.",
        ],
        "questions": [
            ("Qual é a função do urls.py (o URLconf)?", "Mapear padrões de URL para a view que lhes responde", ["Guardar as definições de ligação à base de dados", "Definir o layout HTML partilhado por todas as páginas", "Compilar os ficheiros Python antes de o servidor arrancar"], "O URLconf é só uma tabela de rotas: para cada caminho que chega, o Django encontra o primeiro padrão que coincide e chama a view associada.", 0),
            ("O que tem de devolver uma função view?", "Um HttpResponse (ou uma subclasse dele)", ["Um dicionário com os dados da página", "Uma string com o HTML", "Nada — o Django lê o template sozinho"], "Uma view devolve sempre um objeto HttpResponse. Uma string simples não chega; render() constrói o HttpResponse por ti.", 1),
            ("Com path(\"articles/<int:pk>/\", views.detail), o que recebe a view?", "O argumento nomeado pk já convertido em int", ["O URL completo como string", "pk como string, porque os segmentos de URL são sempre texto", "Um dicionário com todos os parâmetros de query"], "O conversor <int:pk> só aceita dígitos e entrega à view um int, por isso não é preciso converter à mão.", 2),
            ("Que atalho carrega um template, preenche-o com um contexto e devolve um HttpResponse?", "render()", ["redirect()", "get_object_or_404()", "url()"], "render() combina template, contexto e resposta numa chamada; get_object_or_404 obtém dados e redirect manda o browser para outro sítio.", 3),
            ("O que acontece quando nenhum padrão de URL coincide com o pedido?", "O Django responde 404 Not Found", ["O Django corre a primeira view na mesma", "O servidor rebenta com uma exceção", "O Django devolve a página inicial"], "O URLconf é percorrido por ordem; quando nada coincide, o Django levanta Http404 e a resposta é 404, não um crash.", 1),
            ("Porque é que uma app tem de estar em INSTALLED_APPS?", "Para o Django carregar os seus modelos, templates e registos no admin", ["Para os ficheiros Python serem compilados mais depressa", "Para a base de dados ser criada automaticamente", "Para o URLconf ser importado"], "A configuração da instância é guiada por INSTALLED_APPS: uma app ausente dali é invisível para migrações, templates e admin.", 2),
            ("Que conversor de path apanha um slug como hello-world?", "<slug:name>", ["<int:name>", "<str:name>", "<uuid:name>"], "O conversor slug aceita letras, dígitos, hífenes e underscores; int só aceita dígitos e str também engoliria barras.", 3),
            ("Qual é a diferença entre um projeto e uma app em Django?", "Um projeto guarda as definições e o URLconf; as apps são funcionalidades reutilizáveis dentro dele", ["São dois nomes para a mesma pasta", "Uma app guarda as definições e um projeto é uma única view", "Um projeto é um template e uma app é um modelo"], "O projeto é o site (definições, URLconf raiz, WSGI); as apps são funcionalidades autónomas que um projeto instala e reutiliza.", 0),
        ],
    },
    {
        "title": "Modelos, migrações e admin",
        "description": "Transforma classes Python em tabelas, evolui o esquema com migrações e ganha o admin de graça.",
        "reading": [
            "Um modelo é uma classe Python que descreve uma tabela: cada campo vira uma coluna e cada instância uma linha. O Django gera o SQL a partir dela.",
            "As migrações são instruções versionadas que levam a base de dados de uma definição de modelos para a seguinte. makemigrations escreve-as; migrate aplica-as.",
            "O admin lê os modelos e dá-te uma interface CRUD sem escrever views. Registar um modelo costuma ser uma linha.",
        ],
        "why": "O ORM elimina a maior parte do SQL escrito à mão, mas só se o modelo e as migrações concordarem. Ler a migração gerada é como evitas perda de dados silenciosa.",
        "use_cases": [
            ("Sites de conteúdo", "Os editores gerem artigos e páginas pelo admin enquanto o site público lê os mesmos modelos."),
            ("Ferramentas internas", "Uma equipa pequena ganha um back office para utilizadores e encomendas sem construir um único formulário."),
        ],
        "sections": [
            (
                "Um modelo com relação",
                "O ForeignKey guarda o id da linha relacionada e dá-te o objeto através da relação.",
                "class Author(models.Model):\n    name = models.CharField(max_length=80)\n\nclass Article(models.Model):\n    title = models.CharField(max_length=120)\n    author = models.ForeignKey(Author, on_delete=models.CASCADE)",
                "article.author.name  ->  a instância Author relacionada",
            ),
            (
                "Consultar através do ORM",
                "Os métodos de QuerySet constroem SQL de forma preguiçosa; a consulta corre quando o resultado é iterado.",
                "Article.objects.filter(author__name=\"Ada\").order_by(\"-id\")[:10]",
                "SELECT ... FROM article JOIN author ... WHERE author.name = 'Ada' ORDER BY id DESC LIMIT 10",
            ),
        ],
        "mistakes": [
            (
                "Editar modelos sem migrar",
                "O código espera uma coluna que a base de dados não tem, por isso as consultas falham em execução.",
                "Corre makemigrations e depois migrate; faz commit do ficheiro de migração junto com a alteração ao modelo.",
            ),
            (
                "Usar on_delete=models.CASCADE em todo o lado",
                "Apagar um pai apaga silenciosamente todas as linhas filhas, o que muitas vezes não é o que o produto quer.",
                "Escolhe PROTECT ou SET_NULL onde o histórico tem de sobreviver; decide relação a relação.",
            ),
        ],
        "challenge": (
            "O que contém a migração?",
            "Acrescentas um campo published_at anulável ao Article. O que cria o makemigrations e porque não é preciso um valor por omissão?",
            "A anulabilidade decide se as linhas existentes precisam de um valor.",
            "Uma operação AddField com null=True — as linhas existentes ficam a NULL, por isso não é preciso default.",
        ),
        "key_points": [
            "Uma classe de modelo descreve uma tabela e as suas colunas.",
            "makemigrations escreve o plano; migrate aplica-o.",
            "O ForeignKey guarda o id relacionado e expõe o objeto.",
            "Os QuerySets são preguiçosos e só correm quando são avaliados.",
            "O admin só precisa que um modelo esteja registado para existir.",
        ],
        "questions": [
            ("O que faz o makemigrations, na prática?", "Escreve ficheiros de migração que descrevem as alterações aos modelos", ["Aplica as alterações à base de dados", "Apaga e recria a base de dados", "Gera as páginas do admin"], "O makemigrations só regista o plano; é o migrate que toca na base de dados.", 0),
            ("Que tipo de campo guarda uma relação com uma linha de outra tabela?", "ForeignKey", ["CharField", "DecimalField", "FileField"], "O ForeignKey guarda a chave primária da linha relacionada e dá acesso ao objeto relacionado.", 1),
            ("Quando é que um QuerySet vai à base de dados?", "Quando é avaliado, por exemplo ao iterar ou ao fatiar com passo", ["Quando é criado", "Quando a classe do modelo é importada", "Quando o migrate corre"], "Os QuerySets são preguiçosos: criar um só constrói a consulta; a iteração, len() e list() avaliam-no.", 2),
            ("O que faz on_delete=models.CASCADE?", "Apaga as linhas filhas quando a linha pai é apagada", ["Impede que o pai seja apagado", "Põe a chave estrangeira a NULL", "Copia as linhas filhas"], "CASCADE segue a relação e apaga os filhos; PROTECT e SET_NULL são as alternativas.", 3),
            ("Acrescentaste uma coluna anulável. Porque não é preciso um default?", "As linhas existentes podem ficar a NULL", ["O Django gera sempre um default", "A coluna é removida até ao próximo migrate", "O SQLite preenche com strings vazias"], "Com null=True a base de dados pode guardar NULL nas linhas existentes, por isso não é preciso inventar um valor.", 1),
            ("O que é o admin no Django?", "Uma interface CRUD gerada para os modelos registados", ["Um servidor de base de dados separado", "Um motor de templates", "Uma ferramenta de deployment"], "O admin lê os metadados dos modelos e constrói páginas de lista, detalhe e edição; registas modelos para os expor.", 2),
            ("Que chamada devolve o objeto Author relacionado a partir de um Article?", "article.author", ["article.author_id.name", "Article.objects.author", "author.article_set"], "article.author segue a chave estrangeira; author_id só devolve o id numérico, e article_set percorre a relação inversa.", 3),
            ("Porque é que se faz commit dos ficheiros de migração?", "Para que todos os ambientes apliquem o mesmo histórico de esquema", ["Porque o Django se recusa a arrancar sem eles", "Para tornar a base de dados mais pequena", "Para saltar o migrate em produção"], "As migrações são o histórico do esquema; sem elas outra máquina não reproduz a base de dados.", 0),
        ],
    },
    {
        "title": "Templates e ficheiros estáticos",
        "description": "Renderiza HTML em segurança, reutiliza o layout com herança de templates e serve CSS e imagens como deve ser.",
        "reading": [
            "Um template é HTML com marcadores. A view passa um dicionário de contexto e o motor substitui valores e corre as template tags.",
            "A herança mantém um base.html com o layout; os templates filhos preenchem blocos. Repetir o cabeçalho em todas as páginas é o cheiro que isto remove.",
            "Os ficheiros estáticos (CSS, JavaScript, imagens) não são templates: o Django recolhe-os e serve-os através de caminhos configurados e da tag static.",
        ],
        "why": "A maior parte dos bugs de Django que parecem problemas de estilo são caminhos de templates ou de ficheiros estáticos. Saber onde cada ficheiro é procurado poupa horas de adivinhação.",
        "use_cases": [
            ("Layout do site", "Um template base guarda a navegação e o rodapé; todas as páginas estendem-no."),
            ("Escaping automático", "O conteúdo do utilizador é escapado por omissão, o que trava os erros clássicos de injeção de scripts."),
        ],
        "sections": [
            (
                "Herança em dois ficheiros",
                "A base define os blocos; o filho substitui só o que muda.",
                "<!-- base.html -->\n<html><body>{% block content %}{% endblock %}</body></html>\n\n<!-- article.html -->\n{% extends \"base.html\" %}\n{% block content %}<h1>{{ article.title }}</h1>{% endblock %}",
                "Página de artigo renderizada dentro do layout partilhado",
            ),
            (
                "Carregar um ficheiro estático",
                "A tag static constrói o URL a partir de STATIC_URL, por isso o mesmo template funciona em desenvolvimento e em produção.",
                "{% load static %}\n<link rel=\"stylesheet\" href=\"{% static 'css/site.css' %}\">",
                "<link rel=\"stylesheet\" href=\"/static/css/site.css\">",
            ),
        ],
        "mistakes": [
            (
                "Fixar /static/ nos templates",
                "O caminho parte assim que STATIC_URL ou o backend de armazenamento mudam.",
                "Usa {% static 'file' %} depois de {% load static %}.",
            ),
            (
                "Desligar o autoescape por conveniência",
                "Qualquer string vinda do utilizador pode injetar HTML e scripts na página.",
                "Mantém o autoescape; usa |safe só em conteúdo de confiança e sanitizado.",
            ),
        ],
        "challenge": (
            "Que template ganha?",
            "Um projeto e uma app contêm ambos templates/index.html. Qual carrega o Django por omissão e como tornas a versão da app inequívoca?",
            "Os loaders de templates são procurados por ordem e ganha o primeiro que coincide.",
            "Ganha a pasta templates do projeto (listada primeiro em DIRS); dá espaço de nomes ao ficheiro da app como templates/blog/index.html.",
        ),
        "key_points": [
            "Os templates recebem um dicionário de contexto vindo da view.",
            "{% extends %} e {% block %} dão reutilização de layout.",
            "O autoescape está ligado por omissão e protege o conteúdo do utilizador.",
            "{% static %} resolve os URLs de CSS, JS e imagens.",
            "Ganha o primeiro template que coincide; os namespaces evitam colisões.",
        ],
        "questions": [
            ("O que faz {% extends \"base.html\" %}?", "Faz o template atual herdar os blocos de base.html", ["Copia o texto HTML para o ficheiro", "Inclui base.html dentro de uma div", "Redireciona para outra página"], "extends define o layout pai e o filho substitui os seus blocos; é herança, não inclusão.", 0),
            ("Como se imprime uma variável num template de Django?", "{{ value }}", ["{% value %}", "${value}", "<value />"], "As chaves duplas interpolam um valor; {% %} é para tags como if e for.", 1),
            ("O que faz o autoescape?", "Escapa o HTML nos valores para o texto do utilizador não injetar markup", ["Comprime a resposta HTML", "Remove todas as tags do ficheiro de template", "Faz cache da página renderizada"], "O autoescape converte <, >, & e aspas, o que neutraliza a injeção de scripts a partir do conteúdo do utilizador.", 2),
            ("Que tag produz o URL de um ficheiro estático?", "{% static 'css/site.css' %}", ["{% url 'css/site.css' %}", "{{ static 'css/site.css' }}", "{% include 'css/site.css' %}"], "static resolve contra STATIC_URL; url inverte uma rota com nome, não um ficheiro.", 3),
            ("Dois templates partilham o nome index.html. Qual é usado?", "O primeiro que os loaders de templates configurados encontrarem", ["O ficheiro maior", "O que está na app mais recente", "O Django levanta um erro"], "Os loaders são procurados por ordem e ganha o primeiro que coincide, e é por isso que as apps dão espaço de nomes aos templates.", 1),
            ("O que é o contexto num template?", "O dicionário de valores que a view passa ao template", ["Os cookies do browser", "A ligação à base de dados", "A pasta dos ficheiros estáticos"], "A view constrói um dicionário e o render() expõe-no ao template como variáveis.", 2),
            ("Onde ficam os ficheiros CSS num projeto Django?", "Numa pasta static, recolhida pelo collectstatic", ["Na pasta dos templates", "Ao lado do settings.py", "Na pasta das migrações"], "Os recursos estáticos vivem em static/; o collectstatic junta-os para o servidor web.", 3),
            ("O que exige a tag for?", "Um iterável e um nome de variável: {% for item in items %}", ["Só um nome de variável", "Um queryset e um caminho de template", "Um URL e uma view"], "A tag for itera qualquer iterável do contexto e expõe cada elemento com o nome escolhido.", 0),
        ],
    },
    {
        "title": "Formulários e validação",
        "description": "Aceita dados POST em segurança: liga um formulário, valida-o e mostra os erros por campo sem perder o que foi escrito.",
        "reading": [
            "Um formulário de Django descreve campos e as suas regras. Ligado a dados, valida e produz valores limpos ou erros por campo.",
            "O ModelForm deriva os campos de um modelo, o que mantém formulário e tabela alinhados sem duplicar regras.",
            "Qualquer POST que muda estado precisa de um token CSRF, e a view tem de ramificar por request.method: GET mostra o formulário, POST valida e grava.",
        ],
        "why": "O input do utilizador é a maior superfície de ataque de uma app web. Os formulários centralizam a validação e o tratamento de CSRF para cada view não reinventar parsing inseguro.",
        "use_cases": [
            ("Registo e login", "Credenciais e campos de perfil passam por formulários com validação e mensagens de erro."),
            ("Back office do admin", "Os ModelForms alimentam as páginas de edição do admin e podem ser reutilizados em páginas próprias."),
        ],
        "sections": [
            (
                "Ligar, validar, gravar",
                "is_valid() corre os métodos clean_* e os validadores dos campos; os erros ficam presos ao formulário ligado.",
                "form = ArticleForm(request.POST)\nif form.is_valid():\n    form.save()\n    return redirect(\"article-list\")",
                "Input inválido -> form.errors[\"title\"] == [\"Este campo é obrigatório.\"]",
            ),
            (
                "Um ModelForm",
                "A classe Meta escolhe o modelo e os campos; as etiquetas e os widgets vêm do modelo.",
                "class ArticleForm(forms.ModelForm):\n    class Meta:\n        model = Article\n        fields = [\"title\", \"body\"]",
                "Formulário HTML com os campos title e body gerados automaticamente",
            ),
        ],
        "mistakes": [
            (
                "Validar no template",
                "As verificações do lado do cliente podem ser contornadas; o servidor continua a receber o que quiserem.",
                "Valida no formulário ou na view; o template só mostra os erros.",
            ),
            (
                "Esquecer {% csrf_token %}",
                "O Django rejeita o POST com 403 porque o middleware não consegue verificar o token.",
                "Inclui {% csrf_token %} dentro de todos os formulários POST.",
            ),
        ],
        "challenge": (
            "Onde vive uma regra personalizada?",
            "Os artigos não podem repetir um título. Onde pões essa verificação para o admin e o formulário público a respeitarem?",
            "A validação pertence ao formulário, não à view nem ao template.",
            "Em ArticleForm.clean_title(), levantando ValidationError; o admin e qualquer view que use o formulário herdam-na.",
        ),
        "key_points": [
            "Um formulário ligado valida os dados e expõe erros por campo.",
            "O ModelForm deriva os campos de um modelo.",
            "is_valid() tem de correr antes de save().",
            "Todos os formulários POST precisam de {% csrf_token %}.",
            "As regras próprias vão em clean_<campo>() ou clean().",
        ],
        "questions": [
            ("O que faz form.is_valid()?", "Corre os validadores e preenche cleaned_data ou errors", ["Grava o modelo de imediato", "Renderiza o formulário HTML", "Só verifica o token CSRF"], "O is_valid corre a validação dos campos e do formulário; gravar é um passo separado e explícito.", 0),
            ("Que classe constrói um formulário a partir de um modelo?", "ModelForm", ["FormView", "ModelAdmin", "Serializer"], "O ModelForm lê os campos do modelo através da classe Meta e mantém formulário e tabela alinhados.", 1),
            ("Porque é que {% csrf_token %} é obrigatório num formulário POST?", "Para o middleware verificar que o pedido veio do teu site", ["Para encriptar os dados do formulário", "Para validar os tipos dos campos", "Para lembrar a sessão do utilizador"], "Sem o token, o middleware CSRF rejeita o POST com 403, o que bloqueia pedidos forjados de outros sites.", 2),
            ("Onde validas que dois campos são coerentes entre si?", "No método clean() do formulário", ["No template com uma tag if", "No URLconf", "No __str__ do modelo"], "O clean() corre depois dos campos individuais e pode compará-los, levantando ValidationError no formulário.", 3),
            ("O que devolve form.save() num ModelForm?", "A instância do modelo gravada", ["Um booleano", "O dicionário limpo", "Um HttpResponse"], "O ModelForm.save() cria ou atualiza a instância e devolve-a, para a view poder redirecionar para a página de detalhe.", 1),
            ("Que método HTTP deve mostrar o formulário vazio?", "GET", ["POST", "PUT", "DELETE"], "O GET é seguro e idempotente, por isso o formulário é renderizado sem alterar dados; o POST transporta a submissão.", 2),
            ("O que acontece ao input do utilizador quando a validação falha?", "Fica no formulário ligado, para a página o poder mostrar outra vez", ["É descartado e o formulário fica vazio", "É gravado na sessão", "O Django redireciona para a página inicial"], "O formulário ligado guarda os valores submetidos e os erros, e é por isso que se chama render() outra vez em vez de redirecionar.", 3),
            ("Que atributo guarda os valores validados?", "form.cleaned_data", ["form.data", "form.errors", "form.instance"], "O cleaned_data guarda os valores depois da validação e da conversão de tipo; o data é o input em bruto.", 0),
        ],
    },
    {
        "title": "Autenticação, permissões e segurança",
        "description": "Usa o sistema de utilizadores incluído, protege as views e mantém o middleware de segurança por omissão.",
        "reading": [
            "O Django traz uma app de autenticação: utilizadores, grupos, permissões, hashing de passwords e views de login/logout. Estendes com um perfil ou um modelo de utilizador próprio em vez de escrever autenticação de raiz.",
            "As views protegem-se com login_required ou LoginRequiredMixin; regras mais finas usam permissões e o decorador user_passes_test.",
            "O middleware de segurança está ligado por omissão: CSRF, proteção contra clickjacking, cookies seguros e hashing de passwords. Desligá-lo para resolver um sintoma é como aparecem os buracos.",
        ],
        "why": "Autenticação e autorização são fáceis de errar de forma subtil. As omissões do Django são conservadoras; saber o que cada uma faz é o que te permite mantê-las ligadas.",
        "use_cases": [
            ("Área de membros", "Só utilizadores com sessão chegam ao dashboard; as páginas só para staff verificam is_staff."),
            ("Permissões por objeto", "Um utilizador só pode editar os seus próprios artigos, verificado na view ou num mixin."),
        ],
        "sections": [
            (
                "Proteger uma view",
                "O decorador redireciona utilizadores anónimos para a página de login e preserva o URL de destino.",
                "from django.contrib.auth.decorators import login_required\n\n@login_required\ndef dashboard(request):\n    return render(request, \"dashboard.html\")",
                "GET /dashboard/ anónimo  ->  302 /accounts/login/?next=/dashboard/",
            ),
            (
                "Verificar se é staff",
                "user_passes_test recebe um predicado e aplica o mesmo comportamento de redirecionamento.",
                "from django.contrib.auth.decorators import user_passes_test\n\n@user_passes_test(lambda u: u.is_staff)\ndef reports(request):\n    ...",
                "Utilizador sem staff  ->  redirecionado para a página de login",
            ),
        ],
        "mistakes": [
            (
                "Verificar permissões só no template",
                "O URL continua acessível diretamente; esconder um link não é autorização.",
                "Impõe a regra na view ou num mixin, e usa o template só para esconder o que é irrelevante.",
            ),
            (
                "Desligar o CSRF porque um formulário falhou",
                "O site fica aberto a POSTs forjados vindos de outras origens.",
                "Envia o token (tag do formulário ou cabeçalho) em vez de remover o middleware.",
            ),
        ],
        "challenge": (
            "Quem pode editar este artigo?",
            "Um utilizador só pode editar os artigos que escreveu. Onde impões isso e o que verifica o admin?",
            "A autorização é imposta no servidor, em todos os pedidos.",
            "Na view ou num mixin: compara request.user com article.author e devolve 403/404 caso contrário; nunca confies no template.",
        ),
        "key_points": [
            "A app de autenticação fornece utilizadores, grupos e permissões.",
            "login_required redireciona utilizadores anónimos.",
            "As permissões impõem-se nas views, não nos templates.",
            "As passwords são guardadas em hash pelo sistema de autenticação, nunca em texto simples.",
            "Mantém o middleware de CSRF e de clickjacking ligado.",
        ],
        "questions": [
            ("O que faz @login_required?", "Redireciona utilizadores anónimos para a página de login", ["Devolve 500 a utilizadores anónimos", "Verifica um nome de permissão", "Encripta a resposta"], "O decorador verifica o request.user e redireciona com um parâmetro next em vez de levantar um erro.", 0),
            ("Onde tem de ser imposta uma regra de autorização?", "Na view ou numa verificação de permissão no servidor", ["No template com uma tag if", "No CSS da página", "No slug do URL"], "Os templates só escondem UI; o URL continua acessível, por isso é o servidor que tem de decidir.", 1),
            ("Como é que o Django guarda as passwords?", "Como um hash com sal, produzido pelo hasher configurado", ["Como texto simples na base de dados", "Como uma string encriptada reversível", "No ficheiro de sessão"], "O Django faz hash das passwords com sal; nada consegue ler o original de volta.", 2),
            ("Que middleware protege os POSTs vindos de outras origens?", "CsrfViewMiddleware", ["SecurityMiddleware", "SessionMiddleware", "CommonMiddleware"], "O CsrfViewMiddleware valida o token; o SecurityMiddleware acrescenta cabeçalhos como o HSTS.", 3),
            ("Que flag marca um utilizador que pode usar o admin?", "is_staff", ["is_active", "is_superuser", "is_authenticated"], "O is_staff dá acesso ao admin; o is_superuser acrescenta todas as permissões por cima disso.", 1),
            ("O que é uma permissão em Django?", "Uma capacidade com nome, ligada a um utilizador ou grupo", ["Um decorador que redireciona", "Um índice da base de dados", "Uma tag de template"], "As permissões são registos como app.change_article que o backend de autenticação verifica para um utilizador ou grupo.", 2),
            ("Um utilizador só pode editar o seu próprio artigo. O que deve a view devolver caso contrário?", "403 Forbidden ou 404 Not Found", ["Um redirecionamento para a página inicial sem mensagem", "Uma página 200 vazia", "O artigo em modo de leitura"], "Negar explicitamente mantém a API honesta; esconder o artigo com 404 também evita revelar ids.", 3),
            ("Porque manter a proteção contra clickjacking ligada?", "Impede que outros sites embutam as tuas páginas e capturem cliques", ["Acelera a renderização dos templates", "Comprime os corpos dos POST", "Valida os campos dos formulários"], "O X-Frame-Options nega o enquadramento, por isso uma página maliciosa não consegue sobrepor botões invisíveis à tua.", 0),
        ],
    },
]
