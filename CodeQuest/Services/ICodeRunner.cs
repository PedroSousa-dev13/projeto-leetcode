using CodeQuest.Models;

namespace CodeQuest.Services;

public interface ICodeRunner
{
    Task<RunResult> RunAsync(
        CodingLanguage language,
        string code,
        IReadOnlyList<TestCase> testCases,
        CancellationToken ct = default);
}