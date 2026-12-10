# Instalador

> **Estado: 1.0.0 compilada e verificada localmente, ainda NÃO publicada.** O
> `CodeQuest-1.0.0-win-x64-setup.exe` (50,5 MB) compila com o `ISCC` e leva o
> conteúdo atual; falta a tag `v1.0.0` e o `git push` para o workflow publicar.
> Histórico de decisões e o que já foi testado: ver o fim deste ficheiro.

Empacotamento do CodeQuest para Windows 10/11 (x64), pronto a publicar nas
releases do GitHub.

## O que o pacote leva

Só o que é do projeto:

| Incluído | Notas |
|---|---|
| `CodeQuest.exe` + runtime .NET 8 | self-contained: quem instala não precisa de .NET |
| `Content/levels/*.json` | 196 problemas |
| `Content/lessons/lessons.json` | lições |
| `Content/frameworks.json` | trilhos de framework (11) |
| `Content/framework-exercises.json` | exercícios de framework (35) |
| `Content/sql/schema.sql` | base SQLite dos exercícios de consulta |
| `Assets/badges`, `Assets/editor` | badges e Monaco (14 MB) |
| `Assets/app.ico` | ícone da app e do instalador |

**Excluído de propósito:** `*.pdb`, caches do WebView2, `*.db`, `*.log`,
`bin/`, `obj/`, `artifacts/`, `.ui-check*/`, `.workbuddy-ai/`.

Nada de dados pessoais entra no pacote: não há caminhos absolutos, credenciais
nem configurações locais em ficheiros versionados. O progresso do jogador vive
em `%APPDATA%\CodeQuest\progress.db` e **nunca** é empacotado.

## Decisões

- **Self-contained** (~169 MB publicados, ~50 MB no instalador com LZMA2):
  o download das releases não pode exigir que a pessoa instale o .NET 8.
- **Instalação por utilizador** (`PrivilegesRequired=lowest`): sem UAC, sem
  admin, em `%LOCALAPPDATA%\Programs\CodeQuest`. Quem for admin pode escolher
  "para todos os utilizadores" no seletor do instalador.
- **Sem `PublishSingleFile`**: o editor mapeia `Assets/editor` como pasta no
  disco (`SetVirtualHostNameToFolderMapping`); num único ficheiro essa pasta
  não existe.
- **`AppId` fixo**: uma versão nova substitui a anterior em vez de ficar ao
  lado, e o progresso mantém-se.
- **Desinstalar não apaga o progresso**: `%APPDATA%\CodeQuest` fica intacto.

## Compilar

```powershell
# tudo: publicar + instalador
powershell -File installer\build.ps1 -Version 1.0.0

# só recompilar o instalador (reaproveita artifacts\publish)
powershell -File installer\build.ps1 -Version 1.0.0 -SkipPublish
```

Saída: `installer/Output/CodeQuest-<versão>-win-x64-setup.exe`.

