# CodeQuest

A gamified, **fully offline** desktop app for learning to code by playing.

Pick a language — **Python, Java, C#, or C++** — then progress through levels.
Each level has a short problem, an editor to write your solution, and a judge
that actually **runs your code locally** against hidden test cases. Solving
problems earns XP, levels up your profile, and builds a daily streak.

## Features (scaffold)

- **4 languages × 12 levels**: First Output, Numbers & Math, Decisions, Loops, Strings,
  Lists & Arrays, Functions & Scope, Maps & Sets, Recursion, Sorting & Searching,
  Classes & Objects, Errors & Exceptions — **39 coding problems + 30 theory questions per
  level** (156 problems and 1440 theory questions in total). More CS levels are being added.
- **Real local execution**: Python via `python`, Java via `javac`/`java`, C# via a temp
  `dotnet` project, C++ via `g++`. Missing toolchains are detected and reported.
- **Stdin/stdout judging**: feed input to the program, compare output with the expected result
  (trailing whitespace/line-ending differences are normalized).
- **Theory quizzes**: 30 questions per module, answered as a full quiz session. You need
  **80% correct (24/30) to pass**; passing unlocks the next level and awards the module bonus XP.
  Every question shows an explanation after answering, and XP is awarded once per question.
- **Two distinct page designs**: the coding page is a dark IDE (file tab, editor, terminal-like
  output console), the theory page is an indigo/gold flashcard quiz with progress and PASS/FAIL
  summary.
- **XP / player levels / daily streaks**, all persisted in a local SQLite database
  (`%AppData%\CodeQuest\progress.db`).
- **Level progression**: a level unlocks when every problem is solved **and** the module quiz
  is passed at 80%.
- WPF on .NET 8 (`net8.0-windows`), MVVM with CommunityToolkit.Mvvm, DI via the generic host.

## Run

```powershell
cd CodeQuest
dotnet run
```

Headless smoke tests (no window):

```powershell
dotnet run -- --selftest   # judge behavior, theory content integrity, pass rule
dotnet run -- --verify     # runs every problem's reference solution against its tests
```

`--verify` executes the reference solution bundled with each problem in
`Content/levels/*.json` (`referenceSolution`) against its own test cases. Problems whose
language runtime is not installed are reported as *skipped*, not failed. Results land in
`%TEMP%\codequest-verify-result.txt`.

Unit tests (no window; includes running every reference solution):

```powershell
dotnet test
```

## Architecture

```
CodeQuest/
├─ App.xaml(.cs)              # host builder, DI container, startup
├─ Models/                    # records: Problem, Level, TestCase, UserProgress, RunResult
├─ Services/
│  ├─ LevelCatalog            # loads Content/levels/{language}.json
│  ├─ LocalCodeRunner         # compile + run + judge (temp dir per run, timeout kill)
│  ├─ RuntimeDetector         # PATH-based detection of local toolchains
│  ├─ SqliteProgressStore      # XP, streak, solved problems (SQLite)
│  └─ NavigationService        # frame navigation with typed parameters
├─ ViewModels/                 # Main / Home / Levels / Problem
├─ Views/                      # MainWindow shell + Home / Levels / Problem pages
├─ Themes/                     # dark theme styles + value converters
├─ Content/levels/*.json       # level & problem content (each language one file)
└─ Converters/                 # XAML value converters
```

## Run

```powershell
cd CodeQuest
dotnet run
```

Headless smoke test (no window; verifies judge behavior end-to-end):

```powershell
dotnet run -- --selftest
```

Writes a report to `%TEMP%\codequest-selftest.txt`.

## What's next

- Monaco editor embedded (WebView2) with syntax highlighting & IntelliSense-like autocomplete.
- More problems per language (input-driven classification of exercises).
- ~~Badges/achievements, statistics, per-language mastery~~ **done**: 14 derived badges and a
  statistics panel (problems, theory, modules) on the Home page.
- ~~Execution sandbox hardening (Job Objects with memory/CPU caps)~~ **done**: runs are jailed in a
  Windows Job Object (512 MB per process, 1 GB per tree, 30 s CPU, max 32 processes, kill-on-close).
- ~~Exporter~~ **done**: JSON export/import of progress — buttons on the Home page, or
  `CodeQuest --export-progress <file.json>` / `CodeQuest --import-progress <file.json>`.

## Adding content

Add entries to `Content/levels/<slug>.json`. Each problem needs an `id`, `title`,
`description`, `starterCode`, `xpReward`, `testCases` (`input` / `expectedOutput`),
and optional `hints`. Theory questions need an `id`, `prompt`, `choices`,
`correctIndex` (0-based), `explanation` and `xpReward` — no code changes required.