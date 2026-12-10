using System.Globalization;
using System.IO;
using CodeQuest.Localization;
using CodeQuest.Models;
using Microsoft.Data.Sqlite;

namespace CodeQuest.Services;

/// <summary>
/// Executes SQL exercises on an in-process SQLite database. Each test case gets a fresh
/// in-memory database seeded from Content/sql/schema.sql; rows are compared as
/// tab-separated text, so a query's output looks exactly like stdout in the other judges.
/// </summary>
public class SqlRunner : ISqlRunner
{
    private const int MaxOutputChars = 64_000;
    private readonly Lazy<string> _schema;

    public SqlRunner()
        : this(Path.Combine(AppContext.BaseDirectory, "Content", "sql", "schema.sql"))
    {
    }

    public SqlRunner(string schemaPath)
    {
        _schema = new Lazy<string>(() => File.ReadAllText(schemaPath));
    }

    public Task<RunResult> RunAsync(string sql, IReadOnlyList<TestCase> testCases, CancellationToken ct = default)
    {
        if (testCases.Count == 0)
            return Task.FromResult(new RunResult(RunStatus.Failed, [], LocalizationService.T("RunNoTestCases")));
        if (string.IsNullOrWhiteSpace(sql))
            return Task.FromResult(new RunResult(RunStatus.RuntimeError, [], LocalizationService.T("RunEmptyQuery")));

        var results = new List<TestCaseResult>();
        foreach (var testCase in testCases)
        {
            ct.ThrowIfCancellationRequested();

            string actual;
            string? error = null;
            try
            {
                using var connection = new SqliteConnection("Data Source=:memory:");
                connection.Open();

                using (var seed = connection.CreateCommand())
                {
                    seed.CommandText = _schema.Value;
                    seed.ExecuteNonQuery();
                }

                // O enunciado pode pedir ao aluno que use a entrada como filtro:
                // ':input' e substituído pelo texto do caso de teste.
                var query = sql.Replace(":input", testCase.Input, StringComparison.Ordinal);
                using var command = connection.CreateCommand();
                command.CommandText = query;
                using var reader = command.ExecuteReader();
                actual = ReadRows(reader);
            }
            catch (Exception ex)
            {
                actual = "";
                error = ex.Message;
            }

            bool passed = error is null && Normalize(actual) == Normalize(testCase.ExpectedOutput);
            results.Add(new TestCaseResult(testCase, passed, error is null ? actual : error, error));
        }

        var status = results.All(r => r.Passed) ? RunStatus.Passed : RunStatus.Failed;
        return Task.FromResult(new RunResult(status, results, null));
    }

    /// <summary>Turns the result set into the same shape as the stdout of the other judges.</summary>
    private static string ReadRows(SqliteDataReader reader)
    {
        var rows = new List<string>();
        int length = 0;

        while (reader.Read())
        {
            var cells = new string[reader.FieldCount];
            for (int i = 0; i < reader.FieldCount; i++)
            {
                var value = reader.IsDBNull(i)
                    ? "NULL"
                    : Convert.ToString(reader.GetValue(i), CultureInfo.InvariantCulture) ?? "";
                cells[i] = value;
            }
            var line = string.Join('\t', cells);
            length += line.Length + 1;
            if (length > MaxOutputChars)
            {
                rows.Add("...output truncated (too long)...");
                break;
            }
            rows.Add(line);
        }

        return rows.Count == 0 ? "" : string.Join("\n", rows) + "\n";
    }

    private static string Normalize(string? text)
    {
        if (string.IsNullOrEmpty(text))
            return "";

        var lines = text.Replace("\r\n", "\n").Split('\n').Select(l => l.TrimEnd()).ToList();
        while (lines.Count > 0 && lines[^1].Length == 0)
            lines.RemoveAt(lines.Count - 1);
        return string.Join('\n', lines);
    }
}
