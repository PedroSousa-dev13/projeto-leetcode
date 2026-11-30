namespace CodeQuest.Models;

public enum RunStatus
{
    Passed,
    Failed,
    CompileError,
    RuntimeError,
    Timeout,
    RuntimeMissing
}

public record TestCaseResult(TestCase TestCase, bool Passed, string ActualOutput, string? Error);

public record RunResult(RunStatus Status, IReadOnlyList<TestCaseResult> Results, string? ErrorOutput)
{
    public bool AllPassed => Status == RunStatus.Passed && Results.Count > 0 && Results.All(r => r.Passed);

    public static RunResult MissingRuntime(string message) =>
        new(RunStatus.RuntimeMissing, [], message);
}
