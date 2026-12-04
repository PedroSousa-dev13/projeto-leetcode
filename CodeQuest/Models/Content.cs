namespace CodeQuest.Models;

public record TestCase(string Input, string ExpectedOutput);

/// <summary>A single-answer theory question (multiple choice, or true/false as a 2-option choice).</summary>
public record TheoryQuestion(
    string Id,
    string Prompt,
    IReadOnlyList<string> Choices,
    int CorrectIndex,
    string Explanation,
    int XpReward);

public record Problem(
    string Id,
    string Title,
    string Description,
    string StarterCode,
    int XpReward,
    IReadOnlyList<TestCase> TestCases,
    IReadOnlyList<string> Hints,
    string? ReferenceSolution = null);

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
