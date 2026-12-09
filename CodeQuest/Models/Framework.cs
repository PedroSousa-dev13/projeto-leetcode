namespace CodeQuest.Models;

/// <summary>
/// One module of a framework track: the reading that teaches the concept plus the
/// theory questions that practise it. Frameworks are not executed by the judge —
/// they need package managers and a network — so the practice is code reading,
/// which is exactly what <see cref="TheoryQuestion"/> already models.
/// </summary>
public record FrameworkModule(
    string Id,
    int Number,
    string Title,
    string Description,
    IReadOnlyList<string> Reading,
    IReadOnlyList<TheoryQuestion> Questions);

/// <summary>
/// A framework/technology track shown in the "Frameworks" tab: Django, Spring Boot,
/// PostgreSQL and friends, grouped by the language they belong to.
/// </summary>
public record Framework(
    string Id,
    string Name,
    string Icon,
    string AccentColor,
    string Language,
    string Tagline,
    IReadOnlyList<FrameworkModule> Modules)
{
    /// <summary>Every question of the track, in module order.</summary>
    public IEnumerable<TheoryQuestion> AllQuestions => Modules.SelectMany(m => m.Questions);
}
