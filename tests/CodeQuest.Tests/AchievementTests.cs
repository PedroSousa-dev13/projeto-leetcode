using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

public class AchievementTests
{
    private static readonly IReadOnlyList<LanguageCatalog> Catalogs = new LevelCatalog().GetAll();

    private static UserProgress Progress(
        int xp = 0,
        int streak = 0,
        IEnumerable<string>? solved = null,
        IEnumerable<string>? theory = null,
        IEnumerable<string>? modules = null) =>
        new(xp,
            UserProgress.LevelForXp(xp),
            streak,
            streak > 0 ? new DateOnly(2026, 12, 4) : null,
            new HashSet<string>(solved ?? []),
            new HashSet<string>(theory ?? []),
            new HashSet<string>(modules ?? []));

    [Fact]
    public void Empty_progress_earns_nothing_but_every_badge_has_a_target()
    {
        var badges = AchievementCatalog.Evaluate(UserProgress.Empty, Catalogs);

        Assert.NotEmpty(badges);
        Assert.All(badges, b => Assert.False(b.Earned));
        Assert.All(badges, b => Assert.True(b.Target > 0));
        Assert.Equal(badges.Count, badges.Select(b => b.Id).Distinct().Count());
    }

    [Fact]
    public void Solving_problems_earns_the_milestones_in_order()
    {
        var problems = Catalogs[0].Levels.SelectMany(l => l.Problems).Select(p => p.Id).ToList();

        var one = AchievementCatalog.Evaluate(Progress(solved: problems.Take(1)), Catalogs);
        Assert.True(one.Single(b => b.Id == "first-solve").Earned);
        Assert.False(one.Single(b => b.Id == "ten-solves").Earned);

        var ten = AchievementCatalog.Evaluate(Progress(solved: problems.Take(10)), Catalogs);
        Assert.True(ten.Single(b => b.Id == "ten-solves").Earned);
        Assert.False(ten.Single(b => b.Id == "twentyfive-solves").Earned);
    }

    [Fact]
    public void Polyglot_needs_one_problem_in_every_language()
    {
        var firstOfEach = Catalogs.Select(c => c.Levels[0].Problems[0].Id).ToList();

        var two = AchievementCatalog.Evaluate(Progress(solved: firstOfEach.Take(2)), Catalogs);
        Assert.False(two.Single(b => b.Id == "polyglot").Earned);

        var all = AchievementCatalog.Evaluate(Progress(solved: firstOfEach), Catalogs);
        Assert.True(all.Single(b => b.Id == "polyglot").Earned);
    }

    [Fact]
    public void Content_badges_require_everything()
    {
        var allProblems = Catalogs.SelectMany(c => c.Levels).SelectMany(l => l.Problems).Select(p => p.Id).ToList();
        var allTheory = Catalogs.SelectMany(c => c.Levels).SelectMany(l => l.TheoryQuestions).Select(q => q.Id).ToList();
        var allModules = Catalogs
            .SelectMany(c => c.Levels.Select(l => UserProgress.ModuleKey(c.Language.Slug(), l.Id)))
            .ToList();

        var badges = AchievementCatalog
            .Evaluate(Progress(solved: allProblems, theory: allTheory, modules: allModules), Catalogs)
            .Where(b => b.Id is "all-solves" or "all-theory" or "all-modules")
            .ToList();

        Assert.All(badges, b => Assert.True(b.Earned, b.Id));
    }

    [Fact]
    public void Streak_and_level_badges_track_their_numbers()
    {
        // 1000 XP is player level 5
        var badges = AchievementCatalog.Evaluate(Progress(xp: 1000, streak: 7), Catalogs);

        Assert.True(badges.Single(b => b.Id == "streak-3").Earned);
        Assert.True(badges.Single(b => b.Id == "streak-7").Earned);
        Assert.True(badges.Single(b => b.Id == "level-5").Earned);
        Assert.False(badges.Single(b => b.Id == "level-10").Earned);
    }

    [Fact]
    public void Summary_uses_the_catalog_totals()
    {
        var stats = AchievementCatalog.Summarize(UserProgress.Empty, Catalogs);

        // 6 linguagens: 485 problemas, 5040 perguntas de teoria e 168 modulos.
        Assert.Equal(485, stats.ProblemsTotal);
        Assert.Equal(5040, stats.TheoryTotal);
        Assert.Equal(168, stats.ModulesTotal);
        Assert.Equal(0, stats.ProblemsSolved);
        Assert.Equal(1, stats.PlayerLevel);
        Assert.Equal("0 / 485", stats.ProblemsText);
    }
}
