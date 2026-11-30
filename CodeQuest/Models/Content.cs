namespace CodeQuest.Models;

public record TestCase(string Input, string ExpectedOutput);

public record Problem(
    string Id,
    string Title,
    string Description,
    string StarterCode,
    int XpReward,
    IReadOnlyList<TestCase> TestCases,
    IReadOnlyList<string> Hints);

public record Level(
    int Id,
    string Title,
    string Description,
    int XpReward,
    IReadOnlyList<Problem> Problems);

public record LanguageCatalog(
    CodingLanguage Language,
    IReadOnlyList<Level> Levels);
