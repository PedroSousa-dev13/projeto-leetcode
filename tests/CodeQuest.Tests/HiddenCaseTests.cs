using CodeQuest.Models;
using CodeQuest.Services;
using CodeQuest.ViewModels;
using System.Windows.Controls;

namespace CodeQuest.Tests;

/// <summary>
/// Hidden cases: the expectation never travels in the content JSON, it is derived from the
/// problem's reference solution. These tests pin the two properties that matter — the answer
/// is computed correctly, and it never leaks to the player.
/// </summary>
public sealed class HiddenCaseTests
{
    private const string HiddenExpected = "SEGREDO-DERIVADO";

    private static Problem ProblemWithHiddenCase(string? reference = "print('x')") => new(
        "py-hidden-1",
        "Teste oculto",
        "descrição",
        "starter",
        10,
        [new TestCase("abc", "visible-answer"),
         new TestCase("xyz", null, Hidden: true)],
        [],
        reference);

    [Fact]
    public void A_hidden_case_without_an_expectation_asks_to_be_derived()
    {
        var hidden = new TestCase("xyz", null, Hidden: true);
        var visible = new TestCase("abc", "abc");

        Assert.True(hidden.NeedsDerivation);
        Assert.False(hidden.IsVisible);
        Assert.False(visible.NeedsDerivation);
        Assert.True(visible.IsVisible);
    }

    [Fact]
    public void Visible_test_cases_exclude_the_hidden_ones()
    {
        var problem = ProblemWithHiddenCase();

        Assert.Single(problem.VisibleTestCases);
        Assert.Equal(1, problem.HiddenCaseCount);
    }

    [Fact]
    public async Task The_resolver_derives_the_expectation_from_the_reference_solution()
    {
        var problem = ProblemWithHiddenCase();
        var resolver = new TestCaseResolver(new EchoRunner());

        var cases = await resolver.ResolveAsync(CodingLanguage.Python, problem);

        Assert.Equal(2, cases.Count);
        Assert.Equal("visible-answer", cases[0].ExpectedOutput);
        Assert.Equal(HiddenExpected, cases[1].ExpectedOutput);
        Assert.DoesNotContain(cases, c => c.NeedsDerivation);
    }

    [Fact]
    public async Task The_resolver_returns_the_cases_untouched_when_there_is_no_reference()
    {
        var problem = ProblemWithHiddenCase(reference: null);
        var resolver = new TestCaseResolver(new EchoRunner());

        var cases = await resolver.ResolveAsync(CodingLanguage.Python, problem);

        Assert.True(cases[1].NeedsDerivation);
    }

    [Fact]
    public async Task The_resolver_caches_per_language_and_problem()
    {
        var problem = ProblemWithHiddenCase();
        var runner = new EchoRunner();
        var resolver = new TestCaseResolver(runner);

        await resolver.ResolveAsync(CodingLanguage.Python, problem);
        await resolver.ResolveAsync(CodingLanguage.Python, problem);

        Assert.Equal(1, runner.Calls);
    }

    [Fact]
    public async Task The_judge_refuses_a_hidden_case_that_was_never_resolved()
    {
        var runner = new LocalCodeRunner(new NeverUsedDetector());

        var result = await runner.RunAsync(
            CodingLanguage.Python, "print('x')", [new TestCase("xyz", null, Hidden: true)]);

        Assert.Equal(RunStatus.Failed, result.Status);
        Assert.Empty(result.Results);
        Assert.NotNull(result.ErrorOutput);
        Assert.True(
            result.ErrorOutput!.Contains("hidden", StringComparison.OrdinalIgnoreCase) ||
            result.ErrorOutput.Contains("oculto", StringComparison.OrdinalIgnoreCase),
            result.ErrorOutput);
    }

    [Fact]
    public async Task A_failed_hidden_case_does_not_print_its_expectation()
    {
        var problem = ProblemWithHiddenCase();
        var vm = new ProblemViewModel(
            new FixedRunner(new RunResult(RunStatus.Failed,
                [new TestCaseResult(problem.TestCases[1], false, "resposta-errada", null)], null)),
            new SqlRunner(),
            new TestCaseResolver(new EchoRunner()),
            new SqliteProgressStore(),
            new StubNavigation(),
            new LevelCatalog());

        vm.Load(CodingLanguage.Python, problem);
        await vm.RunCommand.ExecuteAsync(null);

        Assert.DoesNotContain(HiddenExpected, vm.StatusMessage);
        Assert.Contains("oculto", vm.StatusMessage, StringComparison.OrdinalIgnoreCase);
    }

    /// <summary>Pretends to be the reference solution: its "output" is a fixed secret string.</summary>
    private sealed class EchoRunner : ICodeRunner
    {
        public int Calls { get; private set; }

        public Task<RunResult> RunAsync(
            CodingLanguage language, string code, IReadOnlyList<TestCase> testCases, CancellationToken ct = default)
        {
            Calls++;
            var results = testCases
                .Select(t => new TestCaseResult(t, false, HiddenExpected, null))
                .ToList();
            return Task.FromResult(new RunResult(RunStatus.Failed, results, null));
        }
    }

    private sealed class FixedRunner(RunResult result) : ICodeRunner
    {
        public Task<RunResult> RunAsync(
            CodingLanguage language, string code, IReadOnlyList<TestCase> testCases, CancellationToken ct = default)
            => Task.FromResult(result);
    }

    /// <summary>The guard must fire before any toolchain is touched.</summary>
    private sealed class NeverUsedDetector : IRuntimeDetector
    {
        public bool IsAvailable(CodingLanguage language) => throw new InvalidOperationException("detector must not be used");
        public string GetExecutablePath(CodingLanguage language) => throw new InvalidOperationException("detector must not be used");
        public string GetMissingRuntimeMessage(CodingLanguage language) => "";
        public void Refresh() { }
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
