using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

public class ProgressOverviewTests
{
    private static readonly LanguageCatalog Python = new LevelCatalog().Get(CodingLanguage.Python);

    [Fact]
    public void First_level_is_unlocked_and_the_rest_are_locked()
    {
        var levels = ProgressOverview.BuildLevels(Python, UserProgress.Empty);

        Assert.Equal(Python.Levels.Count, levels.Count);
        Assert.True(levels[0].Unlocked);
        Assert.All(levels.Skip(1), l => Assert.False(l.Unlocked));
        Assert.All(levels, l => Assert.False(l.IsComplete));
    }

    [Fact]
    public void Solving_the_problems_alone_does_not_unlock_the_next_level()
    {
        var first = Python.Levels[0];
        var progress = new UserProgress(0, 1, 0, null,
            first.Problems.Select(p => p.Id).ToHashSet(),
            new HashSet<string>(),
            new HashSet<string>());

        var levels = ProgressOverview.BuildLevels(Python, progress);

        Assert.True(levels[0].AllSolved);
        Assert.False(levels[0].IsComplete); // quiz not passed yet
        Assert.False(levels[1].Unlocked);
    }

    [Fact]
    public void Passing_the_quiz_alone_does_not_unlock_the_next_level()
    {
        var first = Python.Levels[0];
        var progress = new UserProgress(0, 1, 0, null,
            new HashSet<string>(),
            new HashSet<string>(),
            new HashSet<string> { UserProgress.ModuleKey("python", first.Id) });

        var levels = ProgressOverview.BuildLevels(Python, progress);

        Assert.True(levels[0].ModulePassed);
        Assert.False(levels[0].IsComplete); // problems not solved
        Assert.False(levels[1].Unlocked);
    }

    [Fact]
    public void Completing_a_level_unlocks_the_next()
    {
        var first = Python.Levels[0];
        var progress = new UserProgress(0, 1, 0, null,
            first.Problems.Select(p => p.Id).ToHashSet(),
            new HashSet<string>(),
            new HashSet<string> { UserProgress.ModuleKey("python", first.Id) });

        var levels = ProgressOverview.BuildLevels(Python, progress);

        Assert.True(levels[0].IsComplete);
        Assert.True(levels[1].Unlocked);
        Assert.False(levels[2].Unlocked);
    }

    [Fact]
    public void The_quiz_is_closed_until_enough_of_the_level_is_solved()
    {
        var first = Python.Levels[0];
        var levels = ProgressOverview.BuildLevels(Python, UserProgress.Empty);

        // nada resolvido: o quiz nao abre, e o jogador sabe quanto falta
        Assert.False(levels[0].QuizUnlocked);
        Assert.Equal(4, levels[0].Problems.Count);
        Assert.Equal(3, levels[0].RequiredForQuiz); // ceil(4 * 0.6)
        Assert.Equal(0, levels[0].SolvedCount);
    }

    [Fact]
    public void Solving_sixty_percent_of_the_level_opens_its_quiz()
    {
        var first = Python.Levels[0];
        var half = first.Problems.Take(first.Problems.Count - 1).Select(p => p.Id).ToHashSet();
        var all = first.Problems.Select(p => p.Id).ToHashSet();

        var twoOfThree = ProgressOverview.BuildLevels(Python, new UserProgress(0, 1, 0, null,
            half, new HashSet<string>(), new HashSet<string>()));
        var allOfThem = ProgressOverview.BuildLevels(Python, new UserProgress(0, 1, 0, null,
            all, new HashSet<string>(), new HashSet<string>()));

        Assert.True(twoOfThree[0].QuizUnlocked);
        Assert.True(allOfThem[0].QuizUnlocked);
        // abrir o quiz nao passa o nivel: isso exige as 30 perguntas
        Assert.False(allOfThem[0].IsComplete);
    }

    [Fact]
    public void A_locked_level_keeps_its_quiz_closed_even_with_every_problem_solved()
    {
        // progresso impossivel em jogo, mas tem de ser seguro: nivel 2 bloqueado com
        // os problemas todos resolvidos nao pode abrir o quiz do nivel 2
        var second = Python.Levels[1];
        var progress = new UserProgress(0, 1, 0, null,
            second.Problems.Select(p => p.Id).ToHashSet(),
            new HashSet<string>(),
            new HashSet<string>());

        var levels = ProgressOverview.BuildLevels(Python, progress);

        Assert.False(levels[1].Unlocked);
        Assert.False(levels[1].QuizUnlocked);
    }
}