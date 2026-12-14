# Changelog

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-PT/1.1.0/);
o projeto segue [SemVer](https://semver.org/lang/pt/) — ver "Política de versão" abaixo.

## Política de versão

A versão **nasce da tag** (`vX.Y.Z`). Não há número escrito à mão no `csproj`: o
workflow de release passa `-p:Version=<tag sem o v>` ao `dotnet publish`, e é isso
que fica no `CodeQuest.exe` e no instalador.

| Incremento | Quando | Exemplos |
|---|---|---|
| **MAJOR** (`2.0.0`) | O progresso guardado deixa de ser legível — muda o esquema da base, ou um id de nível/problema muda de forma que invalide o que o jogador já resolveu | renomear `python-3-2` para outro id sem migração |
| **MINOR** (`1.1.0`) | Conteúdo ou funcionalidade nova, compatível com o progresso existente | um módulo novo, uma linguagem nova, uma página nova |
| **PATCH** (`1.0.1`) | Só correções, sem conteúdo novo | um caso de teste errado, um crash, um texto |

Regras práticas:

- **Conteúdo novo é MINOR**, mesmo que seja muito (7 módulos de estruturas de dados
  num só lote continuam a ser `1.1.0`, não `2.0.0`).
- **Progresso é o contrato.** Antes de subir MAJOR, confirmar que
  `--export-progress` de uma versão antiga ainda entra na nova.
- **Pré-lançamentos** usam `1.0.0-rc.1`; a tag é `v1.0.0-rc.1` e o workflow trata-a
  como qualquer outra (o `gh release create` marca-a como pré-release por ter hífen).
- **Uma tag publicada não se move.** Se sair algo errado, publica-se `1.0.1`; não se
  reescreve `v1.0.0` (quem já descarregou ficaria com outra coisa).

## [Unreleased]

### Correções

- **Tema claro: Aprender deixou de rebentar.** `SecondaryButton` (e, no mesmo
  sítio, `LevelHeaderButton` e `TechnologyIcon`) existiam só em `Styles.xaml`.
  Com o tema claro, o `ThemeService` troca esse dicionário por `Light.xaml`, e
  abrir Aprender nas linguagens lançava `XamlParseException`.

## [1.5.0] — 2026-12-11

### Conteúdo

- **Dificuldade nos problemas PHP**: os 81 problemas de `php.json` passam a ter
  `difficulty` (1–3), espelhando o problema equivalente das outras linguagens
  (25 fáceis, 31 médios, 25 difíceis, como o Python). A ordenação em Exercícios
  reflecte agora o esforço real.
- **Odd One Out deixa de ser piloto**: o formato "qual destas não é…" ganha um
  segundo módulo — *Odd One Out, Round Two*, 30 perguntas novas em cada uma das
  **seis** linguagens (nível 29, ids novos, estritamente aditivo). O gerador
  (`build-quiz-pilot.py`) passou a trabalhar com uma lista de módulos e a
  incluir o PHP, que tinha ficado de fora da lista de línguas.

### Ferramentas

- **Tradução integral do conteúdo (100%)**: as 28 128 frases únicas de
  `levels/*.json` e `framework-exercises.json` passam a ter tradução pt-PT
  (10 442 entradas em `pt.json`, contra 8 926 antes). Fecha a migração por blocos
  que estava em 90,8%: PHP e Rust, os dois blocos mais atrasados, ficam completos.
- **Casos-limite derivados pela referência de cada linguagem**: a 2.ª volta de
  casos (que emprestava expectativas do Python a homónimos de Java/C#/C++) foi
  revertida e regenerada com `build-scale-cases.py` a correr a referência própria
  de cada linguagem (incluindo PHP com validação de avisos, Java, C++, C# e Rust).
  Nenhum id nem caso existente mudou; 36–38 tarefas por linguagem ganharam casos
  limítrofes passáveis pela sua própria solução de referência. Isto fechou o
  `Reference_solutions_pass_their_own_tests` que deixava o CI vermelho.
- **Suite completa mais rápida**: o teste lento (`ReferenceSolutionTests`, que
  corre a solução de referência dos 485 problemas) deixou de correr as seis
  linguagens em série — a paralelização é agora ao nível do problema, com grau
  adaptativo (metade dos núcleos, mínimo 2), e o `TestCaseResolver` passou a
  guardar o seu cache num dicionário concorrente. O CI passou a correr os
  testes num único job sharded: rápidos + selftest num job, o lento noutro, em
  paralelo. Todos os testes continuam a correr. Medido localmente: 12,7 min →
  6,9 min com cache fria (no CI, 2–4 núcleos, o ganho é menor mas o wall clock
  passa a ser o do job lento sozinho).

### Correções

- **Mapeamentos identidade deixaram de bloquear a tradução**: o `ContentTranslator`
  aplicava a tradução do cabeçalho antes da regra da última linha, pelo que uma
  entrada identidade como `void inc(int& n)` impedia a pergunta final de um
  enunciado com código (`What is x afterwards?`) de aparecer em pt-PT. As entradas
  iguais ao original passam a ser ignoradas nessas duas regras.

## [1.4.1] — 2026-12-11

Só correções. A 1.4.0 saiu com três defeitos que deixavam o CI vermelho e, pior,
impossibilitavam o jogador de passar certos casos.

### Correções

- **A tradução deixou de traduzir os dados do judge.** O `ContentTranslator`
  reconstruía a primeira linha de qualquer string que existisse no dicionário, e o
  `pt.json` tem entradas de uma palavra (`"empty"` → `"vazio"`). A expectativa
  `"empty\n9\n"` do problema *-15-1 era reescrita para `"vazio\n9\n"` ao carregar o
  catálogo, e o caso passava a ser impossível de acertar — para a solução de
  referência, para a derivação dos casos ocultos e para quem joga. As chaves
  `testCases`, `input`, `expectedOutput`, `starterCode` e `referenceSolution`
  ficam fora da tradução; só o conteúdo de leitura (títulos, enunciados, dicas,
  perguntas) passa pelo dicionário.
- **Referência C# do *Power Modulo* (`csharp-27-3`)**: `long base = a % m;` —
  `base` é palavra reservada em C# e a solução não compilava, pelo que o caso
  oculto nunca era derivado. A variável passa a `factor` (Java e C++ mantêm
  `base`, que lá não é reservado).
- **Referência Rust do *Power Modulo* (`ps-27-3`)**: faltavam as chaves no `if`
  (`if exp % 2 == 1 result = ...`), a solução não compilava e o caso oculto
  `7 0 13` nunca era derivado — era o que fazia falhar o teste lento
  `Reference_solutions_pass_their_own_tests`. Corrigido no `dsa_greedy.py` e no
  `rust.json`.

## [1.4.0] — 2026-12-10

A sexta linguagem (**PHP**) e duas frameworks (**Laravel** e **Symfony**) entram no
catálogo: **485 problemas**, 28 níveis por linguagem e **13 trilhos de framework**.
Fecha também um crash no arranque das vistas com ícones de tecnologia. Tudo
estritamente aditivo e compatível com o progresso anterior — nenhum id de nível,
problema ou questão mudou de forma.

### Conteúdo

- **PHP — sexta linguagem**: `Content/levels/php.json` com **28 níveis** e **81
  problemas**, como Python, C#, Java e Rust (o C++ tem 80). Os níveis 16–28 saíram do
  `tools/build-php-levels.py`, e as 12 lições passam a incluir exemplos de código PHP.
- **Laravel e Symfony** — dois trilhos novos (**13** no total), cada um com **5
  módulos** em `frameworks.json` e tradução pt-PT em `frameworks.pt.json`, mais **4
  exercícios executáveis cada** em `Content/framework-exercises.json` (49 no total).
- **Nível 28 — Memory & Lifetimes**, com **30 questões próprias em cada uma das cinco**
  linguagens (150 no total). A decisão P2.2 foi a opção B: posse em Rust e
  referências em Java não cabem nas mesmas frases. Em Rust as questões cobrem
  `String`/`&str`, empréstimo, `Rc`/`Arc` e `RefCell`; em C++ a Regra dos
  Três/Cinco, RAII e `unique_ptr`; em C# e Java `struct` vs `class`, `==` vs
  `Equals`, boxing e o coletor; em Python referências, cópias rasas e `is` vs
  `==`.
- **Tradução do conteúdo**: os **55 módulos de framework** (11 tracks) passam a ter
  `frameworks.pt.json` completo — o gerador já tinha os ficheiros `*_pt.py`, faltava
  correr o `build-framework-modules.py`. Os **41 exercícios de framework** também
  ficam com títulos, enunciados e dicas em pt-PT.
- **Paridade do Rust nos níveis 1–4**: um problema novo em cada nível (repetir a palavra,
  dobrar o número, positivo/negativo/zero, tabuada do 5). O Rust passa a **81
  problemas**, como Python, C# e Java; o C++ tem 80.

### Interface

- **Dificuldade graduada nos problemas**: campo `difficulty` (1 fácil, 2 médio, 3 difícil)
  no JSON, com valor por omissão 2 e ids intactos. A lista de Exercícios ordena do fácil
  para o difícil e mostra o número de pontos na linha. Os valores nascem de
  `tools/build-difficulty.py` por heurística (enunciado, código de partida, casos e
  tarefas de depuração) e podem ser corrigidos à mão no JSON.

### Correções

- **Crash XAML nas vistas com ícones de tecnologia**: o estilo `TechnologyIcon` era
  pedido com `StaticResource`, resolvido no arranque do XAML — quando o dicionário ainda
  não estava disponível, a vista morria ao abrir. Passa a `DynamicResource` em 10 vistas
  (Exercícios, Frameworks, Exercícios de framework, Home das frameworks, Quizzes de
  framework, Home, Aprender, Problema, Quizzes e Estatísticas); o ícone acompanha agora
  também a mudança de tema em execução.

### Decisões

- **P2.1 — instalador sem assinatura**: o aviso do SmartScreen é assumido e passa a
  estar escrito na página de release e no `installer/README.md`.

## [1.3.0] — 2026-12-10

As frameworks passam a ser um percurso completo: uma entrada por linguagem, uma home
própria e **55 módulos** no mesmo formato das lições, com quiz e exercícios. Compatível
com o progresso anterior — nenhum id de nível, problema ou questão de linguagem mudou.

### Conteúdo

- **55 módulos de framework** (5 por track, 8 questões cada, **440 questões**): Django,
  FastAPI, Flask, ASP.NET Core, Blazor, Spring Boot, Quarkus, Axum, Actix Web,
  PostgreSQL e Qt. Cada módulo responde a seis perguntas: porquê, onde se usa, dois
  exemplos com código e saída, dois erros comuns, um desafio e os pontos-chave.
- O conteúdo é gerado por `tools/build-framework-modules.py` a partir de
  `tools/framework_content/<track>.py`; o gerador valida o formato e recusa-se a
  escrever com um módulo incompleto, tal como o `build-dsa-levels.py`.
-   `FrameworkCatalogTests` passou a exigir 5–6 módulos por track, os seis blocos, quatro
  opções distintas por pergunta, as posições 0–3 todas usadas e ids únicos.
- **Camada de tradução do conteúdo**: `Content/pt.json` guarda o dicionário frase a
  frase (inglês → pt-PT), aplicado pelo `ContentTranslator` ao carregar os JSON, em vez
  de duplicar os ficheiros por idioma. Começou pelo nível 1 dos cinco idiomas (completo)
  e pelas lições; os `frameworks.pt.json` e `lessons.pt.json` seguem o mesmo princípio.
  O que ainda não tem tradução aparece em inglês, e `tools/build-translations.py` mede a
  cobertura.

### Interface

- **As quatro superfícies das frameworks abrem num nível de linguagem** (Python, C#,
  Java, Rust, SQL, C++) e só depois listam as frameworks dessa linguagem; o voltar sobe
  um nível de cada vez. PostgreSQL aparece em SQL, com o ícone certo.
- **A home das frameworks fica em paridade com a das linguagens**: streak, nível/XP,
  Continuar, próximo passo, onboarding, próxima conquista, últimos 7 dias e explorar
  agrupado por linguagem.
- **A página de módulo ganhou o formato de leitura**: índice fixo com os seis blocos,
  barra de progresso de leitura, botão de copiar em cada exemplo e barra de ação
  (Praticar / Topo / Módulos) sempre à vista.
- **O índice das páginas Aprender mostra onde se está a ler**: o botão da secção atual
  (Porquê, Onde se usa, …) fica com um fundo suave, que muda ao clicar e ao fazer scroll.
  A cor vem de uma paleta própria — "Cor das secções", seis tons, por omissão azul-aço
  (`sectionHex`) — independente do acento e escolhida nas Definições. Os estilos vivem em
  `Themes/Toc.xaml` e o estado em `Controls/SectionToc.cs`, partilhados pelas duas vistas;
  a barra das linguagens passou também a usar as chaves de tradução.
- **Interface traduzida por inteiro em pt-PT e inglês**: as 14 vistas, o chrome da
  janela, a paleta de comandos e o texto gerado por código (XP/níveis, conquistas,
  mensagens do judge e do SQL, avisos de importação) passam pela tabela de tradução —
  **348 chaves simétricas**. Só os termos técnicos ficam iguais nos dois idiomas (XP,
  SQL, frameworks, nomes de runtimes e de ficheiros, atalhos). O conteúdo (enunciados,
  lições, questões) continua em inglês por decisão de âmbito.

### Ferramentas

- `tools/content-metrics.py` conta módulos no formato novo, secções com exemplo e
  pontos-chave por módulo.
- `tools/ui-check.ps1` força o modo, navega pelo nível de linguagem e captura a home
  real; passou a usar InvokePattern nos cartões (mais estável do que cliques físicos),
  a limpar as capturas no início e a falhar quando uma vista não foi capturada.

## [1.2.0] — 2026-12-09

Fecha o que ficou de fora da 1.1.0: a tradução das últimas cinco vistas, o piloto do
formato de pergunta e as miniaturas das tecnologias. Compatível com o progresso
anterior — nenhum id mudou.

### Conteúdo

- **Módulo piloto do formato "qual destas não é…"** (`Spot the Odd One Out`): 30
  perguntas em que três opções pertencem ao mesmo grupo e uma não. É o eixo 5 do
  plano de prática — a camada que exige conteúdo — testado num só módulo antes de
  alargar às restantes 2 910. Sem problemas: mede o formato da pergunta, não
  acrescenta tarefas de código.
- Catálogo: 21 níveis por linguagem (13 em Rust), **2 910 questões de teoria**. Os
  301 problemas não mudam.

### Interface

- **As cinco vistas que faltavam passam a acompanhar o idioma**: Problema, Teoria,
  Frameworks, Definições e o editor. As chaves vão de 50 para **148**, simétricas
  entre pt e en, e um teste garante que nenhuma volta a ter texto fixo.
- As mensagens do `ProblemViewModel` (estado da execução, celebração, falhas por
  caso) e do `SettingsViewModel` (resumo e hora da verificação) também passaram
  para a tabela.
- **Miniaturas geradas por IA para todas as tecnologias:** 5 linguagens e 11
  frameworks, em PNG transparente de 256 px. Substituem os monogramas nos
  selectores e cabeçalhos de Exercícios, Quizzes, Aprender e Frameworks, na Home,
  nas Estatísticas e no separador do editor. `TechnologyIconCatalog` centraliza os
  caminhos e um teste garante que nenhuma tecnologia fica sem imagem.

## [1.1.0] — 2026-12-09

Conteúdo novo e interface bilingue. Compatível com o progresso de 1.0.0: nenhum
nível, problema ou id existente mudou de forma, e nada foi renomeado.

### Conteúdo

- **7 módulos de Estruturas de Dados e Algoritmos**, cada um completo desde o
  início: **Stacks**, **Queues**, **Trees**, **Graphs**, **Heaps**, **BFS and DFS** e
  **Dynamic Programming**. São **105 problemas** e **1 050 questões de teoria**
  (30 por módulo, o que o `--selftest` exige), com solução de referência nas cinco
  linguagens.
- O catálogo passa de 196 para **301 problemas**, de 1 061 para **1 746 casos**
  (**271 ocultos**) e de 1 710 para **2 760 questões de teoria**. Python, C#, Java e
  C++ passam de 13 para **20 níveis**; Rust de 5 para **12**.
- A mudança é **estritamente aditiva**: só há inserções nos ficheiros de conteúdo.

### Quiz de teoria

- **As 30 perguntas por módulo mantêm-se** — muda a forma como são feitas. As
  variantes que o conteúdo traz encostadas (cinco "Hello, X" seguidas) passam a ser
  **intercaladas por família**, para a mesma ideia não aparecer duas vezes em série:
  de 9–16 pares adjacentes por módulo para **0 em todos os 92**.
- **Três blocos por módulo** (Aquecimento / Aplicação / Fecho), cada um com um
  micro-resumo de acertos, revisões e tempo; o combo reinicia em cada bloco.
- **As perguntas erradas voltam uma vez** no fim do bloco, com as opções
  reembaralhadas e sem XP. Só a primeira resposta conta para a nota, por isso a regra
  dos 80% continua a ser sobre 30.
- Teclas **1–4** respondem sem largar o teclado.

### Interface

- **As chaves de tradução (50 → 68) passam de 3 para 9 vistas.** Antes só o Início,
  o shell e as Estatísticas mudavam de idioma; agora também Aprender, Exercícios,
  Quizzes e as três vistas de frameworks.
- Quatro chaves que existiam mas não eram usadas em lado nenhum ficaram ligadas: o
  botão de voltar, a etiqueta de runtime em falta, o XP e a contagem de módulos.
- **A mensagem de "runtime em falta" acompanha o idioma.** Era texto fixo em pt-PT
  dentro do serviço; passou a vir da tabela de tradução, com uma chave por linguagem.
- **As vistas que continuam em português** (Problema, Teoria, Frameworks,
  Definições, editor) não têm chave correspondente no dicionário — traduzi-las exige
  chaves novas, não a ligação das existentes.

## [1.0.0] — 2026-12-09

Primeira versão distribuível. A app corre offline, sem conta e sem servidor.

### Linguagens e conteúdo

- **5 linguagens** — Python, C#, Java, C++, Rust — com **196 problemas** e **1 061
  casos de teste**, até 7 por problema (147 dos 196 têm os 7; os restantes têm menos
  quando o enunciado não tem entrada, é recursivo ou é introdutório).
- **C# e C++ só compilam se a toolchain existir**: o judge é offline e usa o
  compilador da máquina. Quando falta, a app diz qual falta e onde a obter.
- **166 casos ocultos** cuja saída esperada é **derivada em execução** da solução de
  referência, em vez de ficar escrita no JSON: copiar a saída do enunciado deixa de
  passar, porque o caso que decide não está à vista.
- **13 tarefas de depuração** (`ProblemKind.Fix`): o código de partida está errado de
  propósito e o objetivo é encontrar o defeito. O `--selftest` verifica que o código
  de partida falha mesmo e que a referência passa.
- **Nível de Complexidade & Big-O** nas 5 linguagens (30 questões + 3 problemas).
- **1 710 questões de teoria** (30 por módulo, quatro posições de resposta usadas,
  sem distratores "nenhuma das anteriores").
- **Conclusão com crédito parcial:** 60% dos problemas **e** a tarefa de depuração
  resolvida. A app diz o que falta em vez de só recusar.

### Frameworks e SQL

- **11 trilhos de framework, 22 módulos, 176 questões** (Django, FastAPI, React,
  Spring, ASP.NET, Qt, entre outros).
- **35 exercícios executáveis** (99 casos) e um **projeto guiado** passo-a-passo no
  trilho PostgreSQL.
- **SQL a sério:** as consultas correm contra uma base SQLite `:memory:` recriada por
  caso, a partir de `Content/sql/schema.sql`.

### Interface

- Editor **Monaco** embutido (realce, sugestões, `Ctrl+Enter` para correr), com
  alternativa em caixa de texto quando o WebView2 não está disponível.
- **Definições → Ambiente**: estado das cinco toolchains, caminho encontrado, botão
  "Verificar outra vez" (relê o PATH do registo sem reiniciar) e link oficial.
- Tema claro/escuro, cor de destaque e idioma **pt/en** persistidos.
- Eixo do conteúdo estável: **14 vistas a 0 px** de dispersão (medido por
  `tools/ui-check.ps1` + `tools/ui-edges.py`).

### Distribuição

- Instalador **por utilizador** (`%LOCALAPPDATA%\Programs\CodeQuest`), sem admin,
  **self-contained** (não pede .NET), com verificação do WebView2.
- **Desinstalar não apaga o progresso** (`%APPDATA%\CodeQuest`).
- **Não assinado**: o SmartScreen avisa no primeiro arranque (Mais informações →
  Executar mesmo assim).
