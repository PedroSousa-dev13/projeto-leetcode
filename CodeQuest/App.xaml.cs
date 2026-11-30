using System.IO;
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
                services.AddSingleton<IRuntimeDetector, RuntimeDetector>();
                services.AddSingleton<ICodeRunner, LocalCodeRunner>();
                services.AddSingleton<IProgressStore, SqliteProgressStore>();
                services.AddSingleton<INavigationService, NavigationService>();

                // ViewModels
                services.AddSingleton<MainViewModel>();
                services.AddTransient<HomeViewModel>();
                services.AddTransient<LevelsViewModel>();
                services.AddTransient<ProblemViewModel>();
                services.AddTransient<TheoryViewModel>();

                // Views
                services.AddSingleton<MainWindow>();
                services.AddTransient<HomeView>();
                services.AddTransient<LevelsView>();
                services.AddTransient<ProblemView>();
                services.AddTransient<TheoryView>();
            })
            .Build();
    }

    protected override async void OnStartup(StartupEventArgs e)
    {
        await _host.StartAsync();

        // Headless smoke test: "CodeQuest --selftest" verifies the offline judge without opening a window.
        if (e.Args.Contains("--selftest"))
        {
            var runner = _host.Services.GetRequiredService<ICodeRunner>();
            var report = new System.Text.StringBuilder();

            // 1. Starter code is intentionally wrong -> must be judged Failed.
            var catalog = _host.Services.GetRequiredService<ILevelCatalog>();
            var problem = catalog.Get(Models.CodingLanguage.Python).Levels[0].Problems[0];
            var wrong = await runner.RunAsync(Models.CodingLanguage.Python, problem.StarterCode, problem.TestCases);
            report.AppendLine($"python-starter: status={wrong.Status} allPassed={wrong.AllPassed} (expect Failed)");

            // 2. Correct solution -> must be judged Passed.
            var right = await runner.RunAsync(Models.CodingLanguage.Python, "print(\"Hello, Coder!\")", problem.TestCases);
            report.AppendLine($"python-correct: status={right.Status} allPassed={right.AllPassed} (expect Passed)");

            // 3. C# pipeline (builds a temp project, runs it) when dotnet is available.
            var csCatalog = _host.Services.GetRequiredService<ILevelCatalog>();
            var csProblem = csCatalog.Get(Models.CodingLanguage.CSharp).Levels[0].Problems[0];
            var cs = await runner.RunAsync(Models.CodingLanguage.CSharp, "Console.WriteLine(\"Hello, Coder!\");", csProblem.TestCases);
            report.AppendLine($"csharp-correct: status={cs.Status} allPassed={cs.AllPassed} (expect Passed)");

            // 4. Theory pipeline: first answer earns XP, a repeat earns none.
            var theoryCatalog = _host.Services.GetRequiredService<ILevelCatalog>();
            var pyCatalog = theoryCatalog.Get(Models.CodingLanguage.Python);
            report.AppendLine($"python catalog: {pyCatalog.Levels.Sum(l => l.Problems.Count)} problems, {pyCatalog.Levels.Sum(l => l.TheoryQuestions.Count)} theory questions");
            var theoryQuestion = pyCatalog.Levels[0].TheoryQuestions[0];
            var store = _host.Services.GetRequiredService<IProgressStore>();
            int earned = store.RecordTheorySolve(theoryQuestion.Id, theoryQuestion.XpReward, DateOnly.FromDateTime(DateTime.Today));
            int repeat = store.RecordTheorySolve(theoryQuestion.Id, theoryQuestion.XpReward, DateOnly.FromDateTime(DateTime.Today));
            report.AppendLine($"theory answer: earned={earned} (expect {theoryQuestion.XpReward}), repeat={repeat} (expect 0)");
            report.AppendLine($"progress now: totalXp={store.Get().TotalXp}, level={store.Get().PlayerLevel}, streak={store.Get().CurrentStreak}");

            // 5. Every runtime is probed at least once.
            foreach (var lang in Enum.GetValues<Models.CodingLanguage>())
            {
                var probe = await runner.RunAsync(lang, "// probe", [new Models.TestCase("", "")]);
                report.AppendLine($"{lang.Slug()}: {probe.Status} (RuntimeMissing expected if not installed)");
            }

            File.WriteAllText(Path.Combine(Path.GetTempPath(), "codequest-selftest.txt"), report.ToString());
            Shutdown(0);
            return;
        }

        var mainWindow = _host.Services.GetRequiredService<MainWindow>();
        mainWindow.Show();
        base.OnStartup(e);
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
