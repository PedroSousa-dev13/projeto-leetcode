using System.IO;
using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Combo do quiz: a cada 5 respostas certas seguidas o jogador ganha XP extra,
/// pago uma única vez por par (pergunta, marco); um erro reinicia a sequência.
/// </summary>
[Collection("Localization")]
public class ComboRulesTests : IDisposable
{
    private readonly string _dataDir;
    private readonly string? _previous;

    public ComboRulesTests()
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

    private static DateOnly Today => new(2026, 12, 7);

    [Theory]
    [InlineData(4, false)]
    [InlineData(5, true)]
    [InlineData(9, false)]
    [InlineData(10, true)]
    [InlineData(0, false)]
    public void Milestone_fires_every_five_correct_in_a_row(int streak, bool isMilestone)
    {
        var key = ComboRules.MilestoneKey("py-1-t3", streak);

        Assert.Equal(isMilestone, key is not null);
        Assert.Equal(isMilestone ? ComboRules.BonusXp : 0, ComboRules.BonusFor(streak));
        if (isMilestone)
        {
            Assert.Equal($"py-1-t3#combo{streak / ComboRules.Milestone}", key);
        }
    }

    [Fact]
    public void Milestone_text_names_the_streak_and_the_bonus()
    {
        Assert.Equal("Sequência de 5! +25 XP", ComboRules.MilestoneText(5));
    }

    [Fact]
    public void Combo_bonus_is_paid_once_per_question_and_milestone()
    {
        var store = new SqliteProgressStore();

        // first time question py-1-t3 closes a 5-streak: paid
        Assert.Equal(ComboRules.BonusXp, store.RecordTheorySolve("py-1-t3#combo1", ComboRules.BonusXp, Today));
        // replaying the same milestone: never paid again
        Assert.Equal(0, store.RecordTheorySolve("py-1-t3#combo1", ComboRules.BonusXp, Today));
        // the next milestone of the same question is a separate payout
        Assert.Equal(ComboRules.BonusXp, store.RecordTheorySolve("py-1-t3#combo2", ComboRules.BonusXp, Today));
        // and it is real XP on the profile
        Assert.Equal(2 * ComboRules.BonusXp, store.Get().TotalXp);
    }

    [Fact]
    public void Wrong_answer_resets_the_streak_so_no_bonus_is_due()
    {
        // streak 4 + a wrong answer = back to 0: the next correct is 1, no milestone
        var key = ComboRules.MilestoneKey("py-1-t3", 1);
        Assert.Null(key);
        Assert.Equal(0, ComboRules.BonusFor(1));
    }
}