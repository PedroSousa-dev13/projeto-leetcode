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
            new("first-solve", "First Steps", "Solve your first coding problem.", "👣", solved, 1),
            new("ten-solves", "Code Apprentice", "Solve 10 coding problems.", "⚔️", solved, 10),
            new("twentyfive-solves", "Code Master", "Solve 25 coding problems.", "🏅", solved, 25),
            new("all-solves", "Completionist", $"Solve all {problems.Count} coding problems.", "👑", solved, problems.Count),
            new("first-theory", "Theory Rookie", "Answer your first theory question.", "🧠", theory, 1),
            new("theory-100", "Theory Scholar", "Answer 100 theory questions.", "📚", theory, 100),
            new("all-theory", "Quiz Champion", $"Answer all {theoryCount} theory questions.", "🎓", theory, theoryCount),
            new("first-module", "Module Clear", "Pass your first theory module at 80%.", "✅", passed, 1),
            new("all-modules", "Module Master", $"Pass all {moduleCount} theory modules.", "💎", passed, moduleCount),
            new("polyglot", "Polyglot", "Solve a problem in all 4 languages.", "🌍", languagesTouched, catalogs.Count),
            new("streak-3", "On a Roll", "Keep a 3-day streak.", "🔥", progress.CurrentStreak, 3),
            new("streak-7", "Unstoppable", "Keep a 7-day streak.", "🚀", progress.CurrentStreak, 7),
            new("level-5", "Rising Star", "Reach player level 5.", "⭐", progress.PlayerLevel, 5),
            new("level-10", "Legend", "Reach player level 10.", "🏆", progress.PlayerLevel, 10),
        ];
    }

    public static ProgressStatistics Summarize(UserProgress progress, IReadOnlyList<LanguageCatalog> catalogs) =>
        new(
            progress.TotalXp,
            progress.PlayerLevel,
            progress.CurrentStreak,
            progress.SolvedProblemIds.Count,
            catalogs.SelectMany(c => c.Levels).Sum(l => l.Problems.Count),
            progress.SolvedTheoryIds.Count,
            catalogs.SelectMany(c => c.Levels).Sum(l => l.TheoryQuestions.Count),
            progress.PassedModules.Count,
            catalogs.Sum(c => c.Levels.Count));
}
