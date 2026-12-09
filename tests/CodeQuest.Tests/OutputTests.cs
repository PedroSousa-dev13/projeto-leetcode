using System.IO;
using System.Windows.Controls;
using CodeQuest.Models;
using CodeQuest.Services;
using CodeQuest.ViewModels;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Consola de resultados: num erro de execução o stderr aparece uma vez, no cartão
/// do teste que falhou. O cabeçalho dá só o estado, para não duplicar o output.
/// </summary>
public class OutputTests : IDisposable
{
    private readonly string _dataDir;
    private readonly string? _previous;

    public OutputTests()
    {
        _dataDir = Path.Combine(Path.GetTempPath(), "codequest-tests", Guid.NewGuid().ToString("N"));
        _previous = Environment.GetEnvironmentVariable("CODEQUEST_DATA_DIR");
        Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", _dataDir);
    }

    public void Dispose()
    {
        Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", _previous);
        try { Directory.Delete(_dataDir, recursive: true); } catch { /* best effort */ }
    }

    [Fact]
    public async Task Runtime_error_stderr_is_shown_in_the_card_but_not_duplicated_in_the_header()
    {
        const string stderr = "SyntaxError: invalid syntax. Did you mean 'in'?";
        var test = new TestCase("1 2", "Hello, Coder!");
        var run = new RunResult(RunStatus.RuntimeError,
            [new TestCaseResult(test, false, "", stderr)], stderr);

        var vm = new ProblemViewModel(
            new StubRunner(run),
            new SqlRunner(),
            new TestCaseResolver(new StubRunner(run)),
            new SqliteProgressStore(),
            new StubNavigation(),
            new LevelCatalog());
        vm.Load(CodingLanguage.Python,
            new Problem("py-1-p1", "Teste", "", "", 10, [test], []));

        await vm.RunCommand.ExecuteAsync(null);

        Assert.DoesNotContain(stderr, vm.StatusMessage);
        Assert.StartsWith("Erro de execução", vm.StatusMessage);
        var card = Assert.Single(vm.Results);
        Assert.Equal(stderr, card.Error);
    }

    [Fact]
    public async Task Runtime_error_without_a_test_card_keeps_the_stderr_in_the_header()
    {
        const string stderr = "cannot start process";
        var run = new RunResult(RunStatus.RuntimeError, [], stderr);

        var vm = new ProblemViewModel(
            new StubRunner(run),
            new SqlRunner(),
            new TestCaseResolver(new StubRunner(run)),
            new SqliteProgressStore(),
            new StubNavigation(),
            new LevelCatalog());
        vm.Load(CodingLanguage.Python,
            new Problem("py-1-p2", "Teste", "", "", 10, [new TestCase("x", "x")], []));

        await vm.RunCommand.ExecuteAsync(null);

        Assert.Contains(stderr, vm.StatusMessage);
        Assert.Empty(vm.Results);
    }

    private sealed class StubRunner(RunResult result) : ICodeRunner
    {
        public Task<RunResult> RunAsync(
            CodingLanguage language,
            string code,
            IReadOnlyList<TestCase> testCases,
            CancellationToken ct = default) => Task.FromResult(result);
    }

    private sealed class StubNavigation : INavigationService
    {
        public AppPage CurrentPage => AppPage.Problem;
        public NavSlot ActiveSlot => NavSlot.Exercises;
        public NavMode Mode => NavMode.Languages;
        public event EventHandler? Navigated;
        public event EventHandler? ModeChanged;
        public void Initialize(Frame frame) { }
        public void NavigateTo(AppPage page, object? parameter = null) => Navigated?.Invoke(this, EventArgs.Empty);
        public void NavigateToSlot(NavSlot slot) => Navigated?.Invoke(this, EventArgs.Empty);
        public void SetMode(NavMode mode) => ModeChanged?.Invoke(this, EventArgs.Empty);
    }
}
