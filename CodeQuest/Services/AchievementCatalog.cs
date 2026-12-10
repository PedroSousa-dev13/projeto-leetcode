using System.IO;
using CodeQuest.Localization;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Derives badges and aggregate statistics from the saved progress and the
/// content catalog. Pure functions - nothing is stored, so badges can never go
/// stale or be lost when progress is imported.
/// </summary>
public static class AchievementCatalog
{
    public static IReadOnlyList<Achievement> Evaluate(UserProgress progress, IReadOnlyList<LanguageCatalog> catalogs)
    {
        var problems = catalogs.SelectMany(c => c.Levels).SelectMany(l => l.Problems).ToList();
        var theoryCount = catalogs.SelectMany(c => c.Levels).Sum(l => l.TheoryQuestions.Count);
        var moduleCount = catalogs.Sum(c => c.Levels.Count);
        var solved = progress.SolvedProblemIds.Count;
        var theory = progress.SolvedTheoryIds.Count;
        var passed = progress.PassedModules.Count;
        var languagesTouched = catalogs.Count(c =>
            c.Levels.SelectMany(l => l.Problems).Any(p => progress.SolvedProblemIds.Contains(p.Id)));

        return
        [
            Badge("first-solve", "BadgeFirstSolve", solved, 1),
            Badge("ten-solves", "BadgeTenSolves", solved, 10),
            Badge("twentyfive-solves", "BadgeTwentyFiveSolves", solved, 25),
            Badge("all-solves", "BadgeAllSolves", solved, problems.Count, problems.Count),
            Badge("first-theory", "BadgeFirstTheory", theory, 1),
            Badge("theory-100", "BadgeTheory100", theory, 100),
            Badge("all-theory", "BadgeAllTheory", theory, theoryCount, theoryCount),
            Badge("first-module", "BadgeFirstModule", passed, 1),
            Badge("all-modules", "BadgeAllModules", passed, moduleCount, moduleCount),
            Badge("polyglot", "BadgePolyglot", languagesTouched, catalogs.Count, catalogs.Count),
            Badge("streak-3", "BadgeStreak3", progress.CurrentStreak, 3),
            Badge("streak-7", "BadgeStreak7", progress.CurrentStreak, 7),
            Badge("level-5", "BadgeLevel5", progress.PlayerLevel, 5),
            Badge("level-10", "BadgeLevel10", progress.PlayerLevel, 10),
        ];
    }

    /// <summary>
    /// Builds a badge from its progress and its translation key. The description
    /// receives the totals the catalog wants to show, if it has placeholders.
    /// </summary>
    private static Achievement Badge(string id, string key, int progress, int target, params object?[] args) =>
        new(id,
            LocalizationService.T(key + "Title"),
            args.Length == 0 ? LocalizationService.T(key + "Desc") : LocalizationService.Format(key + "Desc", args),
            Icon(id),
            progress,
            target);

    /// <summary>Absolute path of a badge icon shipped with the app.</summary>
    public static string Icon(string id) =>
        Path.Combine(AppContext.BaseDirectory, "Assets", "badges", $"{id}.png");

    /// <summary>
    /// Totals for a set of language catalogs. The extra counts let a page aggregate a second
    /// world (the framework exercises, questions and modules) without duplicating this logic.
    /// </summary>
    public static ProgressStatistics Summarize(
        UserProgress progress,
        IReadOnlyList<LanguageCatalog> catalogs,
        int extraProblems = 0,
        int extraTheory = 0,
        int extraModules = 0) =>
        new(
            progress.TotalXp,
            progress.PlayerLevel,
            progress.CurrentStreak,
            progress.SolvedProblemIds.Count,
            catalogs.SelectMany(c => c.Levels).Sum(l => l.Problems.Count) + extraProblems,
            progress.SolvedTheoryIds.Count,
            catalogs.SelectMany(c => c.Levels).Sum(l => l.TheoryQuestions.Count) + extraTheory,
            progress.PassedModules.Count,
            catalogs.Sum(c => c.Levels.Count) + extraModules);
}
