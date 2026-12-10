using CodeQuest.Models;

namespace CodeQuest.Services;

public interface IProgressStore
{
    /// <summary>Raised after progress changes (solve, theory answer, module result) so the HUD can react.</summary>
    event EventHandler? ProgressChanged;

    UserProgress Get();

    bool IsSolved(string problemId);

    /// <summary>
    /// Records a first-time solve: awards XP and updates the daily streak.
    /// Returns the XP earned, or 0 when the problem was already solved before.
    /// </summary>
    int RecordSolve(string problemId, int xpReward, DateOnly today);

    bool IsTheorySolved(string questionId);

    /// <summary>
    /// Records a first-time correct theory answer: awards XP and updates the streak.
    /// Returns the XP earned, or 0 when the question was already answered before.
    /// </summary>
    int RecordTheorySolve(string questionId, int xpReward, DateOnly today);

    /// <summary>
    /// Records the outcome of a full theory quiz for one module. A module is passed at 80% correct.
    /// Passing for the first time awards the completion bonus. Always keeps the best score.
    /// </summary>
    TheorySessionOutcome RecordTheorySession(
        string languageSlug, int levelId, int correctCount, int totalCount, int completionBonus, DateOnly today);

    bool IsModulePassed(string languageSlug, int levelId);

    /// <summary>The most recently touched quiz attempt, or null when none exists.
    /// Pass a language slug or framework id to restrict it to one track.</summary>
    QuizSession? GetLastQuizSession(string? trackKey = null);

    /// <summary>Inserts or updates the attempt for its language + level.</summary>
    void SaveQuizSession(QuizSession session);

    /// <summary>Preferências de aparência (tema e cor de destaque), com valores por omissão.</summary>
    AppearanceSettings GetAppearance();

    /// <summary>Guarda as preferências de aparência.</summary>
    void SaveAppearance(AppearanceSettings settings);

    /// <summary>O modo da sidebar (linguagens ou frameworks) escolhido na sessão anterior.</summary>
    NavMode GetNavMode();

    /// <summary>Guarda o modo da sidebar para o próximo arranque.</summary>
    void SaveNavMode(NavMode mode);

    /// <summary>Serializes all persisted progress as a portable JSON document.</summary>
    string ExportProgressJson();

    /// <summary>
    /// Restores progress from a document produced by <see cref="ExportProgressJson"/>.
    /// Replaces the current progress; throws on malformed or unsupported input.
    /// </summary>
    ProgressImportResult ImportProgressJson(string json);
}