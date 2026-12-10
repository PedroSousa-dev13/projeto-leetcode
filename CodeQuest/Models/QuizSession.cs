namespace CodeQuest.Models;

/// <summary>
/// The latest attempt at a theory module. Saved while answering so a quiz can be
/// resumed, and kept (Finished) afterwards so the Home page can summarise it.
/// <para>
/// <paramref name="TrackKey"/> is a language slug ("python") for the Quizzes tab or a
/// framework id ("axum") for the Frameworks tab - the same opaque key the progress
/// store already uses to record modules.
/// </para>
/// </summary>
public record QuizSession(
    string TrackKey,
    int LevelId,
    int CurrentIndex,
    int CorrectCount,
    int SessionXp,
    bool Finished,
    bool Passed,
    DateTimeOffset UpdatedAt);
