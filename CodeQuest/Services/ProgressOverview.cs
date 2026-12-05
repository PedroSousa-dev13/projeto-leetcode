using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Shared shaping of progress into per-level view data, used by the Exercises,
/// Quizzes and Level pages. A level unlocks only when the previous one is
/// complete (all problems solved and the theory module passed).
/// </summary>
public static class ProgressOverview
{
    public static IReadOnlyList<LevelProgress> BuildLevels(LanguageCatalog catalog, UserProgress progress)
    {
        var solved = progress.SolvedProblemIds;
        var theorySolved = progress.SolvedTheoryIds;
        var levels = new List<LevelProgress>();
        var previousComplete = true;

        foreach (var level in catalog.Levels)
        {
            var problems = level.Problems
                .Select(p => new ProblemProgress(p, solved.Contains(p.Id), previousComplete))
                .ToList();

            var theoryCount = level.TheoryQuestions.Count(q => theorySolved.Contains(q.Id));
            var modulePassed = progress.PassedModules.Contains(
                UserProgress.ModuleKey(catalog.Language.Slug(), level.Id));

            var levelProgress = new LevelProgress(
                level.Id, level.Title, level.Description, level.XpReward,
                Unlocked: previousComplete,
                problems,
                level.TheoryQuestions,
                theoryCount,
                modulePassed);

            levels.Add(levelProgress);
            previousComplete = levelProgress.IsComplete;
        }

        return levels;
    }
}
