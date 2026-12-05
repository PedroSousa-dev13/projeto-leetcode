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
}