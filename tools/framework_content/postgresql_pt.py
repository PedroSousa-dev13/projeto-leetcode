"""Conteudo do track PostgreSQL em pt-PT.

Espelho de postgresql.py: mesmos modulos, mesma ordem, mesmos ids. As 12 perguntas
de recapitulacao sao geradas a partir DESTE texto pelo build-framework-modules.py.
"""

TAGLINE = "A base de dados relacional por trás da maioria das aplicações."

MODULES = [
    {
        "title": "Consultas que respondem a perguntas",
        "description": "SELECT, WHERE, ORDER BY e as regras de NULL que surpreendem toda a gente.",
        "reading": [
            "Uma consulta exprime uma pergunta: que linhas (WHERE), que colunas (a lista de seleção), por que ordem (ORDER BY) e quantas (LIMIT). A base de dados decide como responder, e é por isso que a mesma pergunta pode ser rápida ou lenta.",
            "O NULL não é um valor: é a ausência de um. Qualquer comparação com NULL dá desconhecido, por isso uma cláusula WHERE descarta essas linhas e IS NULL é a única forma de as testar.",
        ],
        "why": "Quase todos os relatórios errados vêm de um filtro que descartou linhas NULL em silêncio ou de um ORDER BY que não era determinístico. Ler uma consulta como pergunta, não como receita, é o hábito que evita os dois.",
        "use_cases": [
            ("Relatórios", "Uma lista filtrada, ordenada e limitada é a forma da maioria dos ecrãs."),
            ("Contagens", "Um COUNT com o filtro certo responde a «quantos» sem carregar as linhas."),
        ],
        "sections": [
            (
                "Filtrar, ordenar, limitar",
                "Só as colunas listadas viajam, na ordem pedida, e o limite limita o trabalho.",
                """SELECT id, name, price
FROM items
WHERE price > 10 AND name IS NOT NULL
ORDER BY price DESC, id
LIMIT 20;""",
                " id | name  | price\n----+-------+-------\n  7 | bolt  | 12.50\n  3 | nut   | 11.00\n(2 rows)",
            ),
            (
                "NULL nas comparações",
                "A comparação é desconhecida, por isso a linha não é devolvida.",
                """SELECT count(*) FROM items WHERE price <> 10;  -- 8
SELECT count(*) FROM items WHERE price = 10;   -- 1
SELECT count(*) FROM items WHERE price IS NULL; -- 2
SELECT count(*) FROM items;                     -- 11""",
                "8 + 1 + 2 = 11: as linhas NULL não coincidem com <> nem com =",
            ),
        ],
        "mistakes": [
            (
                "Filtrar com != e esquecer o NULL",
                "price != 10 exclui as linhas em que price é NULL, que muitas vezes são as que querias incluir.",
                "Escreve (price <> 10 OR price IS NULL) quando a ausência também conta.",
            ),
            (
                "Ordenar só por uma coluna não única",
                "Duas linhas com o mesmo preço podem trocar entre execuções, por isso a paginação repete ou salta linhas.",
                "Acrescenta um critério de desempate, como a chave primária, para a ordem ser total.",
            ),
        ],
        "challenge": (
            "Porque falta uma linha?",
            "SELECT * FROM items WHERE status <> 'archived' devolve 40 de 45 linhas, e 5 linhas têm status NULL. O que aconteceu?",
            "As linhas NULL são desconhecidas, não diferentes.",
            "A comparação com NULL é desconhecida, por isso essas linhas são excluídas; acrescenta OR status IS NULL para as incluir.",
        ),
        "key_points": [
            "O WHERE filtra linhas, o ORDER BY ordena-as, o LIMIT limita-as.",
            "As comparações com NULL dão desconhecido, nunca verdadeiro.",
            "O IS NULL é o único teste de ausência.",
            "O COUNT(*) conta linhas; o COUNT(col) salta os NULL.",
            "Uma ordem total precisa de um critério de desempate.",
        ],
        "questions": [
            ("O que faz WHERE price <> 10 com um price NULL?", "Exclui a linha, porque a comparação é desconhecida", ["Inclui a linha", "Dá um erro", "Trata o NULL como zero"], "O SQL usa lógica de três valores, por isso uma comparação com NULL é desconhecida e a linha é filtrada.", 0),
            ("Como testas que uma coluna está vazia?", "col IS NULL", ["col = NULL", "col == NULL", "Só ISNULL(col)"], "A igualdade com NULL nunca é verdadeira, por isso o predicado dedicado é o único teste correto.", 1),
            ("Qual é a diferença entre COUNT(*) e COUNT(col)?", "O COUNT(col) ignora os valores NULL", ["São idênticos", "O COUNT(*) ignora duplicados", "O COUNT(col) conta valores distintos"], "O COUNT(*) conta linhas enquanto o COUNT(col) conta as linhas em que a coluna não é NULL.", 2),
            ("Porque acrescentar a chave primária ao ORDER BY?", "Torna a ordem total, por isso a paginação é estável", ["Torna a consulta mais rápida", "Remove duplicados", "Põe os NULL primeiro"], "Sem um desempate único, linhas com valores de ordenação iguais podem aparecer em qualquer ordem.", 3),
            ("Que cláusula limita o número de linhas devolvidas?", "LIMIT", ["WHERE", "HAVING", "Só OFFSET"], "O LIMIT limita o resultado; o OFFSET salta linhas e costuma andar com ele.", 1),
            ("O que faz ORDER BY price DESC, id?", "Ordena por preço descendente e desempata pelo id", ["Ordena pelo id primeiro", "Remove os duplicados", "Agrupa por preço"], "A segunda chave só decide quando a primeira é igual, e é isso que torna a ordem determinística.", 2),
            ("O que remove o SELECT DISTINCT?", "Linhas duplicadas no resultado", ["Valores NULL", "Linhas sem chave primária", "Índices duplicados"], "O DISTINCT compara a linha selecionada toda, por isso duas linhas que difiram em qualquer coluna ficam ambas.", 3),
            ("Porque é o SELECT * um mau hábito nas consultas da aplicação?", "Transfere colunas que ninguém usa e parte quando a tabela muda", ["É SQL inválido", "Ignora a cláusula WHERE", "Desativa os índices"], "Nomear as colunas mantém o payload pequeno e o resultado estável perante mudanças de esquema.", 0),
        ],
    },
    {
        "title": "Junções e agregação",
        "description": "Combina tabelas, agrupa linhas e filtra grupos sem contar mal.",
        "reading": [
            "Uma junção combina linhas de duas tabelas por uma condição. O INNER mantém só as coincidências, o LEFT mantém todas as linhas da esquerda e preenche as colunas da direita em falta com NULL, e o sítio do filtro decide se ele se comporta como uma junção interna.",
            "O GROUP BY junta linhas em grupos, as funções de agregação calculam um valor por grupo, e o HAVING filtra os grupos depois da agregação, ao contrário do WHERE, que filtra linhas antes.",
        ],
        "why": "A agregação é onde os relatórios erram de forma subtil: uma junção que multiplica linhas inflaciona um SUM, e um WHERE na tabela da direita transforma um LEFT join num interno. Ambos produzem números plausíveis que estão simplesmente errados.",
        "use_cases": [
            ("Totais por categoria", "O GROUP BY com SUM responde à pergunta do painel numa só consulta."),
            ("Linhas sem filhos", "Um LEFT join mais IS NULL encontra os pais sem filhos."),
        ],
        "sections": [
            (
                "LEFT join e a armadilha do filtro",
                "A condição na tabela da direita pertence à junção, não ao WHERE.",
                """-- keeps categories with no items
SELECT c.name, count(i.id) AS items
FROM categories c
LEFT JOIN items i ON i.category_id = c.id
GROUP BY c.name
ORDER BY items DESC;

-- turns it into an inner join
SELECT c.name, count(i.id)
FROM categories c
LEFT JOIN items i ON i.category_id = c.id
WHERE i.price > 0
GROUP BY c.name;""",
                "A primeira consulta devolve todas as categorias, com 0 nas vazias\nA segunda descarta as categorias sem itens",
            ),
            (
                "O HAVING filtra grupos",
                "O WHERE não vê a agregação; o HAVING corre depois do agrupamento.",
                """SELECT category_id, sum(price) AS total
FROM items
WHERE price IS NOT NULL
GROUP BY category_id
HAVING sum(price) > 100
ORDER BY total DESC;""",
                " category_id | total\n-------------+--------\n           3 | 250.00\n(1 row)",
            ),
        ],
        "mistakes": [
            (
                "Juntar duas tabelas de um para muitos e somar",
                "A junção multiplica as linhas, por isso o SUM conta cada valor do pai uma vez por filho.",
                "Agrega numa subconsulta ou numa CTE e junta os resultados já agregados.",
            ),
            (
                "Pôr uma condição da tabela da direita no WHERE depois de um LEFT join",
                "As linhas NULL falham a condição e a junção externa passa a interna.",
                "Passa a condição para a cláusula ON, ou usa uma subconsulta.",
            ),
        ],
        "challenge": (
            "Porque está o total duplicado?",
            "Uma encomenda tem 3 itens e 2 pagamentos. Uma consulta junta as duas e soma os totais das linhas; o resultado é o dobro do valor real. Qual é a causa?",
            "A junção produz 3 x 2 linhas por encomenda.",
            "As duas junções de um para muitos multiplicam; agrega cada tabela à parte e depois junta as agregações.",
        ),
        "key_points": [
            "O INNER mantém coincidências; o LEFT mantém todas as linhas da esquerda.",
            "Um filtro da tabela da direita no WHERE mata um LEFT join.",
            "O GROUP BY define os grupos, o HAVING filtra-os.",
            "Uma junção de duas tabelas de um para muitos multiplica linhas.",
            "Agrega primeiro, junta depois, quando os totais têm de estar certos.",
        ],
        "questions": [
            ("Que junção mantém linhas da tabela da esquerda sem coincidência?", "LEFT JOIN", ["INNER JOIN", "CROSS JOIN", "Só FULL JOIN"], "O LEFT JOIN preenche as colunas da direita em falta com NULL, e é por isso que o IS NULL encontra os pais sem par.", 0),
            ("Onde pertence uma condição na tabela da direita de um LEFT join para manter as linhas sem par?", "Na cláusula ON", ["No WHERE", "No HAVING", "No ORDER BY"], "Uma condição no WHERE é aplicada depois da junção e rejeita as linhas NULL, por isso a junção externa passa a interna.", 1),
            ("O que filtra o HAVING?", "Grupos, depois da agregação", ["Linhas, antes da agregação", "Colunas", "Índices"], "O WHERE vê linhas individuais; o HAVING vê o resultado agregado de cada grupo.", 2),
            ("Porque pode juntar duas tabelas de um para muitos inflacionar um SUM?", "A junção multiplica as linhas antes da agregação", ["O SUM não é associativo", "As colunas não têm índice", "Os valores NULL são contados"], "Cada linha da esquerda aparece uma vez por linha correspondente da direita, por isso a agregação vê duplicados.", 3),
            ("O que devolve count(i.id) para uma categoria sem itens num LEFT join?", "0", ["NULL", "1", "Uma linha duplicada"], "A contagem da coluna ignora NULL, e o lado direito sem par é todo NULL.", 1),
            ("Que agregação conta clientes distintos?", "count(DISTINCT customer_id)", ["count(customer_id)", "sum(customer_id)", "max(customer_id)"], "O DISTINCT dentro da agregação remove duplicados antes de contar.", 2),
            ("O que produz um CROSS JOIN?", "Todas as combinações de linhas das duas tabelas", ["Só as linhas coincidentes", "Só as linhas sem par", "Uma linha por tabela"], "É o produto cartesiano, útil para gerar combinações e perigoso em tabelas grandes.", 3),
            ("Porque usar uma CTE antes de agregar duas tabelas?", "Cada tabela é agregada sem ser multiplicada pela outra", ["As CTE são mais rápidas do que as junções", "As CTE não podem ser juntadas", "Remove os NULL automaticamente"], "Agregar antes mantém o grão de cada resultado, por isso a junção final não duplica valores.", 0),
        ],
    },
    {
        "title": "Esquema, restrições e migrações",
        "description": "Desenha tabelas que recusam dados maus e evolui-as sem paragens.",
        "reading": [
            "O esquema é a primeira linha da integridade: NOT NULL, UNIQUE, PRIMARY KEY, FOREIGN KEY e CHECK recusam dados maus antes de qualquer código da aplicação correr. Uma chave primária dá também à tabela a sua identidade para as junções.",
            "As migrações são ficheiros SQL versionados aplicados por ordem. O PostgreSQL corre DDL dentro de uma transação, por isso uma migração falhada reverte com limpeza, mas algumas operações ainda exigem cuidado numa tabela em uso.",
        ],
        "why": "Uma restrição em falta é um erro que escreve linhas más durante meses. Acrescentá-la depois obriga a limpar os dados primeiro, por isso o momento mais barato de impor uma regra é quando a coluna é criada.",
        "use_cases": [
            ("Dinheiro e contagens", "CHECK (price >= 0) trava um valor negativo na origem."),
            ("Integridade referencial", "Uma chave estrangeira impede um item de apontar para uma categoria apagada."),
        ],
        "sections": [
            (
                "Uma tabela com as suas regras",
                "Cada restrição é imposta pela base de dados, não por quem chama.",
                """CREATE TABLE items (
    id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name      text        NOT NULL CHECK (length(name) > 0),
    price     numeric(10,2) NOT NULL CHECK (price >= 0),
    category_id bigint    REFERENCES categories(id) ON DELETE RESTRICT,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE UNIQUE INDEX items_name_unique ON items (lower(name));""",
                "INSERT de um name NULL -> null value in column \"name\" violates not-null constraint\nINSERT de um preço negativo -> violates check constraint \"items_price_check\"",
            ),
            (
                "Uma migração que acrescenta uma coluna em segurança",
                "A coluna começa anulável, é preenchida em lotes, e só depois a restrição é acrescentada.",
                """ALTER TABLE items ADD COLUMN sku text;

UPDATE items SET sku = 'legacy-' || id WHERE sku IS NULL;

ALTER TABLE items ALTER COLUMN sku SET NOT NULL;
CREATE UNIQUE INDEX CONCURRENTLY items_sku_key ON items (sku);""",
                "Sem bloqueio longo em items: o índice é construído sem bloquear escritas",
            ),
        ],
        "mistakes": [
            (
                "Guardar um estado como texto livre",
                "Os erros de escrita criam estados novos que nenhuma consulta espera.",
                "Usa um CHECK ou um tipo enum e valida na fronteira.",
            ),
            (
                "Acrescentar uma coluna NOT NULL sem valor por omissão numa tabela grande",
                "A migração reescreve a tabela e mantém um bloqueio durante o tempo todo.",
                "Acrescenta-a anulável, preenche em lotes, e depois define a restrição.",
            ),
        ],
        "challenge": (
            "Que restrição apanha o erro?",
            "Uma aplicação escreve uma encomenda com quantidade 0 e a fatura não mostra nada. Onde deve viver a regra?",
            "A validação da aplicação pode ser saltada.",
            "Um CHECK (quantity > 0) na tabela, com a validação da aplicação como mensagem amigável por cima.",
        ),
        "key_points": [
            "As restrições impõem integridade na base de dados.",
            "Uma chave primária identifica uma linha; uma chave estrangeira liga tabelas.",
            "O ON DELETE decide o que acontece aos filhos.",
            "O DDL corre numa transação no PostgreSQL.",
            "O CREATE INDEX CONCURRENTLY evita bloquear escritas.",
        ],
        "questions": [
            ("O que garante uma FOREIGN KEY?", "Que a linha referida existe, ou a escrita é recusada", ["Que a junção é mais rápida", "Que a coluna é única", "Que a tabela está ordenada"], "A restrição verifica a linha pai no insert e no update, e a ação no delete é escolhida com o ON DELETE.", 0),
            ("O que impede CHECK (price >= 0)?", "Valores negativos, recusados na base de dados", ["Só valores NULL", "Preços duplicados", "Preços grandes"], "A verificação corre em cada insert e update, por isso nenhum caminho de código guarda um preço negativo.", 1),
            ("O que acontece quando uma migração falha a meio?", "Reverte se o DDL estiver dentro de uma transação", ["A base de dados fica a meio", "A migração é saltada", "A tabela é apagada"], "O PostgreSQL suporta DDL transacional, por isso as instruções são tudo ou nada.", 2),
            ("Porque importa o CREATE INDEX CONCURRENTLY numa tabela em uso?", "Constrói o índice sem bloquear escritas", ["Constrói o índice mais depressa", "Cria uma restrição única", "Evita o WAL"], "A forma normal toma um bloqueio que impede escritas durante a construção.", 3),
            ("O que faz ON DELETE RESTRICT?", "Impede apagar um pai que ainda tem filhos", ["Apaga os filhos", "Põe os filhos a NULL", "Ignora a restrição"], "O RESTRICT transforma o delete num erro, o que protege os dados de uma cascata acidental.", 1),
            ("Porque acrescentar uma coluna NOT NULL primeiro como anulável?", "Evita reescrever a tabela e um bloqueio longo", ["O NOT NULL não pode ser acrescentado depois", "As colunas anuláveis são mais rápidas", "Salta a validação"], "O preenchimento acontece em lotes, e a restrição é acrescentada quando os dados estão limpos.", 2),
            ("Que tipo deve usar o dinheiro?", "numeric com uma escala fixa", ["real", "double precision", "text"], "A vírgula flutuante binária não representa cêntimos exatamente, por isso o numeric é a escolha segura.", 3),
            ("O que impõe um índice único em lower(name)?", "Unicidade sem distinguir maiúsculas", ["Só duplicados exatos", "Uma tabela ordenada", "Uma chave estrangeira"], "O índice de expressão faz a comparação sobre o valor normalizado, que é o que a restrição verifica.", 0),
        ],
    },
    {
        "title": "Índices e EXPLAIN",
        "description": "Torna as consultas rápidas e prova-o com o plano, não com um palpite.",
        "reading": [
            "Um índice é uma estrutura ordenada que deixa o planeador encontrar linhas sem varrer a tabela. O planeador escolhe entre uma varredura sequencial e uma varredura de índice com base nas estatísticas, na seletividade e no custo.",
            "O EXPLAIN ANALYZE corre a consulta e mostra o tempo e as contagens de linhas reais por nó. Um nested loop sobre um conjunto grande ou uma varredura sequencial numa coluna filtrada é o plano a dizer o que está errado.",
        ],
        "why": "Os índices são a alavanca principal da latência das consultas, e o índice errado custa nas escritas sem ajudar nas leituras. O plano é a única resposta honesta a «porque é que isto está lento».",
        "use_cases": [
            ("Procura por id", "O índice da chave primária torna a leitura de uma linha tempo constante."),
            ("Listas filtradas", "Um índice composto cobre o filtro e a ordem numa só estrutura."),
        ],
        "sections": [
            (
                "Ler um plano",
                "O tipo de varredura, as linhas estimadas e o tempo real são as três coisas a ler primeiro.",
                """EXPLAIN ANALYZE
SELECT id, name FROM items WHERE category_id = 3 ORDER BY created_at DESC LIMIT 20;

Limit  (cost=0.43..8.12 rows=20 width=28) (actual time=0.021..0.064 rows=20 loops=1)
  ->  Index Scan using items_category_created_idx on items
        (cost=0.43..392.10 rows=950 width=28) (actual time=0.019..0.058 rows=20 loops=1)
        Index Cond: (category_id = 3)
Planning Time: 0.120 ms
Execution Time: 0.081 ms""",
                "O índice composto satisfaz o filtro e a ordem, por isso só 20 linhas são lidas",
            ),
            (
                "Um índice composto na ordem certa",
                "Igualdade primeiro, depois a coluna usada para ordenar.",
                """CREATE INDEX items_category_created_idx
    ON items (category_id, created_at DESC);

-- served by the same index
SELECT id FROM items WHERE category_id = 3 ORDER BY created_at DESC LIMIT 20;

-- not served: the leading column is missing
SELECT id FROM items WHERE created_at > now() - interval '1 day';""",
                "A segunda consulta cai numa varredura sequencial ou noutro índice",
            ),
        ],
        "mistakes": [
            (
                "Indexar todas as colunas",
                "Cada índice atrasa inserts e updates e ocupa espaço, e o planeador ignora a maioria.",
                "Indexa os filtros e junções que as consultas lentas usam mesmo, e confirma com EXPLAIN.",
            ),
            (
                "Ler só o custo estimado",
                "As estimativas podem estar erradas depois de uma carga em massa; só o EXPLAIN ANALYZE mostra as linhas e o tempo reais.",
                "Compara as linhas estimadas com as reais para encontrar estatísticas velhas, e corre ANALYZE.",
            ),
        ],
        "challenge": (
            "Porque é o índice ignorado?",
            "Há um índice em email, mas WHERE lower(email) = 'a@b.c' faz uma varredura sequencial. Porquê, e o que resolve?",
            "O índice é sobre a coluna crua, a consulta filtra uma expressão.",
            "Cria um índice de expressão em lower(email), ou guarda o valor normalizado numa coluna própria.",
        ),
        "key_points": [
            "Um índice troca custo de escrita por velocidade de leitura.",
            "Os índices compostos servem as colunas iniciais.",
            "O EXPLAIN ANALYZE mostra linhas e tempo reais.",
            "Uma expressão no filtro precisa de um índice correspondente.",
            "Estatísticas velhas levam a planos maus.",
        ],
        "questions": [
            ("O que acrescenta o EXPLAIN ANALYZE ao EXPLAIN?", "Corre a consulta e mostra o tempo e as linhas reais", ["Cria os índices", "Guarda o plano em cache", "Reescreve a consulta"], "As estimativas vêm das estatísticas; os valores reais vêm da execução.", 0),
            ("Que filtro pode usar um índice em (category_id, created_at)?", "category_id = 3, e as duas colunas juntas", ["Só created_at", "Só name", "price > 10"], "Um índice composto é utilizável a partir da sua coluna inicial; uma consulta que a salta normalmente não o pode usar.", 1),
            ("Porque ignora WHERE lower(email) = ... um índice em email?", "O índice guarda o valor cru, não a expressão", ["O lower() desativa os índices em geral", "A coluna é texto", "O planeador nunca usa índices em texto"], "A expressão precisa do seu próprio índice em lower(email), ou de uma coluna que já tenha o valor normalizado.", 2),
            ("O que significa uma varredura sequencial?", "O planeador decidiu que ler a tabela toda é mais barato", ["O índice está corrompido", "A consulta é inválida", "A tabela não tem chave primária"], "Para uma fração grande das linhas, uma varredura bate o acesso aleatório por índice.", 3),
            ("Qual é o custo de acrescentar um índice?", "Inserts, updates e deletes mais lentos, mais armazenamento", ["Selects mais lentos", "Só um WAL maior", "Nada mensurável"], "Cada escrita mantém cada índice, por isso índices sem uso são custo puro.", 1),
            ("O que consegue um índice parcial como WHERE status = 'open'?", "Um índice mais pequeno para as consultas que filtram por essa condição", ["Uma restrição única", "Uma chave estrangeira", "Uma vista materializada"], "O índice cobre só as linhas que coincidem, o que o mantém pequeno e barato de manter.", 2),
            ("Porque correr ANALYZE depois de uma carga em massa?", "O planeador precisa de estatísticas novas para escolher um bom plano", ["Reconstrói os índices", "Confirma a transação", "Faz vacuum à tabela"], "Estatísticas velhas tornam as contagens estimadas erradas, o que leva à estratégia de junção errada.", 3),
            ("O que significa uma varredura só de índice?", "Todas as colunas necessárias vêm do índice, sem visitar a tabela", ["A tabela está vazia", "A consulta devolve uma linha", "O índice é único"], "Um índice de cobertura deixa o mapa de visibilidade responder à consulta só com o índice.", 0),
        ],
    },
    {
        "title": "Transações e isolamento",
        "description": "Agrupa mudanças de forma atómica e sabe o que os leitores concorrentes podem ver.",
        "reading": [
            "Uma transação agrupa instruções: o COMMIT torna-as visíveis em conjunto e o ROLLBACK descarta-as. O PostgreSQL usa MVCC, por isso os leitores não bloqueiam os escritores e cada instrução vê uma fotografia consistente.",
            "O nível de isolamento decide o que uma transação concorrente pode observar. O READ COMMITTED é o padrão e permite que um valor mude entre duas instruções; o REPEATABLE READ mantém uma só fotografia; o SERIALIZABLE pode abortar com uma falha de serialização que a aplicação tem de repetir.",
        ],
        "why": "Os erros de concorrência não aparecem em testes com um só utilizador. Escolher o nível de isolamento e o bloqueio de propósito é a diferença entre um saldo correto e uma atualização perdida.",
        "use_cases": [
            ("Transferências de dinheiro", "O débito e o crédito confirmam juntos ou não confirmam."),
            ("Contadores", "O SELECT ... FOR UPDATE serializa a leitura-modificação-escrita."),
        ],
        "sections": [
            (
                "Uma transferência atómica",
                "As duas instruções são uma unidade; uma falha a meio não deixa nada.",
                """BEGIN;

UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;

COMMIT;""",
                "As duas linhas mudam ou nenhuma muda",
            ),
            (
                "Uma leitura-modificação-escrita que precisa de bloqueio",
                "Com READ COMMITTED, duas transações podem ler o mesmo valor e uma atualização perde-se.",
                """BEGIN;

SELECT balance FROM accounts WHERE id = 1 FOR UPDATE;  -- locks the row
-- application computes the new balance
UPDATE accounts SET balance = 90 WHERE id = 1;

COMMIT;""",
                "A segunda transação espera até a primeira confirmar, e depois lê o novo valor",
            ),
        ],
        "mistakes": [
            (
                "Manter uma transação aberta à espera de um utilizador",
                "Os bloqueios e a fotografia vivem todo o tempo, bloqueando outros escritores e inchando a tabela.",
                "Mantém as transações curtas: lê, calcula fora, e abre uma transação para as escritas.",
            ),
            (
                "Ignorar uma falha de serialização",
                "O SERIALIZABLE aborta uma das transações em conflito com 40001, e a app mostra um erro ao utilizador.",
                "Apanha o SQLSTATE 40001 e repete a transação toda.",
            ),
        ],
        "challenge": (
            "Que nível evita a atualização perdida?",
            "Duas sessões leem o saldo 100 e ambas escrevem 90. O READ COMMITTED permite isso. O que o impede?",
            "Ou um bloqueio, ou um nível mais estrito.",
            "SELECT ... FOR UPDATE antes da leitura, ou SERIALIZABLE com repetição no 40001.",
        ),
        "key_points": [
            "Uma transação é tudo ou nada.",
            "O MVCC deixa leitores e escritores trabalhar em paralelo.",
            "O READ COMMITTED vê uma fotografia nova por instrução.",
            "O FOR UPDATE serializa uma leitura-modificação-escrita.",
            "O SERIALIZABLE pode abortar e tem de ser repetido.",
        ],
        "questions": [
            ("O que faz o ROLLBACK?", "Descarta todas as mudanças feitas desde o BEGIN", ["Confirma as mudanças", "Fecha a ligação", "Apaga a tabela"], "A transação é desfeita como uma unidade, e é isso que torna uma falha parcial segura.", 0),
            ("Que nível de isolamento usa o PostgreSQL por omissão?", "READ COMMITTED", ["SERIALIZABLE", "REPEATABLE READ", "READ UNCOMMITTED"], "Cada instrução vê uma fotografia nova dos dados confirmados, o que ainda permite que um valor mude entre instruções.", 1),
            ("O que faz SELECT ... FOR UPDATE?", "Bloqueia as linhas selecionadas até a transação terminar", ["Lê sem bloquear", "Salta a transação", "Cria um índice"], "O bloqueio impede outros escritores, por isso uma leitura-modificação-escrita não se entrelaça.", 2),
            ("Quando falha uma transação SERIALIZABLE?", "Quando entra em conflito com uma concorrente, com SQLSTATE 40001", ["Quando a tabela é grande", "Quando uma linha está bloqueada", "Quando a consulta não tem índice"], "O nível deteta um conflito e aborta uma transação, por isso a aplicação tem de a repetir.", 3),
            ("O que dá o MVCC aos leitores?", "Uma fotografia consistente sem bloquear escritores", ["Um bloqueio global", "Uma cópia da tabela", "Leituras de dados não confirmados"], "Cada transação vê uma fotografia, por isso leituras e escritas avançam em paralelo.", 1),
            ("Porque manter as transações curtas?", "As longas seguram bloqueios e impedem a limpeza de versões antigas", ["Usam mais CPU", "Desativam os índices", "Não podem ser revertidas"], "Transações abertas atrasam o vacuum e bloqueiam escritores concorrentes, o que aparece como picos de latência.", 2),
            ("O que é uma atualização perdida?", "Duas transações leem o mesmo valor e a segunda sobrepõe-se à primeira", ["Uma linha apagada", "Uma chave duplicada", "Um commit revertido"], "Sem bloqueio nem verificação, a segunda escrita parte de dados velhos e uma mudança desaparece.", 3),
            ("Que instrução torna as mudanças visíveis aos outros?", "COMMIT", ["BEGIN", "SELECT", "VACUUM"], "Até ao commit, as mudanças pertencem à transação e nenhuma outra sessão as vê.", 0),
        ],
    },
]