Requisitos: .NET SDK 8+ e [Inno Setup 6](https://jrsoftware.org/isdl.php)
(`winget install JRSoftware.InnoSetup`).

## Publicar uma release

```powershell
git tag v1.0.0
git push origin v1.0.0
```

O workflow `.github/workflows/release.yml` corre os testes, publica, compila o
instalador, guarda-o como artefacto e cria a release com o `.exe` anexado.
Também se pode disparar à mão em **Actions → Release → Run workflow**.

A **política de versão (SemVer)** está escrita no `CHANGELOG.md` da raiz: a versão
nasce da tag, conteúdo novo é MINOR, e o que obriga a MAJOR é o progresso guardado
deixar de ser legível. Não há número escrito à mão no `csproj`.

## Pré-requisitos do utilizador (toolchains)

O instalador trata do .NET **da app** e verifica o **WebView2** (avisa e oferece
o link se faltar; sem ele o editor degrada para uma caixa de texto simples).

O que **não** vai no pacote são as toolchains que o judge usa para compilar e
correr o código do utilizador. A app procura-as no `PATH` **do processo**, nas
chaves `HKCU`/`HKLM\Environment` e nas pastas de instalação conhecidas
(`Services/RuntimeDetector.cs`), e mostra "runtime em falta" quando não as encontra:

| Linguagem | Procura | Instalação |
|---|---|---|
| Python | `python.exe`, `python`, `py.exe` | python.org (3.x) |
| Java | `javac.exe`, `javac` (+ `JAVA_HOME`) | JDK (Temurin 17+) |
| C# | `dotnet.exe`, `dotnet` | **SDK** .NET 8+ — o runtime não chega |
| C++ | `g++`, `cl`, `clang++` | MinGW-w64 ou VS com carga C++ |
| Rust | `rustc.exe`, `rustc` | rustup |

Dois pontos a não esquecer:

1. **C# precisa do SDK, não do runtime.** O pacote é self-contained para *a app
   arrancar*; o track de C# continua a precisar de `dotnet` no PATH.
2. As mensagens de erro das toolchains continuam em pt-PT fixo no serviço, não
   acompanham o idioma da interface.

A **aba "Ambiente" nas Definições** (que substituiu a ideia de avisar no instalador)
já existe: lista o estado das cinco toolchains, o caminho encontrado, o link oficial
e um "Verificar outra vez" que relê o PATH **da máquina** sem reiniciar a app.

## Assinatura de código

**Decisão (2026-12-10): o instalador não é assinado, e o aviso fica documentado.**
Sem certificado, o Windows SmartScreen mostra "O Windows protegeu o seu PC" no
primeiro arranque. Quem instala segue **Mais informações → Executar mesmo assim**.
O aviso aparece uma vez por versão descarregada, não em cada arranque.

O texto da release repete o aviso, para ninguém o descobrir sozinho (ver
`.github/workflows/release.yml`). Para o eliminar no futuro é preciso um
certificado de assinatura de código e `SignTool` configurado no Inno Setup;
nessa altura a decisão muda e esta secção fica desactualizada.

## Estado da release

O que **está fechado** (2026-12-09):

1. ~~O editor não sai de "A carregar editor…"~~ — fechado. A causa era o **sandbox do
   Chromium não arrancar nesta máquina/sessão** (o renderer morria ~30 ms após a
   navegação). O `CodeEditor` repete uma vez sem sandbox do renderer e o
   `CodeQuest --editor-check` prova-o em Debug **e** no build publicado.
2. ~~Cache do WebView2 ao lado do executável~~ — fechado. O ambiente passa a ser
   criado com `AppPaths.WebView2Directory`.
3. ~~Política de versão~~ — fechada. SemVer no `CHANGELOG.md`; a versão vem da tag.
4. ~~`release.yml` nunca correu~~ — **o caminho local está validado**: publish
   self-contained (169 MB) + `ISCC` → `CodeQuest-1.0.0-win-x64-setup.exe` (50,5 MB).
   Falta a primeira tag `v*` **empurrada** para o workflow correr.

O que **fica em aberto**:

1. **Publicar**: criar a tag `v1.0.0` e fazer `git push origin v1.0.0` (decisão de
   quem mantém o repositório — a tag local já existe, o push não foi feito).
2. **Ciclo instalar→desinstalar** desta versão: foi validado em 08/12 com o conteúdo
   antigo; com o editor corrigido vale a pena repetir
   (`/VERYSILENT /SUPPRESSMSGBOXES /NORESTART` → arrancar → desinstalar).
3. **Sem assinatura de código** — o SmartScreen avisa no primeiro arranque.
4. **Toolchains não vão no pacote** (ver a secção acima).
5. **Conteúdo ainda em movimento** — o currículo de estruturas de dados/algoritmos e
   a localização das vistas restantes são trabalho de 1.1 (aditivo, não bloqueia).
