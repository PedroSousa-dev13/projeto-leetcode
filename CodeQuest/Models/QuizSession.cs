namespace CodeQuest.Models;

/// <summary>
/// The latest attempt at a theory module. Saved while answering so a quiz can be
/// resumed, and kept (Finished) afterwards so the Home page can summarise it.
/// </summary>
public record QuizSession(
    CodingLanguage Language,
    int LevelId,
    int CurrentIndex,
    int CorrectCount,
    int SessionXp,
    bool Finished,
    bool Passed,
    DateTimeOffset UpdatedAt);
