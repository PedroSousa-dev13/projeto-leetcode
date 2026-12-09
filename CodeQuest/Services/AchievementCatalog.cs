using System.IO;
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
            new("first-solve", "Primeiros Passos", "Resolve o teu primeiro problema de código.", Icon("first-solve"), solved, 1),
            new("ten-solves", "Aprendiz", "Resolve 10 problemas de código.", Icon("ten-solves"), solved, 10),
            new("twentyfive-solves", "Mestre do Código", "Resolve 25 problemas de código.", Icon("twentyfive-solves"), solved, 25),
            new("all-solves", "Complecionista", $"Resolve os {problems.Count} problemas de código.", Icon("all-solves"), solved, problems.Count),
            new("first-theory", "Curioso da Teoria", "Responde à tua primeira pergunta de teoria.", Icon("first-theory"), theory, 1),
            new("theory-100", "Estudioso", "Responde a 100 perguntas de teoria.", Icon("theory-100"), theory, 100),
            new("all-theory", "Campeão dos Quizzes", $"Responde às {theoryCount} perguntas de teoria.", Icon("all-theory"), theory, theoryCount),
            new("first-module", "Módulo Limpo", "Passa o teu primeiro módulo de teoria a 80%.", Icon("first-module"), passed, 1),
            new("all-modules", "Mestre dos Módulos", $"Passa os {moduleCount} módulos de teoria.", Icon("all-modules"), passed, moduleCount),
            new("polyglot", "Poliglota", "Resolve um problema nas 4 linguagens.", Icon("polyglot"), languagesTouched, catalogs.Count),
            new("streak-3", "Em Marcha", "Mantém uma streak de 3 dias.", Icon("streak-3"), progress.CurrentStreak, 3),
            new("streak-7", "Imparável", "Mantém uma streak de 7 dias.", Icon("streak-7"), progress.CurrentStreak, 7),
            new("level-5", "Estrela em Ascensão", "Chega ao nível 5 de jogador.", Icon("level-5"), progress.PlayerLevel, 5),
            new("level-10", "Lenda", "Chega ao nível 10 de jogador.", Icon("level-10"), progress.PlayerLevel, 10),
        ];
    }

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
