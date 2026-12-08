# Instalador

> **Estado: preparado, NÃO publicado.** O projeto ainda não está completo, por isso
> a distribuição standalone está parada por decisão de 2026-12-08. O que está aqui
> foi escrito e testado (publish, instalação, desinstalação), mas **nenhuma release
> foi publicada**. Antes de retomar, ver os bloqueios no fim deste ficheiro.

Empacotamento do CodeQuest para Windows 10/11 (x64), pronto a publicar nas
releases do GitHub.

## O que o pacote leva

Só o que é do projeto:

| Incluído | Notas |
|---|---|
| `CodeQuest.exe` + runtime .NET 8 | self-contained: quem instala não precisa de .NET |
| `Content/levels/*.json` | 168 problemas |
| `Content/lessons/lessons.json` | lições |
| `Content/frameworks.json` | trilhos de framework |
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

## Pré-requisitos do utilizador (toolchains)

O instalador trata do .NET **da app** e verifica o **WebView2** (avisa e oferece
o link se faltar; sem ele o editor degrada para uma caixa de texto simples).

O que **não** vai no pacote são as toolchains que o judge usa para compilar e
correr o código do utilizador. A app procura-as **no `PATH`**
(`Services/RuntimeDetector.cs`) e mostra "runtime em falta" quando não as encontra:

| Linguagem | Procura | Instalação |
|---|---|---|
| Python | `python.exe`, `python`, `py.exe` | python.org (3.x) |
| Java | `javac.exe`, `javac` | JDK (Temurin 17+) |
| C# | `dotnet.exe`, `dotnet` | **SDK** .NET 8+ — o runtime não chega |
| C++ | `g++`, `cl`, `clang++` | MinGW-w64 ou VS com carga C++ |
| Rust | `rustc.exe`, `rustc` | rustup |

Três pontos a não esquecer quando se retomar:

1. **C# precisa do SDK, não do runtime.** O pacote é self-contained para *a app
   arrancar*; o track de C# continua a precisar de `dotnet` no PATH.
2. **Deteção só por PATH** — uma toolchain instalada mas fora do PATH aparece
   como em falta.
3. As mensagens de erro estão em pt-PT fixo no serviço, não acompanham o idioma.

Decisão pendente: **aba "Ambiente" nas Definições** (proposta de 08/12) em vez de
aviso no instalador. A app lista o estado de cada toolchain e o utilizador instala
por ele (abrir a página oficial ou copiar o comando `winget`) — o instalador corre
uma vez, mas as toolchains mudam depois. Requer duas coisas antes de existir:
reler o PATH **da máquina** (o do processo é uma cópia do arranque, por isso não
vê uma toolchain instalada com a app aberta) e um `Refresh()` que descarte o cache
do `RuntimeDetector`.

## Assinatura de código

O instalador não está assinado. Sem certificado, o Windows SmartScreen mostra
"O Windows protegeu o seu PC" no primeiro arranque (Mais informações → Executar
mesmo assim). Para eliminar o aviso é preciso um certificado de assinatura de
código e `SignTool` configurado no Inno Setup.

## Bloqueios para retomar

1. **O editor não sai de "A carregar editor…"** em nenhum build (Debug ou
   publicado). É anterior a este trabalho e não é do empacotamento. Sem editor
   não se publica.
2. **Cache do WebView2 ao lado do executável** — numa instalação em
   `Program Files` falharia. A correção está preparada em
   `Services/AppPaths.cs` (`WebView2Directory`); a via suportada no WPF é
   `WebView2.CreationProperties.UserDataFolder`. Tentada e revertida por não
   ser verificável com o editor avariado.
3. **`release.yml` nunca correu** — falta a primeira tag `v*` para validar o
   caminho completo.
4. **Sem assinatura de código** (ver acima).
5. **Toolchains não vão no pacote** (`python`, `java`, `csc`, `g++`, `rustc`).
6. **Conteúdo ainda em movimento** (frameworks, localização pt/en).
7. **Política de versão** por fixar (SemVer + eventual `CHANGELOG`).
