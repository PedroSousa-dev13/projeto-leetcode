using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Partial credit: a level is complete at 60% of its problems, provided at least one
/// debugging task is repaired and the quiz is passed. Requiring every problem turned the
/// last one into a wall and made the quiz redundant.
/// </summary>
[Collection("Localization")]
public class PartialCreditTests
{
    private static readonly LanguageCatalog Python = new LevelCatalog().Get(CodingLanguage.Python);

    /// <summary>Python level 3 has five problems, one of them a Fix task.</summary>
    private static Level LevelWithFix() =>
        Python.Levels.First(l => l.Problems.Any(p => p.Kind == ProblemKind.Fix));

    private static LevelProgress Build(Level level, bool[] solved, bool modulePassed, bool unlocked = true)
    {
        var problems = level.Problems
            .Select((p, i) => new ProblemProgress(p, solved[i], unlocked))
            .ToList();

        return new LevelProgress(level.Id, level.Title, level.Description, level.XpReward,
            unlocked, problems, level.TheoryQuestions, 0, modulePassed);
    }

    private static bool[] Solve(Level level, int count, bool includeFix)
    {
        var flags = new bool[level.Problems.Count];
        var fixIndexes = Enumerable.Range(0, level.Problems.Count)
            .Where(i => level.Problems[i].Kind == ProblemKind.Fix)
            .ToList();
        var otherIndexes = Enumerable.Range(0, level.Problems.Count)
            .Where(i => level.Problems[i].Kind != ProblemKind.Fix)
            .ToList();

        var chosen = new List<int>();
        if (includeFix)
            chosen.AddRange(fixIndexes.Take(1));
        chosen.AddRange(otherIndexes.Take(Math.Max(0, count - chosen.Count)));

        foreach (var i in chosen)
            flags[i] = true;

        return flags;
    }

    [Fact]
    public void The_level_used_by_these_tests_really_has_a_fix_task()
    {
        var level = LevelWithFix();

        Assert.Contains(level.Problems, p => p.Kind == ProblemKind.Fix);
        Assert.Equal(5, level.Problems.Count);
    }

    [Fact]
    public void Sixty_percent_of_five_problems_is_three()
    {
        var level = LevelWithFix();

        Assert.Equal(3, Build(level, new bool[5], false).RequiredForCompletion);
    }

    [Fact]
    public void Three_of_five_with_the_fix_and_the_quiz_completes_the_level()
    {
        var level = LevelWithFix();
        var progress = Build(level, Solve(level, 3, includeFix: true), modulePassed: true);

        Assert.Equal(3, progress.SolvedCount);
        Assert.True(progress.RequiredFixSolved);
        Assert.True(progress.IsComplete);
    }

    [Fact]
    public void Three_of_five_without_the_fix_does_not_complete_the_level()
    {
        var level = LevelWithFix();
        var progress = Build(level, Solve(level, 3, includeFix: false), modulePassed: true);

        Assert.Equal(3, progress.SolvedCount);
        Assert.False(progress.RequiredFixSolved);
        Assert.False(progress.IsComplete);
        Assert.Contains("depuração", progress.CompletionHint);
    }

    [Fact]
    public void Two_of_five_never_completes_even_with_the_fix_and_the_quiz()
    {
        var level = LevelWithFix();
        var progress = Build(level, Solve(level, 2, includeFix: true), modulePassed: true);

        Assert.False(progress.IsComplete);
        Assert.Contains("Resolve 1", progress.CompletionHint);
    }

    [Fact]
    public void A_level_without_a_fix_task_satisfies_the_fix_requirement()
    {
        var level = Python.Levels.First(l => l.Problems.All(p => p.Kind != ProblemKind.Fix));
        var progress = Build(level, Solve(level, level.Problems.Count, includeFix: true), modulePassed: true);

        Assert.Empty(progress.FixTasks);
        Assert.True(progress.RequiredFixSolved);
        Assert.True(progress.IsComplete);
    }

    [Fact]
    public void A_locked_level_is_never_complete()
    {
        var level = LevelWithFix();
        var progress = Build(level, Solve(level, level.Problems.Count, includeFix: true),
            modulePassed: true, unlocked: false);

        Assert.False(progress.IsComplete);
        Assert.Equal("Completa o nível anterior.", progress.CompletionHint);
    }

    [Fact]
    public void The_hint_names_the_quiz_when_only_the_quiz_is_missing()
    {
        var level = LevelWithFix();
        var progress = Build(level, Solve(level, 3, includeFix: true), modulePassed: false);

        Assert.False(progress.IsComplete);
        Assert.Contains("quiz", progress.CompletionHint);
    }
}
