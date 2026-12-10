using CodeQuest.Localization;

namespace CodeQuest.Models;

public record ProblemProgress(Problem Problem, bool Solved, bool Unlocked);

public record LevelProgress(
    int Id,
    string Title,
    string Description,
    int XpReward,
    bool Unlocked,
    IReadOnlyList<ProblemProgress> Problems,
    IReadOnlyList<TheoryQuestion> TheoryQuestions,
    int TheorySolvedCount,
    bool ModulePassed)
{
    /// <summary>
    /// Share of a level's problems that must be solved before its quiz opens. The quiz is a
    /// checkpoint after practice, not a shortcut around it: answering the 30 questions first
    /// would let a level look finished without a line of code written.
    /// </summary>
    public const double PracticeThreshold = 0.6;

    /// <summary>
    /// Share of a level's problems that must be solved for the level to count as complete.
    /// Deliberately the same 60% as the quiz gate: requiring every single problem turned the
    /// last one into a wall, and the level's real proof is the quiz plus a repaired bug.
    /// </summary>
    public const double CompletionThreshold = 0.6;

    public bool AllSolved => Problems.Count > 0 && Problems.All(p => p.Solved);

    public int SolvedCount => Problems.Count(p => p.Solved);

    /// <summary>Problems needed before the quiz opens - at least one, even in a one-problem level.</summary>
    public int RequiredForQuiz => Problems.Count == 0
        ? 0
        : Math.Max(1, (int)Math.Ceiling(Problems.Count * PracticeThreshold));

    /// <summary>Problems needed for the level to count as complete.</summary>
    public int RequiredForCompletion => Problems.Count == 0
        ? 0
        : Math.Max(1, (int)Math.Ceiling(Problems.Count * CompletionThreshold));

    /// <summary>True when enough of the level has been practised to sit the quiz.</summary>
    public bool QuizUnlocked => Unlocked && SolvedCount >= RequiredForQuiz;

    /// <summary>The debugging tasks of this level, if it has any.</summary>
    public IReadOnlyList<ProblemProgress> FixTasks => Problems.Where(p => p.Problem.Kind == ProblemKind.Fix).ToList();

    /// <summary>
    /// A level with debugging tasks is only complete once at least one of them is repaired:
    /// reading broken code is the practice that solving your own code cannot replace.
    /// Levels without a Fix task satisfy this vacuously.
    /// </summary>
    public bool RequiredFixSolved => FixTasks.Count == 0 || FixTasks.Any(f => f.Solved);

    /// <summary>
    /// A module counts as complete when 60% of its problems are solved, at least one Fix task
    /// is repaired (when the level has one), and the quiz is passed at 80%.
    /// </summary>
    public bool IsComplete => Unlocked
        && SolvedCount >= RequiredForCompletion
        && RequiredFixSolved
        && ModulePassed;

    /// <summary>What still stands between the player and a complete level, in one line.</summary>
    public string CompletionHint
    {
        get
        {
            if (!Unlocked)
                return LocalizationService.T("LevelCompletePrevious");
            if (ModulePassed && SolvedCount >= RequiredForCompletion && RequiredFixSolved)
                return "";
            if (SolvedCount < RequiredForCompletion)
                return LocalizationService.Format("LevelSolveMore", RequiredForCompletion - SolvedCount);
            if (!RequiredFixSolved)
                return LocalizationService.T("LevelFixBug");
            return LocalizationService.T("LevelPassQuiz");
        }
    }

    public string TheoryProgressText => ModulePassed
        ? LocalizationService.T("LevelTheoryPassed")
        : LocalizationService.Format(
            "LevelTheoryProgress",
            TheorySolvedCount,
            TheoryQuestions.Count,
            (int)Math.Ceiling(TheoryQuestions.Count * UserProgress.TheoryPassThreshold));

    public string StatusText => !Unlocked
        ? LocalizationService.T("ModuleStatusLocked")
        : IsComplete ? LocalizationService.T("ModuleStatusComplete") : LocalizationService.T("ModuleStatusInProgress");
}
