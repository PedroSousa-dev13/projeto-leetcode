namespace CodeQuest.Models;

/// <summary>
/// The executable exercises of one framework. They run on the same judge as the
/// language problems - standard library only - and practise the mechanism behind
/// the framework (resolving a route, injecting dependencies, extracting a path)
/// rather than the framework itself.
/// </summary>
public record FrameworkExerciseTrack(
    string FrameworkId,
    CodingLanguage Language,
    bool IsSql,
    IReadOnlyList<Problem> Problems,
    GuidedProject? Project = null);
