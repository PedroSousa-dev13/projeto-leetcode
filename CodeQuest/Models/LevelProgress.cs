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
    public bool AllSolved => Problems.Count > 0 && Problems.All(p => p.Solved);

    /// <summary>A module counts as complete when every problem is solved and the quiz is passed at 80%.</summary>
    public bool IsComplete => AllSolved && ModulePassed;

    public string TheoryProgressText => ModulePassed
        ? "✔ Quiz passado"
        : $"{TheorySolvedCount}/{TheoryQuestions.Count} respondidas · precisa de {(int)Math.Ceiling(TheoryQuestions.Count * UserProgress.TheoryPassThreshold)} certas";

    public string StatusText => !Unlocked ? "Bloqueado" : IsComplete ? "Completo" : "Em curso";
}
