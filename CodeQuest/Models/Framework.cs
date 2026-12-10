namespace CodeQuest.Models;

/// <summary>One code example of a framework module, in the framework's own language.</summary>
public record FrameworkExample(string Code, string Output);

/// <summary>
/// A teaching section of a framework module. Unlike <see cref="LessonSection"/> the
/// example is not a per-language dictionary: a framework belongs to exactly one
/// language (SQL included, which <see cref="CodingLanguage"/> does not cover).
/// </summary>
public record FrameworkLessonSection(string Title, string Text, FrameworkExample? Example)
{
    public bool HasExample => Example is not null && !string.IsNullOrWhiteSpace(Example.Code);
}

public record FrameworkUseCase(string Title, string Text);

public record FrameworkMistake(string Mistake, string Why, string Fix);

/// <summary>
/// The reading challenge of a framework module. Frameworks are not executed by the
/// judge, so the expected answer is text to think about, never a judged output.
/// </summary>
public record FrameworkChallenge(string Title, string Statement, string Hint, string Expected);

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
    IReadOnlyList<TheoryQuestion> Questions,
    string WhyItMatters = "",
    IReadOnlyList<FrameworkUseCase>? UseCases = null,
    IReadOnlyList<FrameworkLessonSection>? Sections = null,
    IReadOnlyList<FrameworkMistake>? CommonMistakes = null,
    FrameworkChallenge? Challenge = null,
    IReadOnlyList<string>? KeyPoints = null)
{
    /// <summary>True when the module carries the six teaching blocks (FW-2).</summary>
    public bool HasLessonFormat => !string.IsNullOrWhiteSpace(WhyItMatters);

    public bool HasChallenge => Challenge is not null;
}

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
