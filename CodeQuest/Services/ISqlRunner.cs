using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Runs SQL exercises against an in-memory SQLite database seeded with Content/sql/schema.sql.
/// It implements the same contract as the other judges, so the problem page, XP and progress
/// need no changes.
/// </summary>
public interface ISqlRunner
{
    Task<RunResult> RunAsync(string sql, IReadOnlyList<TestCase> testCases, CancellationToken ct = default);
}
