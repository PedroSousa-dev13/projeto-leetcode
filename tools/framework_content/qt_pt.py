"""Conteudo do track Qt em pt-PT.

Espelho de qt.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "O framework C++ para interfaces de ambiente de trabalho: sinais, slots e widgets."

MODULES = [
    {
        "title": "Sinais e slots",
        "description": "Como os objetos comunicam sem conhecer a implementação uns dos outros.",
        "reading": [
            "O QObject fornece sinais e slots: um sinal anuncia que algo aconteceu, um slot é qualquer chamável que reage. O connect() liga-os, e o emissor nunca precisa de uma referência ao tipo do recetor.",
            "A macro Q_OBJECT gera o código de meta-objeto que torna isto possível, por isso uma classe com sinais tem de ser construída pelas ferramentas do Qt. A ligação pode ser desfeita, e o recetor é seguido para um objeto destruído deixar de receber.",
        ],
        "why": "Os sinais e slots são a razão pela qual uma interface Qt fica desacoplada: o botão não conhece a base de dados, e o modelo não conhece a vista. Acertar no tipo de ligação é o que torna o mesmo padrão seguro entre threads.",
        "use_cases": [
            ("Eventos de interface", "O sinal clicked de um botão chama um slot na janela."),
            ("Mudanças no modelo", "Um modelo emite dataChanged e a vista repinta só essa linha."),
        ],
        "sections": [
            (
                "Uma ligação com a sintaxe de ponteiro de função",
                "O compilador verifica as assinaturas, o que apanha uma divergência na compilação.",
                '''class Counter : public QObject {
    Q_OBJECT
public:
    explicit Counter(QObject *parent = nullptr) : QObject(parent) {}

signals:
    void changed(int value);

public slots:
    void increment() {
        ++m_value;
        emit changed(m_value);
    }

private:
    int m_value = 0;
};

connect(button, &QPushButton::clicked, counter, &Counter::increment);
connect(counter, &Counter::changed, label, [label](int v) {
    label->setText(QString::number(v));
});''',
                "Cada clique incrementa o contador e atualiza a etiqueta",
            ),
            (
                "Um sinal, vários recetores",
                "As ligações são de um para muitos; a ordem de invocação segue a ordem das ligações.",
                '''connect(slider, &QSlider::valueChanged, spin, &QSpinBox::setValue);
connect(slider, &QSlider::valueChanged, progress, &QProgressBar::setValue);''',
                "Mover o deslizador atualiza os dois widgets",
            ),
        ],
        "mistakes": [
            (
                "Esquecer o Q_OBJECT",
                "O código de meta-objeto falta, por isso o connect falha em execução com um aviso e o sinal nunca chega.",
                "Acrescenta Q_OBJECT a cada subclasse de QObject com sinais ou slots e volta a compilar.",
            ),
            (
                "Ligar um lambda com a captura errada",
                "Capturar um widget por valor copia um ponteiro que pode ficar pendente, ou captura o this para além da vida dele.",
                "Captura o que precisas por ponteiro com um objeto de contexto, para o Qt desligar quando o contexto morrer.",
            ),
        ],
        "challenge": (
            "Porque nunca corre o slot?",
            "connect(button, &QPushButton::clicked, this, &Window::save) compila e o slot nunca dispara. O que verificar primeiro?",
            "Uma ligação pode falhar em silêncio em execução.",
            "Lê o aviso no arranque: falta o Q_OBJECT na classe, ou a assinatura do sinal ou slot não coincide.",
        ),
        "key_points": [
            "O QObject fornece sinais, slots e o meta-objeto.",
            "O Q_OBJECT é obrigatório numa classe com sinais.",
            "O connect() com ponteiros de função é verificado na compilação.",
            "Uma ligação pode ter muitos recetores.",
            "Passar um objeto de contexto desliga automaticamente na destruição.",
        ],
        "questions": [
            ("O que faz um sinal?", "Anuncia um evento a todos os slots ligados", ["Chama um método fixo", "Devolve um valor a quem chama", "Arranca o ciclo de eventos"], "Um sinal é uma declaração sem implementação; o meta-objeto chama os slots ligados quando ele é emitido.", 0),
            ("Porque é precisa a macro Q_OBJECT?", "Gera o código de meta-objeto para sinais e slots", ["Torna a classe copiável", "Ativa o ciclo de eventos", "Liga o Qt Core"], "Sem ela a classe não tem meta-objeto, por isso o connect não encontra o sinal em execução.", 1),
            ("O que acontece quando o recetor é destruído?", "A ligação é removida automaticamente", ["O emit seguinte rebenta", "O slot corre num ponteiro pendente", "O emissor é apagado"], "O QObject segue o recetor, por isso um objeto destruído é desligado e uma chamada em fila é descartada.", 2),
            ("Que sintaxe apanha uma divergência de assinatura na compilação?", "A forma de connect com ponteiros de função", ["As macros SIGNAL/SLOT", "Uma procura por nome em string", "Só a forma invokeMethod"], "A forma com ponteiros é verificada pelo compilador, ao contrário das macros antigas com strings.", 3),
            ("O que faz o emit?", "Invoca os slots ligados a esse sinal", ["Enfileira uma mensagem de rede", "Cria uma thread nova", "Bloqueia até os slots terminarem"], "O emit é um marcador; o código gerado percorre as ligações e chama-as.", 1),
            ("Como ligas um lambda a um sinal?", "Passas o lambda como chamável recetor com um objeto de contexto", ["Usas SIGNAL() e SLOT()", "Subscreves o event()", "Chamas o sinal diretamente"], "O objeto de contexto liga a vida da ligação a um QObject, que é a forma segura de usar um lambda.", 2),
            ("Pode um sinal estar ligado a vários slots?", "Sim, todos os slots ligados são chamados", ["Não, só uma ligação é permitida", "Só com uma ligação em fila", "Só para o primeiro recetor"], "As ligações formam uma lista por sinal, e cada uma é invocada por ordem.", 3),
            ("Qual é a diferença entre um sinal e um slot?", "Um sinal é emitido, um slot é chamado em resposta", ["Um sinal devolve um valor, um slot não", "Um slot só pode ser uma função membro", "São a mesma coisa"], "A direção da chamada é a diferença: o emissor emite, o slot do recetor reage.", 0),
        ],
    },
    {
        "title": "Ciclo de eventos e widgets",
        "description": "O que mantém uma interface viva, como os widgets se dispõem e como se desenha.",
        "reading": [
            "O QApplication::exec arranca o ciclo de eventos: espera por eventos, entrega cada um ao objeto alvo e repinta os widgets que foram invalidados. Sem o ciclo, a janela aparece e nunca responde.",
            "Um widget é um retângulo com um pai, uma política de tamanho e um evento de desenho. Os layouts calculam a geometria, e o update() agenda um repintar em vez de desenhar logo.",
        ],
        "why": "Uma janela congelada é o erro clássico do Qt: trabalho que bloqueia o ciclo, ou um widget desenhado diretamente em vez de pelo update(). Conhecer o ciclo explica os dois sintomas.",
        "use_cases": [
            ("Interface responsiva", "Trabalho longo vai para um trabalhador para o ciclo continuar a tratar cliques."),
            ("Desenho próprio", "O paintEvent com QPainter desenha o conteúdo do widget quando é preciso."),
        ],
        "sections": [
            (
                "Uma aplicação mínima",
                "O main cria a app, constrói a janela e entrega o controlo ao ciclo.",
                '''#include <QApplication>
#include <QLabel>

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);
    QLabel label("Hello Qt");
    label.show();
    return app.exec();
}''',
                "Aparece uma janela que responde até ser fechada",
            ),
            (
                "Agendar trabalho no ciclo",
                "O callback do temporizador corre no ciclo, por isso a interface nunca fica bloqueada por um sleep.",
                '''QTimer::singleShot(0, this, [this] {
    statusLabel->setText("Ready");
});

connect(&m_timer, &QTimer::timeout, this, &Window::refresh);
m_timer.start(1000);''',
                "A etiqueta atualiza na iteração seguinte do ciclo, não dentro do construtor",
            ),
        ],
        "mistakes": [
            (
                "Fazer trabalho longo num slot",
                "O ciclo de eventos não pode entregar nem repintar até o slot retornar, por isso a janela congela.",
                "Passa o trabalho para uma thread de trabalho ou divide-o em pedaços agendados no ciclo.",
            ),
            (
                "Chamar o paintEvent diretamente",
                "Desenhar fora de um evento de desenho usa o armazenamento errado e produz artefactos.",
                "Chama update() e deixa o ciclo entregar o evento de desenho.",
            ),
        ],
        "challenge": (
            "Porque fica a janela branca enquanto trabalha?",
            "Um slot lê um ficheiro grande e a janela deixa de repintar até terminar. Porquê, e qual é a correção mais barata?",
            "O ciclo está bloqueado; o desenho também é entregue pelo ciclo.",
            "Passa a leitura para uma thread de trabalho, ou processa-a em pedaços com um temporizador, para o ciclo ficar livre.",
        ),
        "key_points": [
            "O exec corre o ciclo de eventos.",
            "Os eventos são entregues ao objeto alvo.",
            "O update() agenda um evento de desenho.",
            "Trabalho longo num slot congela a interface.",
            "Os temporizadores são entregues pelo ciclo.",
        ],
        "questions": [
            ("O que faz o QApplication::exec?", "Corre o ciclo de eventos até a app sair", ["Mostra a janela principal", "Compila os ficheiros de interface", "Cria os widgets"], "Processa eventos e devolve o código de saída quando o quit é chamado.", 0),
            ("O que faz o QWidget::update()?", "Agenda um repintar para a iteração seguinte do ciclo", ["Repinta de imediato", "Redimensiona o widget", "Apaga o widget"], "O evento de desenho é entregue pelo ciclo, que junta várias atualizações numa só.", 1),
            ("Porque congela a janela com um slot longo?", "O ciclo não pode entregar eventos nem repintar até ele retornar", ["O slot toma um mutex", "O CPU é lento demais", "A janela está escondida"], "Uma thread de interface ocupada não processa entrada nem desenha, o que o utilizador vê como congelamento.", 2),
            ("Para que serve o pai de um widget?", "Posse e geometria: o pai apaga o filho e posiciona-o", ["Só para afinidade de thread", "Para ligar sinais", "Só para herança de estilo"], "A árvore pai-filho gere a destruição e o sistema de coordenadas.", 3),
            ("Para que serve um layout?", "Calcula a geometria dos filhos quando o widget redimensiona", ["Desenha os widgets", "É dono dos widgets", "Trata dos sinais"], "Um layout substitui as coordenadas manuais e reage a mudanças de tamanho e a dicas de tamanho.", 1),
            ("O que controla uma política de tamanho?", "Como um widget cresce ou encolhe dentro de um layout", ["O tamanho da fonte", "O pai", "A ordem de desenho"], "As políticas expanding, fixed e preferred decidem como o espaço extra é distribuído.", 2),
            ("Como é disparado um evento de desenho?", "Pelo update(), por um evento de exposição ou por um redimensionamento", ["Só por uma chamada direta", "Por um sinal", "Só pelo ciclo no arranque"], "O sistema de janelas e o update() invalidam a região, e o ciclo entrega o evento de desenho.", 3),
            ("O que provoca o QLabel::setText?", "Uma atualização da geometria da etiqueta e um repintar", ["Um desenho imediato", "Uma janela nova", "Um reinício do ciclo de eventos"], "O widget invalida-se e o ciclo repinta no momento certo.", 0),
        ],
    },
    {
        "title": "Layouts e modelos de itens",
        "description": "Partilha espaço com layouts e mostra dados por um QAbstractItemModel em vez de um widget por linha.",
        "reading": [
            "Os layouts distribuem o espaço conforme as dicas e as políticas de tamanho. Aninhar um QVBoxLayout dentro de um QHBoxLayout é como se constrói um formulário com um editor que cresce e uma barra lateral fixa.",
            "A arquitetura modelo/vista mantém os dados fora do widget. Um QAbstractTableModel implementa rowCount, columnCount e data, e o QTableView pede o que está visível em vez de guardar um widget por linha.",
        ],
        "why": "Um QTableWidget com dez mil itens é lento e gasta memória, enquanto os mesmos dados num modelo deslizam sem esforço. Saber onde vivem os dados é o que faz uma app Qt escalar.",
        "use_cases": [
            ("Diálogos de definições", "Um layout de formulário mantém etiquetas e campos alinhados em todas as plataformas."),
            ("Tabelas grandes", "Um modelo com um QSortFilterProxyModel ordena e filtra sem copiar."),
        ],
        "sections": [
            (
                "Um layout com uma área que cresce",
                "Os fatores de alongamento decidem para onde vai o espaço extra.",
                '''auto *layout = new QHBoxLayout;
layout->addWidget(sidebar);          // fixed width
layout->addWidget(editor, 1);        // takes the remaining space
sidebar->setSizePolicy(QSizePolicy::Fixed, QSizePolicy::Expanding);
setLayout(layout);''',
                "Redimensionar a janela faz crescer o editor e mantém a barra lateral na sua largura",
            ),
            (
                "Um modelo de tabela",
                "A vista pede células; o modelo responde do seu próprio contentor.",
                '''class ItemModel : public QAbstractTableModel {
public:
    int rowCount(const QModelIndex & = {}) const override { return m_rows.size(); }
    int columnCount(const QModelIndex & = {}) const override { return 2; }

    QVariant data(const QModelIndex &index, int role) const override {
        if (role != Qt::DisplayRole) return {};
        const auto &row = m_rows.at(index.row());
        return index.column() == 0 ? row.name : row.price;
    }

    void append(const Item &item) {
        beginInsertRows({}, m_rows.size(), m_rows.size());
        m_rows.append(item);
        endInsertRows();
    }

private:
    QVector<Item> m_rows;
};''',
                "Acrescentar uma linha notifica a vista, que repinta só a linha nova",
            ),
        ],
        "mistakes": [
            (
                "Mudar os dados do modelo sem as chamadas begin/end",
                "A vista não é avisada da mudança, por isso mostra linhas antigas ou rebenta na deslocação seguinte.",
                "Envolve inserções, remoções e reposições nos métodos begin/end correspondentes, ou emite dataChanged.",
            ),
            (
                "Usar QTableWidget para um conjunto grande e dinâmico",
                "Um widget por célula custa memória e anula a virtualização da vista.",
                "Usa QTableView com um modelo, para só as células visíveis serem desenhadas.",
            ),
        ],
        "challenge": (
            "Porque fica a tabela vazia depois de acrescentar?",
            "Uma linha é acrescentada ao vetor e a tabela continua vazia. O que falta?",
            "A vista só reage a notificações.",
            "beginInsertRows e endInsertRows em volta da mutação, ou o modelo tem de emitir os sinais certos.",
        ),
        "key_points": [
            "Os layouts calculam a geometria a partir de dicas e políticas.",
            "Os fatores de alongamento distribuem o espaço extra.",
            "Um modelo expõe rowCount, columnCount e data.",
            "As chamadas begin/end mantêm a vista sincronizada.",
            "Só as células visíveis são pedidas.",
        ],
        "questions": [
            ("O que decide como um widget cresce dentro de um layout?", "A sua política de tamanho e o fator de alongamento", ["A fonte", "O pai", "A paleta"], "A política diz se o widget pode expandir, e o fator de alongamento reparte o espaço.", 0),
            ("Que métodos tem um QAbstractTableModel de implementar?", "rowCount, columnCount e data", ["paintEvent e resizeEvent", "insert e remove", "show e hide"], "A vista chama-os para saber a forma e o conteúdo.", 1),
            ("O que tem de envolver uma inserção no modelo?", "beginInsertRows e endInsertRows", ["update e repaint", "connect e disconnect", "lock e unlock"], "O par diz à vista o intervalo que vai mudar, para ela atualizar o seu estado corretamente.", 2),
            ("Que papel usa uma vista de tabela para o texto mostrado?", "Qt::DisplayRole", ["Qt::ToolTipRole", "Qt::CheckStateRole", "Qt::SizeHintRole"], "O data() devolve o texto para o DisplayRole, enquanto outros papéis fornecem decoração, cor ou dicas.", 3),
            ("Porque é o QTableView melhor do que o QTableWidget para dados grandes?", "Só pede ao modelo as células visíveis", ["Desenha com um pincel mais rápido", "Guarda as linhas numa base de dados", "Evita layouts"], "A virtualização mantém o custo de memória e desenho proporcional ao ecrã, não ao conjunto de dados.", 1),
            ("O que acrescenta um QSortFilterProxyModel?", "Ordenação e filtragem sobre um modelo de origem", ["Uma ligação à base de dados", "Uma segunda janela", "Uma cache de desenho"], "Fica entre a vista e o modelo e expõe uma vista reordenada e filtrada sem mudar os dados.", 2),
            ("O que acontece quando um modelo emite dataChanged?", "A vista repinta as células afetadas", ["O modelo é reconstruído", "A vista fecha", "Os dados são gravados"], "O sinal leva o intervalo e os papéis, por isso o repintar fica limitado ao que mudou.", 3),
            ("Qual é o objetivo de aninhar layouts?", "Compor formulários complexos a partir de peças simples", ["Melhorar o desempenho do desenho", "Partilhar widgets entre janelas", "Substituir o modelo"], "Cada layout resolve um eixo ou uma região, e a combinação fica legível.", 0),
        ],
    },
    {
        "title": "Threads e ligações em fila",
        "description": "Tira o trabalho da thread da interface e devolve os resultados pelo ciclo de eventos.",
        "reading": [
            "Os widgets pertencem à thread da interface. O trabalho que bloqueia vai para um QThread, normalmente movendo um QObject trabalhador com moveToThread, para os slots do trabalhador correrem nessa thread.",
            "Um sinal emitido numa thread para um slot noutra usa automaticamente uma ligação em fila: os argumentos são copiados para um evento e entregues quando o ciclo do recetor corre. As ligações diretas correm na thread do emissor.",
        ],
        "why": "A regra é simples e constantemente quebrada: nenhum widget é tocado fora da thread da interface, e nenhuma chamada longa corre nela. As ligações em fila são a forma suportada de atravessar a fronteira em segurança.",
        "use_cases": [
            ("Processamento de ficheiros", "Um trabalhador lê e analisa enquanto a janela continua responsiva."),
            ("Clientes de rede", "Um trabalhador é dono de um socket e reporta resultados à interface."),
        ],
        "sections": [
            (
                "Um trabalhador na sua própria thread",
                "O trabalhador não tem pai, é movido para a thread e comunica por sinais.",
                '''class Worker : public QObject {
    Q_OBJECT
public slots:
    void process(const QString &path) {
        const auto result = heavyParse(path);
        emit finished(result);
    }
signals:
    void finished(const Result &result);
};

auto *thread = new QThread(this);
auto *worker = new Worker;            // no parent: it will move
worker->moveToThread(thread);
connect(thread, &QThread::finished, worker, &QObject::deleteLater);
connect(this, &Window::startWork, worker, &Worker::process);
connect(worker, &Worker::finished, this, &Window::showResult);
thread->start();

emit startWork(path);''',
                "O process corre na thread do trabalhador; o showResult corre na thread da interface",
            ),
            (
                "Escolher o tipo de ligação",
                "O Auto escolhe em fila entre threads; uma ligação direta correria o slot na thread do emissor.",
                '''connect(worker, &Worker::finished, this, &Window::showResult,
        Qt::QueuedConnection);   // explicit, never touches widgets from the worker''',
                "O slot é invocado pelo ciclo de eventos da thread da interface",
            ),
        ],
        "mistakes": [
            (
                "Subclassar QThread e pôr o trabalho no run()",
                "O objeto da thread vive na thread que o criou, por isso os seus slots e filhos não se comportam como esperado.",
                "Usa um QObject trabalhador movido para um QThread simples e comunica por sinais.",
            ),
            (
                "Tocar num widget a partir de um trabalhador",
                "Os widgets do Qt não são seguros entre threads, e a falha é um crash ou um desenho corrompido.",
                "Envia o resultado por sinal e atualiza o widget num slot na thread da interface.",
            ),
        ],
        "challenge": (
            "Porque chega o resultado na thread errada?",
            "Um sinal do trabalhador está ligado com Qt::DirectConnection e o slot atualiza uma etiqueta. O que está errado?",
            "O tipo de ligação decide a thread.",
            "Uma ligação direta corre o slot na thread do trabalhador; usa Auto ou Queued para a thread da interface o executar.",
        ),
        "key_points": [
            "Os widgets só na thread da interface.",
            "O moveToThread mais sinais é o padrão habitual de trabalhador.",
            "O Auto passa a em fila entre threads.",
            "Os argumentos são copiados numa chamada em fila.",
            "Não dês pai a um trabalhador que vais mover.",
        ],
        "questions": [
            ("Que thread pode tocar num QWidget?", "A thread da interface", ["A thread do trabalhador", "Qualquer thread com um lock", "A thread que criou o pai"], "Os widgets não são seguros entre threads, por isso as atualizações têm de ser entregues pelo ciclo de eventos.", 0),
            ("O que muda o moveToThread?", "A afinidade de thread do objeto e dos seus slots", ["O pai do objeto", "A thread da interface", "O tipo de ligação dos sinais existentes"], "Depois da mudança, o tratamento de eventos e os slots em fila do objeto correm na thread alvo.", 1),
            ("Que tipo de ligação é usado entre threads com Auto?", "Em fila", ["Direta", "Sempre BlockingQueued", "Unique"], "O Auto verifica a afinidade de thread e põe a chamada em fila quando as threads diferem.", 2),
            ("Porque não pode um trabalhador ter pai antes do moveToThread?", "Um objeto com pai não pode ser movido para outra thread", ["O pai apaga-o logo", "Perde os sinais", "Corre na thread da interface de qualquer forma"], "A relação pai-filho liga o objeto a uma thread, por isso a mudança falha.", 3),
            ("O que acontece aos argumentos de uma chamada em fila?", "São copiados para o evento", ["São passados por referência", "São ignorados", "São serializados para o disco"], "A cópia é o que torna a chamada segura depois de a função emissora retornar.", 1),
            ("Como se apaga um trabalhador depois de a thread terminar?", "Ligas QThread::finished ao deleteLater", ["Apagas no slot", "Deixas a thread ser dona", "Chamas delete de outra thread"], "O deleteLater agenda a destruição na thread do trabalhador, que é o momento seguro.", 2),
            ("O que faz o BlockingQueuedConnection?", "Põe a chamada em fila e espera que termine", ["Chama diretamente", "Salta o ciclo de eventos", "Põe em fila sem esperar"], "Bloqueia quem chama até o recetor correr o slot, o que dá impasse se ambos forem a mesma thread.", 3),
            ("Porque não pode uma tarefa longa ficar na thread da interface?", "Bloqueia o ciclo de eventos e congela a janela", ["Usa memória demais", "Parte os sinais", "Desativa os temporizadores"], "A entrada e o desenho são entregues pelo ciclo, por isso a janela não pode responder enquanto ele está ocupado.", 0),
        ],
    },
    {
        "title": "CMake, recursos e distribuição",
        "description": "Compila a app com CMake, embebe ficheiros como recursos e envia as bibliotecas certas.",
        "reading": [
            "Os projetos Qt 6 usam CMake: find_package(Qt6 COMPONENTS Widgets), qt_standard_project_setup e qt_add_executable. O compilador de meta-objetos e o de recursos correm como parte da compilação.",
            "O sistema de recursos embebe ficheiros no binário sob o prefixo :/, por isso ícones e QML estão disponíveis sem um passo de instalação. A distribuição copia as bibliotecas e plugins do Qt para junto do executável com windeployqt, macdeployqt ou linuxdeploy.",
        ],
        "why": "Uma app que corre da pasta de compilação mas não noutra máquina é quase sempre um plugin em falta ou um caminho que apontava para a árvore de código. A compilação e a distribuição fazem parte do produto.",
        "use_cases": [
            ("Ícones e traduções", "Um ficheiro .qrc embebe-os e o código carrega :/icons/save.svg."),
            ("Distribuição em Windows", "O windeployqt copia as DLL e o plugin de plataforma para a pasta."),
        ],
        "sections": [
            (
                "Um CMakeLists para uma app de widgets",
                "O qt_standard_project_setup ativa as ferramentas automáticas; o alvo lista as fontes.",
                '''cmake_minimum_required(VERSION 3.21)
project(notes LANGUAGES CXX)

find_package(Qt6 REQUIRED COMPONENTS Widgets)
qt_standard_project_setup()

qt_add_executable(notes
    main.cpp
    mainwindow.cpp
    mainwindow.h
)

target_link_libraries(notes PRIVATE Qt6::Widgets)''',
                "cmake --build build produz notes.exe com o código de meta-objeto gerado",
            ),
            (
                "Recursos embebidos",
                "O alias é o caminho usado no código, independente da disposição no disco.",
                '''<!-- resources.qrc -->
<RCC>
  <qresource prefix="/">
    <file alias="icons/save.svg">assets/save.svg</file>
  </qresource>
</RCC>

<!-- code -->
QIcon icon(":/icons/save.svg");''',
                "O ícone carrega mesmo quando a pasta de recursos não é enviada",
            ),
        ],
        "mistakes": [
            (
                "Carregar recursos com um caminho relativo do sistema de ficheiros",
                "O caminho depende do diretório de trabalho, por isso a app falha quando é lançada de outro sítio.",
                "Embebe o ficheiro como recurso ou resolve-o a partir de QCoreApplication::applicationDirPath.",
            ),
            (
                "Enviar o executável sem o plugin de plataforma",
                "A app arranca e reporta logo que não conseguiu carregar o plugin de plataforma.",
                "Corre a ferramenta de distribuição para a plataforma alvo, que copia também os plugins.",
            ),
        ],
        "challenge": (
            "Porque falha na outra máquina?",
            "A app corre na máquina de compilação e noutra mostra \"could not find the Qt platform plugin windows\". O que falta?",
            "Os plugins vivem junto da instalação do Qt, não junto do exe.",
            "Corre o windeployqt na compilação de release, que copia o plugin de plataforma e as DLL necessárias.",
        ),
        "key_points": [
            "O Qt 6 compila com CMake e find_package(Qt6).",
            "O qt_add_executable trata do alvo executável.",
            "O compilador de meta-objetos corre como parte da compilação.",
            "Os recursos são embebidos sob o prefixo :/.",
            "A distribuição copia as bibliotecas e os plugins.",
        ],
        "questions": [
            ("Que chamada CMake encontra os módulos do Qt?", "find_package(Qt6 REQUIRED COMPONENTS Widgets)", ["include(Qt)", "link_libraries(Qt)", "add_subdirectory(qt)"], "O pacote fornece os alvos importados como Qt6::Widgets contra os quais o executável se liga.", 0),
            ("O que gera o código de meta-objeto?", "O compilador de meta-objetos, corrido pela compilação", ["O linker", "O compilador de recursos", "A aplicação no arranque"], "O AUTOMOC, ativado pelo qt_standard_project_setup, varre os cabeçalhos e compila os ficheiros gerados.", 1),
            ("Como se referencia um recurso embebido no código?", "Com o prefixo :/", ["Com um caminho relativo", "Só com file:///", "Com qrc:/// em todas as plataformas"], "O sistema de recursos monta os ficheiros sob :, por isso o caminho é independente do diretório de trabalho.", 2),
            ("Que ferramenta distribui uma app Qt em Windows?", "windeployqt", ["macdeployqt", "linuxdeploy", "Só cmake --install"], "Copia as DLL, os plugins e as traduções para junto do executável.", 3),
            ("Porque para a app a falta do plugin de plataforma?", "O Qt não pode criar uma janela sem a integração de plataforma", ["O binário está corrompido", "Faltam os recursos", "A versão do compilador está errada"], "O plugin qwindows é o que fala com o sistema operativo, por isso o Qt aborta com essa mensagem.", 1),
            ("Qual é a vantagem de embeder recursos?", "Sem ficheiros externos e sem problemas de caminho em execução", ["Binários mais pequenos", "Compilação mais rápida", "Tradução automática"], "Os dados viajam dentro do binário, o que remove uma classe de falhas de distribuição.", 2),
            ("O que faz target_link_libraries(notes PRIVATE Qt6::Widgets)?", "Acrescenta os caminhos de inclusão e as bibliotecas do módulo", ["Copia as DLL", "Corre a app", "Gera os ficheiros moc"], "O alvo importado traz tudo o que o compilador e o linker precisam para esse módulo.", 3),
            ("Porque compilar em Release para distribuir?", "Está otimizado e não depende do runtime de depuração", ["Compila mais depressa", "Inclui as fontes", "Desativa os plugins"], "Uma compilação de depuração depende do runtime de depuração, que a máquina alvo normalmente não tem.", 0),
        ],
    },
]
