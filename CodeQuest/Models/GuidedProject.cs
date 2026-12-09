namespace CodeQuest.Models;

/// <summary>One step of a guided project: an existing exercise plus what it proves.</summary>
public record GuidedProjectStep(string ProblemId, string Title, string Goal);

/// <summary>
/// A short sequence of exercises that build one thing end to end, with a verifiable
/// output at every step. Deliberately made of exercises that already run on the judge:
/// a project that cannot be checked is a tutorial, not practice.
/// </summary>
public record GuidedProject(string Title, string Summary, IReadOnlyList<GuidedProjectStep> Steps);
