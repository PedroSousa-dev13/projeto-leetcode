using System.IO;
using System.Text.Json;
using CodeQuest.Models;
using System.Windows;
using CodeQuest.Services;
using CodeQuest.ViewModels;
using CodeQuest.Views;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;

namespace CodeQuest;

public partial class App : Application
{
    private readonly IHost _host;

    public App()
    {
        _host = Host.CreateDefaultBuilder()
            .ConfigureServices((_, services) =>
            {
                // Services
                services.AddSingleton<ILevelCatalog, LevelCatalog>();
                services.AddSingleton<ILessonCatalog, LessonCatalog>();
                services.AddSingleton<IFrameworkCatalog, FrameworkCatalog>();
                services.AddSingleton<IFrameworkExerciseCatalog, FrameworkExerciseCatalog>();
                services.AddSingleton<IRuntimeDetector, RuntimeDetector>();
                services.AddSingleton<ICodeRunner, LocalCodeRunner>();
                services.AddSingleton<ITestCaseResolver, TestCaseResolver>();
                services.AddSingleton<ISqlRunner, SqlRunner>();
                services.AddSingleton<IProgressStore, SqliteProgressStore>();
                services.AddSingleton<INavigationService, NavigationService>();

                // ViewModels
                services.AddSingleton<MainViewModel>();
                services.AddTransient<HomeViewModel>();
                services.AddTransient<LearnViewModel>();
                services.AddTransient<ExercisesViewModel>();
                services.AddTransient<StatsViewModel>();
                services.AddTransient<QuizzesViewModel>();
                services.AddTransient<FrameworksViewModel>();
                services.AddTransient<FrameworkHomeViewModel>();
                services.AddTransient<FrameworkQuizzesViewModel>();
                services.AddTransient<FrameworkExercisesViewModel>();
                services.AddTransient<ProblemViewModel>();
                services.AddTransient<TheoryViewModel>();
                services.AddTransient<SettingsViewModel>();

                // Views (o shell é transiente: a troca de tema recria-o para repintar)
                services.AddTransient<MainWindow>();
                services.AddTransient<HomeView>();
                services.AddTransient<LearnView>();
                services.AddTransient<ExercisesView>();
                services.AddTransient<StatsView>();
                services.AddTransient<QuizzesView>();
                services.AddTransient<FrameworksView>();
                services.AddTransient<FrameworkHomeView>();
                services.AddTransient<FrameworkQuizzesView>();
                services.AddTransient<FrameworkExercisesView>();
                services.AddTransient<ProblemView>();
                services.AddTransient<TheoryView>();
                services.AddTransient<SettingsView>();
            })
            .Build();
    }

