# CodeQuest

A gamified, **fully offline** desktop app for learning to code by playing.

Pick a language — **Python, Java, C#, or C++** — then progress through levels.
Each level has a short problem, an editor to write your solution, and a judge
that actually **runs your code locally** against hidden test cases. Solving
problems earns XP, levels up your profile, and builds a daily streak.

## Features (scaffold)

- **4 languages** with 3 levels each (6 coding problems + 6 theory questions per language), all original.
- **Real local execution**: Python via `python`, Java via `javac`/`java`, C# via a temp
  `dotnet` project, C++ via `g++`. Missing toolchains are detected and reported.
- **Stdin/stdout judging**: feed input to the program, compare output with the expected result
  (trailing whitespace/line-ending differences are normalized).
- **Theory quizzes**: each level adds multiple-choice questions (with explanations) about the
  concepts taught in that module — replayed anytime, but XP is awarded once per question.
- **XP / player levels / daily streaks**, all persisted in a local SQLite database
  (`%AppData%\CodeQuest\progress.db`).
- **Level progression**: a level unlocks when every problem is solved **and** every theory
  question in the previous level is answered.
- WPF on .NET 8 (`net8.0-windows`), MVVM with CommunityToolkit.Mvvm, DI via the generic host.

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
- Badges/achievements, statistics, per-language mastery.
- Execution sandbox hardening (Job Objects with memory/CPU caps).
- Exporter: optional JSON import/export of progress.

## Adding content

Add entries to `Content/levels/<slug>.json`. Each problem needs an `id`, `title`,
`description`, `starterCode`, `xpReward`, `testCases` (`input` / `expectedOutput`),
and optional `hints`. Theory questions need an `id`, `prompt`, `choices`,
`correctIndex` (0-based), `explanation` and `xpReward` — no code changes required.