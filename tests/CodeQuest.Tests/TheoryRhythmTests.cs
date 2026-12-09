using System.IO;
using CodeQuest.Models;
using CodeQuest.Services;
using CodeQuest.ViewModels;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Ritmo do quiz: 30 perguntas em 3 blocos de 10, as erradas voltam uma vez no fim
/// do bloco, e a nota continua a ser sobre as 30 (só a primeira resposta conta).
/// </summary>
public class TheoryRhythmTests : IDisposable
{
    private readonly string _dataDir;
    private readonly string? _previous;
    private readonly SqliteProgressStore _store;

    public TheoryRhythmTests()
    {
        _dataDir = Path.Combine(Path.GetTempPath(), "codequest-tests", Guid.NewGuid().ToString("N"));
        _previous = Environment.GetEnvironmentVariable("CODEQUEST_DATA_DIR");
        Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", _dataDir);
        _store = new SqliteProgressStore();
    }

    public void Dispose()
    {
        Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", _previous);
        try
        {
            if (Directory.Exists(_dataDir))
                Directory.Delete(_dataDir, recursive: true);
        }
        catch (IOException)
        {
            // o ficheiro ainda pode estar preso pelo SQLite; o diretório é temporário
        }
    }

    /// <summary>30 perguntas de ideias distintas, para o intercalador não ter o que espaçar.</summary>
    private static List<TheoryQuestion> Questions(int count = 30) =>
        Enumerable.Range(0, count)
            .Select(i => new TheoryQuestion(
                $"py-1-t{i + 1}",
                $"Pergunta {i + 1}: que resultado produz este programa?",
                ["a", "b", "c", "d"],
                0,
                "explicacao suficientemente longa para o validador",
                15))
            .ToList();

    private static TheoryViewModel Start(IReadOnlyList<TheoryQuestion>? questions = null)
    {
        var vm = new TheoryViewModel(new SqliteProgressStore(), new StubNavigation());
        vm.Load(CodingLanguage.Python, 1, "First Output", 50, questions ?? Questions());
        return vm;
    }

    private static void Answer(TheoryViewModel vm, bool correct)
    {
        var question = vm.Current!;
        var choice = correct
            ? question.Choices[question.CorrectIndex]
            : question.Choices[(question.CorrectIndex + 1) % question.Choices.Count];
        vm.SelectChoiceCommand.Execute(choice);
    }

    [Fact]
    public void Thirty_questions_are_split_into_three_blocks_of_ten()
    {
        var vm = Start();

        Assert.Equal(30, vm.Questions.Count);
        Assert.Contains("1/10", vm.ProgressText);
    }

    [Fact]
    public void A_block_closes_with_a_summary_and_the_next_block_starts_clean()
    {
        var vm = Start();

        for (var i = 0; i < 10; i++)
        {
            Answer(vm, correct: true);
            vm.NextCommand.Execute(null);
        }

        Assert.True(vm.BlockSummaryVisible);
        Assert.Contains("Bloco 1", vm.BlockSummaryText);
        Assert.Equal(10, vm.CorrectCount);

        vm.NextCommand.Execute(null); // fecha o resumo

        Assert.False(vm.BlockSummaryVisible);
        Assert.Contains("Bloco 2 · 1/10", vm.ProgressText);
        Assert.Equal(0, vm.ComboStreak); // o combo é por bloco
    }

    [Fact]
    public void Wrong_answers_come_back_once_at_the_end_of_the_block()
    {
        var vm = Start();

        Answer(vm, correct: false);           // a primeira falha
        vm.NextCommand.Execute(null);
        for (var i = 1; i < 10; i++)
        {
            Answer(vm, correct: true);
            vm.NextCommand.Execute(null);
        }

        // a errada volta, com as opções reembaralhadas
        Assert.True(vm.IsRevisit);
        Assert.Contains("revisão", vm.ProgressText);
        Assert.Equal(9, vm.CorrectCount);

        Answer(vm, correct: true);
        vm.NextCommand.Execute(null);

        Assert.True(vm.BlockSummaryVisible);
        Assert.Contains("1 de 1", vm.BlockRevisitText);
    }

    [Fact]
    public void A_revisit_does_not_change_the_score()
    {
        var vm = Start();

        Answer(vm, correct: false);
        vm.NextCommand.Execute(null);
        for (var i = 1; i < 10; i++)
        {
            Answer(vm, correct: true);
            vm.NextCommand.Execute(null);
        }

        var before = vm.CorrectCount;
        Answer(vm, correct: true); // revisita certa
        Assert.Equal(before, vm.CorrectCount);
    }

    [Fact]
    public void A_perfect_session_has_no_revisits_and_finishes_on_thirty()
    {
        var vm = Start();

        for (var i = 0; i < 30; i++)
        {
            Answer(vm, correct: true);
            vm.NextCommand.Execute(null);
            // o micro-resumo do bloco é um passo a mais, como o clique do utilizador
            if (vm.BlockSummaryVisible)
                vm.NextCommand.Execute(null);
        }

        Assert.True(vm.Finished);
        Assert.Equal(30, vm.CorrectCount);
        Assert.True(vm.ModulePassed);
    }

    [Fact]
    public void The_pass_rule_still_counts_thirty_questions()
    {
        var vm = Start();

        Assert.Equal(24, vm.NeededCorrect); // 80% de 30
        Assert.Contains("de 30", vm.PassRuleText);
    }

    /// <summary>
    /// Os nomes ligados no TheoryView.xaml. Um erro de escrita num binding não parte
    /// o build — fica só um espaço vazio no ecrã — por isso é verificado aqui.
    /// </summary>
    [Fact]
    public void The_view_bindings_exist_on_the_view_model()
    {
        string[] bound =
        [
            "SegmentProgress", "ContextLine", "BlockTitle", "IsRevisit",
            "BlockSummaryVisible", "BlockSummaryText", "BlockRevisitText",
            "FeedbackHeadline", "NextLabel", "ProgressText", "Questions"
        ];

        foreach (var name in bound)
            Assert.NotNull(typeof(TheoryViewModel).GetProperty(name));
    }

    private sealed class StubNavigation : INavigationService
    {
        public void Initialize(System.Windows.Controls.Frame frame)
        {
        }

        public void NavigateTo(AppPage page, object? parameter = null) => CurrentPage = page;

        public AppPage CurrentPage { get; private set; } = AppPage.Home;

        public NavSlot ActiveSlot => NavSlot.Quizzes;

        public NavMode Mode => NavMode.Languages;

        public event EventHandler? ModeChanged;

        public event EventHandler? Navigated;

        public void SetMode(NavMode mode) => ModeChanged?.Invoke(this, EventArgs.Empty);

        public void NavigateToSlot(NavSlot slot) => Navigated?.Invoke(this, EventArgs.Empty);
    }
}
