namespace CodeQuest.Models;

/// <summary>
/// One judged case.
/// <para>
/// <paramref name="ExpectedOutput"/> may be <c>null</c> on a <b>hidden</b> case: the expectation
/// is then derived from the problem's reference solution at run time. That keeps the answer out
/// of the JSON the player can read, and lets big cases exist without bloating the content files.
/// </para>
/// </summary>
public record TestCase(string Input, string? ExpectedOutput, bool Hidden = false)
{
    /// <summary>True when the expected output still has to be computed from the reference solution.</summary>
    public bool NeedsDerivation => Hidden && ExpectedOutput is null;

    /// <summary>Hidden cases are counted and named but never shown with their expectation.</summary>
    public bool IsVisible => !Hidden;
}

/// <summary>A single-answer theory question (multiple choice, or true/false as a 2-option choice).</summary>
public record TheoryQuestion(
    string Id,
    string Prompt,
    IReadOnlyList<string> Choices,
    int CorrectIndex,
    string Explanation,
    int XpReward);

/// <summary>
/// How a problem is practised. <see cref="Write"/> starts from an empty template;
/// <see cref="Fix"/> starts from code that compiles and runs but is <b>wrong</b> — the
/// player has to read it, find the defect and repair it.
/// </summary>
public enum ProblemKind
{
    Write,
    Fix,
}

public record Problem(
    string Id,
    string Title,
    string Description,
    string StarterCode,
    int XpReward,
    IReadOnlyList<TestCase> TestCases,
    IReadOnlyList<string> Hints,
    string? ReferenceSolution = null,
    ProblemKind Kind = ProblemKind.Write,
    int Difficulty = 2)
{
    /// <summary>Visible cases only — what the UI may list with input and expected output.</summary>
    public IReadOnlyList<TestCase> VisibleTestCases => TestCases.Where(t => t.IsVisible).ToList();

    public int HiddenCaseCount => TestCases.Count(t => !t.IsVisible);
}

public record Level(
    int Id,
    string Title,
    string Description,
    int XpReward,
    IReadOnlyList<Problem> Problems,
    IReadOnlyList<TheoryQuestion> TheoryQuestions);

public record LanguageCatalog(
    CodingLanguage Language,
    IReadOnlyList<Level> Levels);