    protected override async void OnStartup(StartupEventArgs e)
    {
        await _host.StartAsync();

        // Headless tests use a throwaway progress database so they never touch the
        // player's real data and stay repeatable on re-runs.
        if (e.Args.Contains("--selftest") || e.Args.Contains("--verify"))
        {
            var selftestData = Path.Combine(Path.GetTempPath(), "codequest-selftest-data");
            if (Directory.Exists(selftestData))
                Directory.Delete(selftestData, recursive: true);
            Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", selftestData);
        }

        // Full content verification: "CodeQuest --verify" runs every problem's bundled
// reference solution against its own test cases, straight from the catalog.
if (e.Args.Contains("--verify"))
        {
            var runner = _host.Services.GetRequiredService<ICodeRunner>();
            var resolver = _host.Services.GetRequiredService<ITestCaseResolver>();
            var catalog = _host.Services.GetRequiredService<ILevelCatalog>();
            var report = new System.Text.StringBuilder();
            int pass = 0, fail = 0, skipped = 0, noReference = 0, hiddenProblems = 0;

            foreach (var lang in Enum.GetValues<Models.CodingLanguage>())
            {
                foreach (var level in catalog.Get(lang).Levels)
                {
                    foreach (var problem in level.Problems)
                    {
                        if (string.IsNullOrWhiteSpace(problem.ReferenceSolution))
                        {
                            noReference++;
                            report.AppendLine($"SKIP {problem.Id} [{lang.Slug()}] no reference solution bundled");
                            continue;
                        }

                        if (problem.HiddenCaseCount > 0)
                            hiddenProblems++;

                        // Hidden cases have no expectation in the JSON: derive it from the
                        // reference solution first, exactly as the app does before judging.
                        var cases = await resolver.ResolveAsync(lang, problem);
                        if (cases.Any(c => c.NeedsDerivation))
                        {
                            fail++;
                            report.AppendLine($"FAIL {problem.Id} [{lang.Slug()}] hidden case without a derived expectation");
                            continue;
                        }

                        var result = await runner.RunAsync(lang, problem.ReferenceSolution, cases);
                        if (result.Status == Models.RunStatus.RuntimeMissing)
                        {
                            skipped++;
                            report.AppendLine($"SKIP {problem.Id} [{lang.Slug()}] runtime not installed");
                            continue;
                        }

                        if (result.AllPassed)
                        {
                            pass++;
                        }
                        else
                        {
                            fail++;
                            report.AppendLine($"FAIL {problem.Id} [{lang.Slug()}] status={result.Status} :: {result.ErrorOutput}");
                        }
                    }
                }
            }

            report.Insert(0, $"VERIFY pass={pass} fail={fail} skipped(no runtime)={skipped} no-reference={noReference} hidden={hiddenProblems}{Environment.NewLine}");
            File.WriteAllText(Path.Combine(Path.GetTempPath(), "codequest-verify-result.txt"), report.ToString());
            Shutdown(0);
            return;
        }

        // Headless smoke test: "CodeQuest --selftest" verifies the offline judge without opening a window.
        if (e.Args.Contains("--selftest"))
        {
            // Never touch the player's real progress: run the selftest against a throwaway data dir.
            var sandbox = Path.Combine(Path.GetTempPath(), "codequest-selftest-data");
            if (Directory.Exists(sandbox)) Directory.Delete(sandbox, true);
            Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", sandbox);

            var runner = _host.Services.GetRequiredService<ICodeRunner>();
            var caseResolver = _host.Services.GetRequiredService<ITestCaseResolver>();
            var report = new System.Text.StringBuilder();

            // 1. Starter code is intentionally wrong -> must be judged Failed.
            var catalog = _host.Services.GetRequiredService<ILevelCatalog>();
            var problem = catalog.Get(Models.CodingLanguage.Python).Levels[0].Problems[0];
            var pyCases = await caseResolver.ResolveAsync(Models.CodingLanguage.Python, problem);
            var wrong = await runner.RunAsync(Models.CodingLanguage.Python, problem.StarterCode, pyCases);
            report.AppendLine($"python-starter: status={wrong.Status} allPassed={wrong.AllPassed} (expect Failed)");

            // 2. Correct solution -> must be judged Passed.
            var right = await runner.RunAsync(Models.CodingLanguage.Python, "print(\"Hello, Coder!\")", pyCases);
            report.AppendLine($"python-correct: status={right.Status} allPassed={right.AllPassed} (expect Passed)");

            // 3. C# pipeline (builds a temp project, runs it) when dotnet is available.
            var csCatalog = _host.Services.GetRequiredService<ILevelCatalog>();
            var csProblem = csCatalog.Get(Models.CodingLanguage.CSharp).Levels[0].Problems[0];
            var csCases = await caseResolver.ResolveAsync(Models.CodingLanguage.CSharp, csProblem);
            var cs = await runner.RunAsync(Models.CodingLanguage.CSharp, "Console.WriteLine(\"Hello, Coder!\");", csCases);
            report.AppendLine($"csharp-correct: status={cs.Status} allPassed={cs.AllPassed} (expect Passed)");

            // 4. Theory pipeline: first answer earns XP, a repeat earns none.
            var theoryCatalog = _host.Services.GetRequiredService<ILevelCatalog>();
            var pyCatalog = theoryCatalog.Get(Models.CodingLanguage.Python);
            report.AppendLine($"python catalog: {pyCatalog.Levels.Sum(l => l.Problems.Count)} problems, {pyCatalog.Levels.Sum(l => l.TheoryQuestions.Count)} theory questions");
            var theoryQuestion = pyCatalog.Levels[0].TheoryQuestions[0];
            var store = _host.Services.GetRequiredService<IProgressStore>();
            var theoryStore = store;
            int earned = store.RecordTheorySolve(theoryQuestion.Id, theoryQuestion.XpReward, DateOnly.FromDateTime(DateTime.Today));
            int repeat = store.RecordTheorySolve(theoryQuestion.Id, theoryQuestion.XpReward, DateOnly.FromDateTime(DateTime.Today));
            report.AppendLine($"theory answer: earned={earned} (expect {theoryQuestion.XpReward}), repeat={repeat} (expect 0)");
            report.AppendLine($"progress now: totalXp={store.Get().TotalXp}, level={store.Get().PlayerLevel}, streak={store.Get().CurrentStreak}");

            // 5. Theory content integrity: 30 questions per module, valid answers, unique prompts.
            var integrityCatalog = _host.Services.GetRequiredService<ILevelCatalog>();
            var problems = 0;
            foreach (var lang in Enum.GetValues<Models.CodingLanguage>())
            {
                var cat = integrityCatalog.Get(lang);
                foreach (var level in cat.Levels)
                {
                    var seen = new HashSet<string>();
                    var positionUse = new Dictionary<int, int> { [0] = 0, [1] = 0, [2] = 0, [3] = 0 };
                    foreach (var q in level.TheoryQuestions)
                    {
                        if (!seen.Add(q.Prompt)) throw new InvalidOperationException($"duplicate theory prompt {lang}:{level.Id}: {q.Prompt}");
                        if (q.Choices.Count != 4)
                            throw new InvalidOperationException($"theory question {q.Id} must have exactly 4 choices, has {q.Choices.Count}");
                        if (q.CorrectIndex < 0 || q.CorrectIndex >= q.Choices.Count)
                            throw new InvalidOperationException($"bad theory question {q.Id}");
                        if (string.IsNullOrWhiteSpace(q.Explanation))
                            throw new InvalidOperationException($"empty explanation {q.Id}");
                        if (System.Text.RegularExpressions.Regex.IsMatch(q.Explanation.Trim(), @"^-?\d+(\.\d+)?$"))
                            throw new InvalidOperationException($"explanation for {q.Id} is a bare value, not an explanation: '{q.Explanation}'");

                        foreach (var choice in q.Choices)
                        {
                            var text = choice.Trim().ToLowerInvariant();
                            if (text.Length == 0)
                                throw new InvalidOperationException($"empty choice in {q.Id}");
                            if (System.Text.RegularExpressions.Regex.IsMatch(text, @"\b(none|all|neither) of\b"))
                                throw new InvalidOperationException($"filler choice '{choice}' in {q.Id}");
                        }
                        var distinct = q.Choices.Distinct(StringComparer.Ordinal).Count();
                        if (distinct != q.Choices.Count)
                            throw new InvalidOperationException($"duplicate choices in {q.Id}");

                        var prompt = q.Prompt.TrimEnd();
                        if (prompt.EndsWith("%") || prompt.EndsWith("//") || prompt.EndsWith("**")
                            || prompt.EndsWith("=") || prompt.EndsWith("+") || prompt.EndsWith("-")
                            || prompt.EndsWith("*") || prompt.EndsWith("/"))
                            throw new InvalidOperationException($"truncated prompt in {q.Id}: '{q.Prompt}'");

                        if (q.CorrectIndex >= 0 && q.CorrectIndex < 4) positionUse[q.CorrectIndex]++;
                    }
                    if (level.TheoryQuestions.Count != 30)
                        throw new InvalidOperationException($"{lang} level {level.Id} has {level.TheoryQuestions.Count} theory questions, expected 30");
                    if (positionUse.Values.Any(v => v == 0))
                        throw new InvalidOperationException($"{lang} level {level.Id} never uses all four answer positions");
                }
                problems += cat.Levels.Sum(l => l.Problems.Count);
            }
            report.AppendLine("theory integrity: OK (30 per module, 4 real choices, no fillers, all positions used)");

            // 5b. Theory consistency: an explanation must not contradict, replace or truncate the
            // correct answer, and generator placeholders must never reach the answer pool.
            var consistencyIssues = TheoryContentValidator.ValidateAll(integrityCatalog);
            if (consistencyIssues.Count > 0)
            {
                var first = consistencyIssues[0];
                throw new InvalidOperationException(
                    $"theory consistency: {consistencyIssues.Count} issue(s), first: {first.QuestionId} [{first.Rule}] {first.Detail}");
            }
            report.AppendLine("theory consistency: OK (0 issues)");

            // 5c. Debugging tasks: the starter must be wrong and the reference must be right.
            // Without this, a Fix task whose bug does not actually change the output would
            // teach nothing and pass silently.
            int fixChecked = 0;
            var fixBroken = new List<string>();
            foreach (var lang in Enum.GetValues<Models.CodingLanguage>())
            {
                var cat = _host.Services.GetRequiredService<ILevelCatalog>().Get(lang);
                foreach (var level in cat.Levels)
                {
                    foreach (var fix in level.Problems.Where(p => p.Kind == Models.ProblemKind.Fix))
                    {
                        var cases = await caseResolver.ResolveAsync(lang, fix);
                        var starter = await runner.RunAsync(lang, fix.StarterCode, cases);
                        var reference = await runner.RunAsync(lang, fix.ReferenceSolution!, cases);
                        fixChecked++;
                        if (starter.AllPassed)
                            fixBroken.Add($"starter-passes:{fix.Id}[{lang.Slug()}]");
                        if (!reference.AllPassed)
                            fixBroken.Add($"reference-fails:{fix.Id}[{lang.Slug()}]");
                    }
                }
            }
            report.AppendLine($"fix tasks: checked={fixChecked} broken={fixBroken.Count} (expect broken=0)"
                              + (fixBroken.Count > 0 ? " :: " + string.Join(", ", fixBroken) : ""));

            // 6. Pass rule: 80% passes and unlocks; below 80% fails.
            var pyLevel = theoryCatalog.Get(Models.CodingLanguage.Python).Levels[0];
            var pass = theoryStore.RecordTheorySession("python", pyLevel.Id, 24, 30, pyLevel.XpReward, DateOnly.FromDateTime(DateTime.Today));
            var below = theoryStore.RecordTheorySession("cpp", 4, 23, 30, 300, DateOnly.FromDateTime(DateTime.Today));
            report.AppendLine($"pass rule: 24/30 passed={pass.Passed} (expect True) bonus={pass.CompletionXp} (expect {pyLevel.XpReward}) | 23/30 passed={below.Passed} (expect False)");
            report.AppendLine($"module unlock check: python:1 passed={theoryStore.IsModulePassed("python", 1)} (expect True), cpp:4 passed={theoryStore.IsModulePassed("cpp", 4)} (expect False)");
            report.AppendLine($"content totals: {problems} coding problems loaded");

            // 7. Every runtime is probed at least once.
            foreach (var lang in Enum.GetValues<Models.CodingLanguage>())
            {
                var probe = await runner.RunAsync(lang, "// probe", [new Models.TestCase("", "")]);
                report.AppendLine($"{lang.Slug()}: {probe.Status} (RuntimeMissing expected if not installed)");
            }

            File.WriteAllText(Path.Combine(Path.GetTempPath(), "codequest-selftest.txt"), report.ToString());
            Shutdown(0);
            return;
        }

        // Editor gate: "CodeQuest --editor-check" proves the Monaco editor loads and
        // accepts text, without a human looking at the window. The release depends on
        // it: a package whose editor sits on "A carregar editor..." is not shippable.
        if (e.Args.Contains("--editor-check"))
        {
            ThemeService.Apply(_host.Services.GetRequiredService<IProgressStore>().GetAppearance());

            var report = new System.Text.StringBuilder();
            var editor = new Views.CodeEditor();
            var probe = new TaskCompletionSource<bool>(TaskCreationOptions.RunContinuationsAsynchronously);
            editor.EditorReady += (_, _) => probe.TrySetResult(true);
            editor.EditorFailed += (_, reason) => { report.AppendLine($"FAIL {reason}"); probe.TrySetResult(false); };

            var window = new Window
            {
                Title = "CodeQuest editor check",
                Width = 900,
                Height = 560,
                ShowInTaskbar = false,
                WindowStartupLocation = WindowStartupLocation.CenterScreen,
                Content = editor
            };
            window.Show();

            var finished = await Task.WhenAny(probe.Task, Task.Delay(TimeSpan.FromSeconds(40)));
            bool ok = finished == probe.Task && probe.Task.Result;

            if (ok)
            {
                // A página responder não chega: o Monaco tem de existir e aceitar texto,
                // senão o "ready" seria apenas um documento vazio a dizer que sim.
                editor.Text = "print(42)";
                editor.EditorLanguage = "python";
                await Task.Delay(400);
                var value = await editor.EvaluateAsync("editor ? editor.getValue() : null");
                var language = await editor.EvaluateAsync("editor && editor.getModel() ? editor.getModel().getLanguageId() : null");
                report.AppendLine($"monaco: value={value} language={language}");
                ok = value?.Contains("print(42)") == true && language?.Contains("python") == true;
            }
            else if (finished != probe.Task)
            {
                report.AppendLine("FAIL editor check timed out after 40s");
            }

            report.AppendLine($"result={(ok ? "OK" : "FAIL")}");
            foreach (var line in editor.Diagnostics)
                report.AppendLine("  " + line);

            File.WriteAllText(Path.Combine(Path.GetTempPath(), "codequest-editor-check.txt"), report.ToString());
            window.Close();
            // O Main gerado pelo WPF devolve void, por isso Shutdown(código) perde-se:
            // o código de saída tem de ir por Environment.ExitCode para o CI o ver.
            Environment.ExitCode = ok ? 0 : 1;
            Shutdown(ok ? 0 : 1);
            return;
        }

        // Progress backup from the command line:
        //   CodeQuest --export-progress <file.json>
        //   CodeQuest --import-progress <file.json>
        var exportIndex = Array.IndexOf(e.Args, "--export-progress");
        var importIndex = Array.IndexOf(e.Args, "--import-progress");
        if (exportIndex >= 0 || importIndex >= 0)
        {
            bool exporting = exportIndex >= 0;
            int index = exporting ? exportIndex : importIndex;
            if (index + 1 >= e.Args.Length)
            {
                Console.Error.WriteLine("Missing file path after the progress option.");
                Shutdown(2);
                return;
            }

            var path = e.Args[index + 1];
            var store = _host.Services.GetRequiredService<IProgressStore>();
            try
            {
                if (exporting)
                {
                    File.WriteAllText(path, store.ExportProgressJson());
                    Console.WriteLine($"Progress exported to {path}");
                }
                else
                {
                    var result = store.ImportProgressJson(File.ReadAllText(path));
                    Console.WriteLine($"Progress imported: {result.SolvedCount} solves, {result.TheoryCount} theory answers, {result.ModulePassCount} module results.");
                }
                Shutdown(0);
            }
            catch (Exception ex)
            {
                Console.Error.WriteLine($"Progress {(exporting ? "export" : "import")} failed: {ex.Message}");
                Shutdown(1);
            }
            return;
        }

        // Aparência escolhida (tema claro/escuro + cor de destaque) aplicada antes de a
        // janela existir, para que o chrome e todas as vistas nasçam com ela.
        ThemeService.Apply(_host.Services.GetRequiredService<IProgressStore>().GetAppearance());

        var mainWindow = _host.Services.GetRequiredService<MainWindow>();
        mainWindow.Show();
        base.OnStartup(e);
    }

