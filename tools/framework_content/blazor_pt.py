"""Conteudo do track Blazor em pt-PT.

Espelho de blazor.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "Interfaces interativas em C# - componentes, rotas e formulários sem JavaScript."

MODULES = [
    {
        "title": "Componentes e renderização",
        "description": "Lê um ficheiro .razor como C#, passa parâmetros e sabe o que provoca uma nova renderização.",
        "reading": [
            "Um ficheiro .razor compila para uma classe C# que constrói uma árvore de renderização. A marcação e um bloco @code partilham uma classe, e tudo na marcação passa a ser uma chamada no construtor da árvore.",
            "Um componente renderiza quando os seus parâmetros mudam, quando um handler de evento retorna ou quando se chama StateHasChanged. Perceber essa lista evita ecrãs desatualizados e ciclos de renderização.",
        ],
        "why": "O Blazor parece HTML com C# lá dentro, mas é uma árvore de componentes com um gatilho de renderização explícito. Saber que ações voltam a renderizar é o que separa uma interface que atualiza de uma que não atualiza em silêncio.",
        "use_cases": [
            ("Widgets reutilizáveis", "Um componente de cartão ou de etiqueta recebe parâmetros e é usado em várias páginas."),
            ("Composição de páginas", "Um componente de página renderiza vários componentes mais pequenos com dados de um serviço."),
        ],
        "sections": [
            (
                "Um componente com um parâmetro",
                "O @code declara os membros da classe; o [Parameter] marca o que o pai pode passar.",
                '''@* ItemBadge.razor *@
<span class="badge">@Text</span>

@code {
    [Parameter, EditorRequired]
    public string Text { get; set; } = "";

    [Parameter]
    public int Count { get; set; }
}''',
                "<ItemBadge Text=\"new\" /> renderiza <span class=\"badge\">new</span>",
            ),
            (
                "Quando a interface atualiza",
                "O handler corre e o Blazor volta a renderizar; a flag evita trabalho desnecessário.",
                '''<button @onclick="Increment">+</button>
<p>@count</p>

@code {
    private int count;

    private void Increment() => count++;
}''',
                "Cada clique volta a renderizar o componente e o parágrafo mostra o novo valor",
            ),
        ],
        "mistakes": [
            (
                "Mudar um campo fora de um handler e esperar uma atualização",
                "O Blazor só volta a renderizar em gatilhos conhecidos, por isso uma chamada de temporizador ou um evento externo deixa o ecrã desatualizado.",
                "Chama StateHasChanged na thread certa, ou invoca o trabalho através de InvokeAsync.",
            ),
            (
                "Renderizar uma lista enorme sem @key",
                "O Blazor compara por posição, por isso inserir linhas faz cada componente seguinte renderizar com dados errados.",
                "Acrescenta @key com um identificador estável para a comparação seguir a identidade, não a posição.",
            ),
        ],
        "challenge": (
            "Porque está o contador parado?",
            "Um componente arranca uma Task que incrementa um campo ao fim de dois segundos. O valor muda mas a página continua a mostrar 0. O que falta?",
            "A mudança aconteceu fora de qualquer evento do Blazor.",
            "A tarefa tem de chamar InvokeAsync(StateHasChanged) no despachante do renderizador, senão não há nova renderização.",
        ),
        "key_points": [
            "O .razor compila para uma classe de componente C#.",
            "O [Parameter] expõe valores ao pai.",
            "A renderização acontece na mudança de parâmetros, no fim de um evento e no StateHasChanged.",
            "O @key mantém a identidade da lista estável na comparação.",
            "O trabalho em segundo plano tem de voltar ao despachante.",
        ],
        "questions": [
            ("Em que se torna um ficheiro .razor depois da compilação?", "Uma classe C# que constrói uma árvore de renderização", ["Um ficheiro HTML servido estaticamente", "Um módulo JavaScript", "Uma Razor Page com controlador"], "A marcação passa a chamadas da árvore de renderização dentro de uma classe de componente gerada, e é por isso que C# e marcação partilham o âmbito.", 0),
            ("Como passa um pai um valor a um componente filho?", "Uma propriedade marcada com [Parameter]", ["Um campo estático", "Um argumento de construtor", "Um valor na string de query"], "Os parâmetros são o contrato do componente; o pai define-os na marcação e o Blazor atribui-os antes de renderizar.", 1),
            ("Que ação não provoca por si só uma nova renderização?", "Um campo mudado por uma tarefa de fundo alheia", ["Um parâmetro definido pelo pai", "Um handler de evento que retorna", "Chamar StateHasChanged"], "O renderizador reage a eventos conhecidos; uma mudança feita noutro sítio precisa de StateHasChanged explícito no despachante.", 2),
            ("Porque acrescentar @key aos itens de um ciclo?", "Deixa a comparação seguir a identidade do item em vez da posição", ["Ordena a lista", "Guarda a renderização em cache", "Ativa a ligação bidirecional"], "Sem chave, uma inserção desloca todos os itens seguintes e o Blazor reutiliza o estado do componente errado.", 3),
            ("O que é a árvore de renderização?", "Uma descrição da interface em memória que o Blazor compara", ["O ficheiro HTML no disco", "O próprio DOM do browser", "Uma lista de classes CSS"], "O Blazor constrói a árvore, compara-a com a anterior e envia só as diferenças ao DOM.", 1),
            ("Quando corre o OnParametersSet?", "Depois de os parâmetros serem definidos, incluindo em cada nova renderização do pai", ["Só uma vez no arranque", "Só antes da primeira renderização", "Quando o utilizador clica"], "O método de ciclo de vida é o sítio para trabalho que depende dos valores atuais dos parâmetros.", 2),
            ("Para que serve o EditorRequired?", "Para avisar na compilação quando falta um parâmetro", ["Para validar entrada do utilizador em execução", "Para tornar o parâmetro opcional", "Para ligar o parâmetro a um formulário"], "É uma indicação ao compilador para parâmetros obrigatórios na marcação, não uma regra de validação em execução.", 3),
            ("Porque tem uma thread de fundo de usar InvokeAsync?", "A renderização tem de acontecer na thread do despachante do renderizador", ["Torna a chamada síncrona", "Salta a comparação", "Evita nova renderização"], "Tocar no estado do componente a partir de outra thread corre contra a renderização; o InvokeAsync encaminha a chamada.", 0),
        ],
    },
    {
        "title": "Alojamento e estado partilhado",
        "description": "Escolhe Server ou WebAssembly, partilha valores com parâmetros em cascata e chama JavaScript.",
        "reading": [
            "O Blazor Server mantém a árvore de componentes no servidor e fala com o browser por um circuito SignalR. O Blazor WebAssembly descarrega o runtime e a app, e depois corre tudo no browser.",
            "O CascadingValue passa um objeto pela árvore abaixo sem o enfiar em cada componente, e o IJSRuntime é a ponte para APIs do browser que o .NET não expõe.",
        ],
        "why": "O modelo de alojamento decide a latência, o comportamento offline e onde vivem os segredos, e o estado partilhado decide se dois componentes concordam. Escolher estes dois de propósito é a maior parte da arquitetura de uma app Blazor.",
        "use_cases": [
            ("Painéis internos", "O alojamento Server com um circuito pequeno basta e mantém os dados no servidor."),
            ("Clientes com modo offline", "O WebAssembly continua a funcionar quando a ligação cai."),
        ],
        "sections": [
            (
                "Um valor em cascata",
                "O fornecedor envolve uma subárvore; qualquer descendente lê-o com um parâmetro em cascata tipado.",
                '''<CascadingValue Value="theme">
    <Router AppAssembly="typeof(Program).Assembly" />
</CascadingValue>

@code {
    [CascadingParameter] public Theme Theme { get; set; } = default!;
}''',
                "Cada descendente lê a mesma instância de Theme sem uma cadeia explícita de parâmetros",
            ),
            (
                "Chamar uma API do browser",
                "O InvokeVoidAsync chega a uma função global; o runtime é injetado.",
                '''@inject IJSRuntime JS

<button @onclick="Scroll">Top</button>

@code {
    private ValueTask Scroll() =>
        JS.InvokeVoidAsync("window.scrollTo", 0, 0);
}''',
                "Clicar no botão leva a página ao topo",
            ),
        ],
        "mistakes": [
            (
                "Guardar segredos numa app WebAssembly",
                "O assembly e a sua configuração são descarregados para o browser, por isso qualquer chave neles é pública.",
                "Mantém os segredos numa API do servidor e chama-a a partir do cliente.",
            ),
            (
                "Tratar um valor em cascata como canal de notificação",
                "É uma referência, não uma subscrição; uma mutação pode não voltar a renderizar os dependentes.",
                "Expõe um evento ou usa um contentor de estado que chame StateHasChanged aos subscritores.",
            ),
        ],
        "challenge": (
            "Onde corre o código?",
            "Um componente chama File.ReadAllText(\"C:/logs/app.log\"). Funciona em Server e dá erro em WebAssembly. Porquê?",
            "Um modelo tem o runtime .NET no servidor.",
            "O WebAssembly corre na caixa de areia do browser sem sistema de ficheiros; essa chamada precisa de uma API do servidor ou da File System Access API.",
        ),
        "key_points": [
            "O Server mantém o estado no servidor por um circuito.",
            "O WebAssembly corre a app no browser.",
            "O CascadingValue evita cadeias de parâmetros.",
            "O IJSRuntime faz a ponte para APIs do browser.",
            "Nunca envies segredos para um cliente WebAssembly.",
        ],
        "questions": [
            ("Onde executa um componente Blazor Server?", "No servidor, enviando atualizações do DOM por SignalR", ["No browser com WebAssembly", "Num service worker", "Na base de dados"], "O circuito mantém o estado do componente no servidor e só as diferenças de interface viajam para o browser.", 0),
            ("Qual é uma consequência do alojamento WebAssembly?", "A app pode correr offline depois de carregada", ["Cada clique precisa de uma ida ao servidor", "O estado vive no circuito do servidor", "Não é preciso JavaScript de todo"], "O runtime e a app estão no browser, por isso a renderização e a lógica continuam sem ligação.", 1),
            ("O que resolve o CascadingValue?", "Passar um valor pela árvore abaixo sem o enfiar em cada componente", ["Guardar a árvore em cache", "Partilhar estado entre browsers", "Substituir a injeção de dependências"], "O fornecedor torna o valor disponível a todos os descendentes, o que serve temas, estado de autenticação e opções.", 2),
            ("Porque é um segredo numa app WebAssembly inseguro?", "O cliente descarrega e pode inspecionar o assembly", ["O WebAssembly não pode ter strings", "O browser bloqueia variáveis de ambiente", "Está comprimido"], "Tudo o que é enviado ao cliente é legível, por isso os segredos pertencem a um servidor que o cliente chama.", 3),
            ("O que faz IJSRuntime.InvokeVoidAsync?", "Chama uma função JavaScript e ignora o valor de retorno", ["Executa C# no browser", "Renderiza um componente", "Abre um WebSocket"], "É a ponte de interoperabilidade para APIs do browser como scroll, armazenamento ou uma biblioteca de gráficos.", 1),
            ("Que modo de renderização corre um componente no servidor mas transmite atualizações interativas?", "InteractiveServer", ["Static SSR", "InteractiveWebAssembly", "InteractiveAuto no primeiro carregamento"], "O InteractiveServer mantém o componente no servidor e atualiza o DOM pelo circuito.", 2),
            ("Porque é que um objeto mutável em cascata nem sempre atualiza a interface?", "Uma mutação não é um gatilho de renderização", ["Os valores em cascata são imutáveis", "O fornecedor cancela a subscrição", "Os objetos não podem ir em cascata"], "A árvore volta a renderizar quando um componente decide; as mutações precisam de uma notificação que leve a StateHasChanged.", 3),
            ("O que acontece quando se perde um circuito Blazor Server?", "O estado da sessão desaparece e o utilizador tem de recarregar", ["A app continua offline", "O estado passa para WebAssembly", "O servidor reinicia"], "O circuito guarda o estado dos componentes; sem ele a página tem de se reconectar e reconstruir.", 0),
        ],
    },
    {
        "title": "Ligação de dados e eventos",
        "description": "Liga entradas com @bind, trata eventos e mantém o valor e a interface de acordo.",
        "reading": [
            "O @bind monta uma ligação bidirecional: o atributo value vem do campo e o evento change escreve de volta. O @bind:event deixa escolher quando, como em input em vez de change.",
            "Os handlers de evento são delegados em @onclick, @onchange e semelhantes. Para componentes filhos, um parâmetro EventCallback deixa o filho notificar o pai sem o conhecer.",
        ],
        "why": "A maioria dos erros de Blazor em páginas reais é uma ligação que escreve no momento errado ou um evento que nunca chega ao pai. Ambos estão a um atributo de distância do correto.",
        "use_cases": [
            ("Procura ao vivo", "@bind:event=\"oninput\" filtra à medida que o utilizador escreve em vez de ao sair do campo."),
            ("Notificações do filho", "Um modal expõe OnClose e o pai reage sem uma referência ao filho."),
        ],
        "sections": [
            (
                "Ligação bidirecional com um evento escolhido",
                "O padrão é onchange; o oninput atualiza em cada tecla.",
                '''<input @bind="query" @bind:event="oninput" placeholder="Search" />
<p>@results.Count matches for @query</p>

@code {
    private string query = "";
    private List<Item> results = new();
}''',
                "Escrever \"ab\" atualiza o parágrafo sem sair do campo",
            ),
            (
                "Um EventCallback do filho para o pai",
                "O filho invoca-o; o pai subscreve com um método ou um lambda.",
                '''@* Confirm.razor *@
<button @onclick="() => OnConfirm.InvokeAsync(true)">Yes</button>

@code {
    [Parameter] public EventCallback<bool> OnConfirm { get; set; }
}''',
                "<Confirm OnConfirm=\"Handle\" /> chama Handle(true) ao clicar",
            ),
        ],
        "mistakes": [
            (
                "Ligar a uma propriedade sem setter",
                "A atribuição gerada não compila, ou o valor nunca volta da entrada.",
                "Liga a um campo ou a uma propriedade com get e set.",
            ),
            (
                "Usar Action em vez de EventCallback num evento do filho",
                "O pai não volta a renderizar depois do callback, por isso a interface fica atrás do estado.",
                "Declara o parâmetro como EventCallback<T> para o renderizador ser notificado.",
            ),
        ],
        "challenge": (
            "Porque não filtra a lista enquanto escreves?",
            "Um <input @bind=\"query\" /> filtra em cada mudança, mas a lista só atualiza quando o foco sai do campo. Qual é a correção de um atributo?",
            "O evento de ligação por omissão é o change.",
            "Acrescenta @bind:event=\"oninput\" para o campo escrever de volta em cada tecla.",
        ),
        "key_points": [
            "O @bind é bidirecional: valor a entrar, evento de mudança a sair.",
            "O @bind:event escolhe o evento que dispara.",
            "O @bind:after corre código depois de o valor ser definido.",
            "O EventCallback notifica o pai e agenda uma renderização.",
            "Os handlers são delegados, por isso os lambdas funcionam em linha.",
        ],
        "questions": [
            ("Que evento usa o @bind por omissão?", "change", ["input", "keydown", "click"], "O padrão espera pelo change, que numa caixa de texto significa perder o foco ou carregar em Enter.", 0),
            ("Como atualizas em cada tecla?", "@bind:event=\"oninput\"", ["@bind:onchange=\"false\"", "@onchange=\"bind\"", "@bind:immediate"], "O oninput dispara em cada edição, por isso o valor ligado e a interface dependente acompanham a escrita.", 1),
            ("O que dá o EventCallback ao pai?", "Um delegado que o filho invoca e que também provoca nova renderização", ["Uma referência direta ao filho", "Um evento estático", "Uma ligação bidirecional"], "O renderizador embrulha o callback, por isso o pai volta a renderizar depois de o evento do filho terminar.", 2),
            ("Porque não podes ligar a uma propriedade só de leitura?", "A ligação escreve o valor de volta por um setter", ["As propriedades só de leitura não podem ser serializadas", "O compilador exige um campo", "Parte a deteção de mudanças"], "A ligação bidirecional atribui ao membro, por isso um setter em falta torna a segunda direção impossível.", 3),
            ("O que faz @bind:after?", "Corre uma expressão depois de o valor ligado ser atribuído", ["Inverte a ligação", "Corre antes de o valor ser definido", "Desativa a ligação"], "É o sítio para disparar uma procura ou uma gravação quando o novo valor já está no campo.", 1),
            ("Qual é a diferença entre @onclick e @onclick:preventDefault?", "O segundo também impede a ação por omissão do browser", ["O segundo é async", "O primeiro não dispara", "O primeiro precisa de um parâmetro"], "Modificadores como preventDefault e stopPropagation configuram o ouvinte do evento, não o handler.", 2),
            ("Como expõe um componente filho um valor ao pai?", "Um parâmetro EventCallback invocado com o valor", ["Um campo público que o pai lê", "Uma propriedade estática", "Uma classe CSS"], "O callback é a direção de comunicação suportada; ler as entranhas do filho acopla os dois.", 3),
            ("Porque preferir @bind a um value manual mais onchange?", "As duas direções ficam numa só declaração", ["É mais rápido em execução", "Funciona sem handler", "Salta a validação"], "Um atributo mantém o valor e a interface sincronizados, o que é mais fácil de ler e mais difícil de errar.", 0),
        ],
    },
    {
        "title": "Rotas e layouts",
        "description": "Mapeia URLs para componentes, lê parâmetros do endereço e partilha a moldura com layouts.",
        "reading": [
            "O @page no topo de um componente registra uma rota. Os parâmetros de rota coincidem pelo nome, podem ter uma restrição de tipo como {Id:int}, e são ligados a parâmetros do componente.",
            "O componente Router no App.razor decide que componente renderiza para o endereço. Os layouts envolvem uma página com @layout, e o NavLink destaca a rota ativa, que é como se constrói uma moldura de navegação.",
        ],
        "why": "O encaminhamento é o contrato que os utilizadores escrevem na barra de endereço. Uma restrição errada ou uma página que ignora valores de query transforma um marcador num 404 ou num ecrã que não pode ser partilhado.",
        "use_cases": [
            ("Páginas de detalhe", "/items/{Id:int} renderiza um item e pode ser guardado nos favoritos."),
            ("Listas filtradas", "A página lê ?page=2 da query para a URL refletir a vista."),
        ],
        "sections": [
            (
                "Uma rota com restrição",
                "O parâmetro chega como int porque a restrição coincidiu.",
                '''@page "/items/{Id:int}"
@inject IItemService Items

<h1>@item?.Name</h1>

@code {
    [Parameter] public int Id { get; set; }
    private Item? item;

    protected override async Task OnParametersSetAsync()
        => item = await Items.FindAsync(Id);
}''',
                "GET /items/7 -> a página de detalhe do item 7\nGET /items/abc -> página NotFound",
            ),
            (
                "Ler a string de query",
                "Os valores que não fazem parte do caminho são fornecidos explicitamente.",
                '''@page "/items"
@inject NavigationManager Nav

@code {
    [SupplyParameterFromQuery] public int? Page { get; set; }

    private void Next() =>
        Nav.NavigateTo($"/items?page={(Page ?? 1) + 1}");
}''',
                "/items?page=2 -> Page é 2 e o botão Next vai para a página 3",
            ),
        ],
        "mistakes": [
            (
                "Reutilizar a mesma instância do componente sem tratar mudanças de parâmetros",
                "Navegar de /items/7 para /items/8 pode não recriar o componente, por isso os dados antigos ficam no ecrã.",
                "Carrega os dados no OnParametersSetAsync em vez de só no OnInitializedAsync.",
            ),
            (
                "Guardar o estado de navegação só em campos",
                "Um recarregamento ou uma ligação partilhada perde o filtro, o que surpreende utilizadores e apoio.",
                "Reflete o estado na URL e lê-o de volta como parâmetro.",
            ),
        ],
        "challenge": (
            "Porque mostra a página de detalhe o item antigo?",
            "Clicar do item 7 para o item 8 muda o endereço mas o ecrã continua a mostrar o item 7, e os dados carregam no OnInitializedAsync. Porquê?",
            "O componente pode ser reutilizado em vez de recriado.",
            "Passa o carregamento para o OnParametersSetAsync, que corre sempre que o parâmetro de rota muda.",
        ),
        "key_points": [
            "O @page registra uma rota para um componente.",
            "Restrições de rota como {Id:int} condicionam a coincidência.",
            "O SupplyParameterFromQuery lê a string de query.",
            "O OnParametersSetAsync recarrega quando o endereço muda.",
            "Os layouts e o NavLink constroem a moldura de navegação.",
        ],
        "questions": [
            ("O que faz @page \"/items/{Id:int}\"?", "Registra a rota e liga o Id como int", ["Cria uma ação de controlador", "Acrescenta um parâmetro de query", "Define o layout"], "A diretiva registra a rota com uma restrição, e o segmento é ligado ao parâmetro correspondente.", 0),
            ("O que acontece quando uma restrição de rota não coincide?", "Nenhuma rota coincide e o conteúdo NotFound renderiza", ["O parâmetro fica zero", "A página lança", "O valor é lido da query"], "As restrições fazem parte da coincidência, por isso /items/abc simplesmente não vai para a regra int.", 1),
            ("Como se lê um valor da string de query para um componente?", "[SupplyParameterFromQuery] numa propriedade", ["Um parâmetro com o mesmo nome do caminho", "[RouteParameter] na propriedade", "Lendo o DOM"], "Os valores de query não fazem parte do modelo do caminho, por isso são fornecidos explicitamente a partir da query.", 2),
            ("Que método de ciclo de vida volta a correr quando só o parâmetro de rota muda?", "OnParametersSetAsync", ["OnInitializedAsync", "DisposeAsync", "Só OnAfterRenderAsync"], "A instância do componente pode ser reutilizada, por isso a inicialização corre uma vez e a definição de parâmetros corre em cada navegação para ele.", 3),
            ("O que especifica o @layout?", "O componente de layout que envolve a página", ["O ficheiro CSS a carregar", "O assembly de encaminhamento", "O componente pai"], "O layout fornece a moldura, e o @layout escolhe uma alternativa ao padrão.", 1),
            ("Para que serve o NavLink?", "Uma ligação que se marca como ativa para a rota atual", ["Um botão que navega em código", "Um controlo de submissão de formulário", "Uma âncora com cache"], "O NavLink compara o URI atual com o seu href e aplica uma classe ativa, que é como os menus se destacam.", 2),
            ("Porque manter os filtros na URL?", "A vista pode ser guardada, partilhada e restaurada ao recarregar", ["Torna a query mais rápida", "Evita nova renderização", "Remove a necessidade de parâmetros"], "A URL é o estado que os utilizadores podem copiar; só em campos desaparece ao recarregar.", 3),
            ("Onde é normalmente declarado o componente Router?", "No App.razor, em volta do layout e da página", ["Em cada componente de página", "Só no Program.cs", "No pacote de CSS"], "O App.razor é a moldura raiz, por isso o Router e o seu conteúdo NotFound vivem lá.", 0),
        ],
    },
    {
        "title": "Formulários e validação",
        "description": "Edita um modelo com EditForm, mostra erros de campo e submete só quando os dados são válidos.",
        "reading": [
            "O EditForm embrulha um modelo num EditContext. O OnValidSubmit só dispara quando os validadores não encontram erros, e os componentes de entrada ligam-se a propriedades do modelo.",
            "O DataAnnotationsValidator liga os atributos [Required] e [Range] ao formulário, enquanto o ValidationMessage mostra o erro junto ao campo e o ValidationSummary os junta todos.",
        ],
        "why": "Um formulário é onde a entrada do utilizador encontra a persistência. Validar no cliente para dar retorno e no servidor para a verdade é o padrão, e o Blazor dá a primeira metade quase de graça.",
        "use_cases": [
            ("Página de definições", "Um modelo com campos obrigatórios e limites de intervalo que só grava quando é válido."),
            ("Revalidação no servidor", "As mesmas anotações são reavaliadas na API, por isso um pedido forjado continua a ser recusado."),
        ],
        "sections": [
            (
                "Um formulário validado",
                "O InputText liga a propriedade; o validador e as mensagens fazem o resto.",
                '''<EditForm Model="model" OnValidSubmit="Save">
    <DataAnnotationsValidator />
    <ValidationSummary />

    <InputText @bind-Value="model.Name" />
    <ValidationMessage For="() => model.Name" />

    <InputNumber @bind-Value="model.Price" />
    <button type="submit">Save</button>
</EditForm>

@code {
    private ItemModel model = new();

    private async Task Save() => await Repo.SaveAsync(model);
}''',
                "Nome vazio -> a submissão é bloqueada e a mensagem aparece\nEntrada válida -> o Save corre",
            ),
            (
                "Validação própria",
                "O contexto expõe o modelo e as mensagens; o callback corre em cada mudança.",
                '''private ValidationResult? Check(EditContext ctx)
{
    var m = (ItemModel)ctx.Model;
    return m.Price <= 0
        ? new ValidationResult("Price must be positive", new[] { nameof(m.Price) })
        : ValidationResult.Success;
}

// in OnInitialized
var store = new ValidationMessageStore(editContext);
editContext.OnFieldChanged += (_, e) => store.Add(...);''',
                "Um preço de 0 mostra a mensagem própria debaixo do campo",
            ),
        ],
        "mistakes": [
            (
                "Validar só no browser",
                "As anotações estão no componente, por isso qualquer chamada direta à API as salta.",
                "Repete a validação no endpoint do servidor, que é o único sítio de confiança.",
            ),
            (
                "Usar <form> em vez de <EditForm>",
                "Sem contexto, sem validação e sem evento de submissão válida, e a página recarrega.",
                "Usa EditForm para o Blazor ser dono da submissão e do ciclo de validação.",
            ),
        ],
        "challenge": (
            "Porque passa a submissão com um nome vazio?",
            "O modelo tem [Required] no Name, mas o OnValidSubmit dispara com o campo vazio. O que falta no formulário?",
            "Os atributos existem; nada os avalia.",
            "<DataAnnotationsValidator /> dentro do EditForm, que liga as anotações ao EditContext.",
        ),
        "key_points": [
            "O EditForm é dono da submissão e do ciclo de validação.",
            "O OnValidSubmit só corre quando a validação passa.",
            "O DataAnnotationsValidator ativa os atributos.",
            "O ValidationMessage mostra o erro por campo.",
            "A validação no servidor continua obrigatória.",
        ],
        "questions": [
            ("Quando corre o OnValidSubmit?", "Só quando os validadores não reportam erros", ["Em todas as submissões", "Em cada tecla", "Só depois do OnInvalidSubmit"], "O formulário valida primeiro; uma submissão inválida vai para o OnInvalidSubmit.", 0),
            ("O que liga o [Required] ao formulário?", "O componente DataAnnotationsValidator", ["O componente ValidationSummary", "O componente InputText", "A diretiva @page"], "Lê as anotações através do EditContext e registra-as como validadores dos campos.", 1),
            ("O que faz ValidationMessage For=\"() => model.Name\"?", "Mostra os erros desse campo", ["Valida o modelo todo", "Liga o campo", "Limpa os erros"], "A expressão identifica o campo, por isso a mensagem aparece junto à entrada que a causou.", 2),
            ("Porque não basta a validação no cliente?", "Um pedido forjado pode saltar a interface e chegar à API", ["Os browsers desativam a validação em produção", "Os atributos são removidos na compilação", "O Blazor não consegue ler anotações"], "O servidor é o único ponto de imposição; a cópia no cliente existe para dar retorno, não segurança.", 3),
            ("Que componente mostra todos os erros de uma vez?", "ValidationSummary", ["ValidationMessage", "EditForm", "InputText"], "O resumo junta as mensagens, normalmente no topo do formulário, enquanto o ValidationMessage é por campo.", 1),
            ("O que liga o InputNumber?", "Uma propriedade numérica com a análise certa", ["Sempre uma string", "Uma data", "Uma caixa de seleção"], "Os componentes de entrada tipados analisam e formatam o valor para o modelo manter o tipo.", 2),
            ("O que acontece quando se submete um <form> simples?", "O browser faz o post e a página recarrega", ["O Blazor valida o modelo", "O OnValidSubmit dispara", "A app mantém o estado"], "Sem EditForm a submissão é uma navegação normal do browser, que descarta o estado do circuito.", 3),
            ("Onde se registram mensagens de validação próprias?", "Num ValidationMessageStore criado a partir do EditContext", ["No pacote de CSS", "Só nos atributos do modelo", "No Program.cs"], "O armazém guarda mensagens ligadas a campos, e o formulário mostra-as durante o ciclo de validação.", 0),
        ],
    },
]