    /// <summary>
    /// Recria o shell depois de trocar de tema ou de cor de destaque.
    ///
    /// As vistas e o chrome resolvem os pincéis por <c>StaticResource</c> (e os pincéis
    /// do dicionário ficam congelados), por isso substituir o dicionário não repinta o
    /// que já está no ecrã — a janela nova nasce com o tema certo. Mantém a geometria
    /// e volta à página onde o utilizador estava.
    /// </summary>
    public void ReloadShell()
    {
        var navigation = _host.Services.GetRequiredService<INavigationService>();
        var page = navigation.CurrentPage;
        var previous = MainWindow;

        var next = _host.Services.GetRequiredService<MainWindow>();
        if (previous is not null && previous.IsLoaded)
        {
            next.WindowStartupLocation = WindowStartupLocation.Manual;
            next.WindowState = previous.WindowState;
            next.Left = previous.Left;
            next.Top = previous.Top;
            next.Width = previous.Width;
            next.Height = previous.Height;
        }

        MainWindow = next;
        next.Show();
        previous?.Close();

        // A janela nova navega para o Início ao carregar; repor a página depois disso.
        if (page != AppPage.Home)
        {
            next.Dispatcher.BeginInvoke(
                new Action(() => navigation.NavigateTo(page)),
                System.Windows.Threading.DispatcherPriority.Loaded);
        }
    }

    protected override async void OnExit(ExitEventArgs e)
    {
        await _host.StopAsync();
        _host.Dispose();
        base.OnExit(e);
    }

    public static T GetService<T>() where T : class
        => ((App)Current)._host.Services.GetRequiredService<T>();
}
