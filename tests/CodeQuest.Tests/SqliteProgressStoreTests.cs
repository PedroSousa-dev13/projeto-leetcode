using System.IO;
using CodeQuest.Models;
using CodeQuest.Services;
using Microsoft.Data.Sqlite;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Every test gets an isolated database via CODEQUEST_DATA_DIR, so runs are
/// repeatable and the player's real progress is never touched.
/// </summary>
public class SqliteProgressStoreTests : IDisposable
{
    private readonly string _dataDir;
    private readonly string? _previous;

    public SqliteProgressStoreTests()
    {
        _dataDir = Path.Combine(Path.GetTempPath(), "codequest-tests", Guid.NewGuid().ToString("N"));
        _previous = Environment.GetEnvironmentVariable("CODEQUEST_DATA_DIR");
        Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", _dataDir);
    }

    public void Dispose()
    {
        Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", _previous);
        try { Directory.Delete(_dataDir, recursive: true); } catch { /* best effort */ }
    }

    private static DateOnly Day1 => new(2026, 12, 1);
    private static DateOnly Day2 => new(2026, 12, 2);
    private static DateOnly Day4 => new(2026, 12, 4);

    [Fact]
    public void RecordSolve_awards_xp_on_the_first_solve_only()
    {
        var store = new SqliteProgressStore();

        Assert.Equal(50, store.RecordSolve("py-1-1", 50, Day1));
        Assert.Equal(0, store.RecordSolve("py-1-1", 50, Day1));
        Assert.Equal(0, store.RecordSolve("py-1-1", 50, Day2));
        Assert.True(store.IsSolved("py-1-1"));
        Assert.False(store.IsSolved("py-1-2"));
        Assert.Equal(50, store.Get().TotalXp);
    }

    [Fact]
    public void RecordSolve_accumulates_xp_and_levels_the_player()
    {
        var store = new SqliteProgressStore();
        store.RecordSolve("py-1-1", 50, Day1);
        store.RecordSolve("py-1-2", 150, Day1);

        var progress = store.Get();
        Assert.Equal(200, progress.TotalXp);
        Assert.Equal(3, progress.PlayerLevel);
    }

    [Fact]
    public void Streak_advances_on_consecutive_days_and_resets_after_a_gap()
    {
        var store = new SqliteProgressStore();
        store.RecordSolve("a", 10, Day1);
        Assert.Equal(1, store.Get().CurrentStreak);

        store.RecordSolve("b", 10, Day2);
        Assert.Equal(2, store.Get().CurrentStreak);

        // two more days without activity -> back to 1
        store.RecordSolve("c", 10, Day4);
        Assert.Equal(1, store.Get().CurrentStreak);

        // same day does not change the streak
        store.RecordSolve("d", 10, Day4);
        Assert.Equal(1, store.Get().CurrentStreak);
    }

    [Fact]
    public void Theory_solve_awards_xp_once_per_question()
    {
        var store = new SqliteProgressStore();

        Assert.Equal(15, store.RecordTheorySolve("python-1-t1", 15, Day1));
        Assert.Equal(0, store.RecordTheorySolve("python-1-t1", 15, Day1));
        Assert.True(store.IsTheorySolved("python-1-t1"));
        Assert.False(store.IsTheorySolved("python-1-t2"));
    }

    [Fact]
    public void Theory_session_passes_at_80_percent_and_awards_the_bonus_once()
    {
        var store = new SqliteProgressStore();
        var level = store.RecordTheorySession("python", 1, 24, 30, 100, Day1);

        Assert.True(level.Passed);
        Assert.Equal(100, level.CompletionXp);
        Assert.Equal(24, level.BestCorrect);
        Assert.True(store.IsModulePassed("python", 1));

        // replaying a passed module gives no new bonus
        var again = store.RecordTheorySession("python", 1, 29, 30, 100, Day2);
        Assert.True(again.Passed);
        Assert.Equal(0, again.CompletionXp);
        Assert.Equal(29, again.BestCorrect); // best score still improves
        Assert.Contains("python:1", store.Get().PassedModules);
    }

    [Fact]
    public void Theory_session_below_80_percent_fails_and_keeps_the_best_score()
    {
        var store = new SqliteProgressStore();

        var fail = store.RecordTheorySession("python", 2, 23, 30, 100, Day1);
        Assert.False(fail.Passed);
        Assert.Equal(0, fail.CompletionXp);
        Assert.False(store.IsModulePassed("python", 2));

        var pass = store.RecordTheorySession("python", 2, 24, 30, 100, Day2);
        Assert.True(pass.Passed);
        Assert.Equal(100, pass.CompletionXp);
    }

    [Fact]
    public void Empty_session_cannot_pass()
    {
        var store = new SqliteProgressStore();
        var outcome = store.RecordTheorySession("python", 3, 0, 0, 100, Day1);
        Assert.False(outcome.Passed);
    }

    [Fact]
    public void Export_and_import_round_trips_everything()
    {
        var store = new SqliteProgressStore();
        store.RecordSolve("py-1-1", 50, Day1);
        store.RecordTheorySolve("python-1-t1", 15, Day1);
        store.RecordTheorySession("python", 1, 25, 30, 100, Day1);
        store.SaveQuizSession(new QuizSession("python", 1, 7, 5, 75, false, false, DateTimeOffset.Now));
        var before = store.Get();
        var json = store.ExportProgressJson();

        // pollute the database, then restore the exported snapshot
        store.RecordSolve("py-9-9", 999, Day2);
        store.RecordTheorySession("cpp", 6, 10, 30, 100, Day2);

        var result = store.ImportProgressJson(json);

        var after = store.Get();
        Assert.Equal(before.TotalXp, after.TotalXp);
        Assert.Equal(before.CurrentStreak, after.CurrentStreak);
        Assert.Equal(before.LastActivityDate, after.LastActivityDate);
        Assert.True(store.IsSolved("py-1-1"));
        Assert.False(store.IsSolved("py-9-9"));
        Assert.True(store.IsTheorySolved("python-1-t1"));
        Assert.True(store.IsModulePassed("python", 1));
        Assert.False(store.IsModulePassed("cpp", 6));
        Assert.Equal(1, result.SolvedCount);
        Assert.Equal(1, result.TheoryCount);
        Assert.Equal(1, result.ModulePassCount);

        var session = store.GetLastQuizSession();
        Assert.NotNull(session);
        Assert.Equal(7, session!.CurrentIndex);
        Assert.Equal(5, session.CorrectCount);
    }

    [Fact]
    public void Quiz_sessions_are_kept_per_track_so_frameworks_resume_too()
    {
        var store = new SqliteProgressStore();
        store.SaveQuizSession(new QuizSession("python", 1, 4, 3, 45, false, false, DateTimeOffset.Now.AddMinutes(-5)));
        store.SaveQuizSession(new QuizSession("axum", 2, 5, 4, 60, false, false, DateTimeOffset.Now));

        // the newest attempt overall is the framework one
        var last = store.GetLastQuizSession();
        Assert.Equal("axum", last!.TrackKey);
        Assert.Equal(5, last.CurrentIndex);

        // the two namespaces do not collide on level 2, and a track can be asked for alone
        Assert.Equal("python", store.GetLastQuizSession("python")!.TrackKey);
        Assert.Equal(1, store.GetLastQuizSession("python")!.LevelId);
        Assert.Equal("axum", store.GetLastQuizSession("axum")!.TrackKey);
        Assert.Null(store.GetLastQuizSession("rust"));
    }

    [Theory]
    [InlineData("not json")]
    [InlineData("{}")]
    [InlineData("{ \"Version\": 99 }")]
    [InlineData("null")]
    public void Import_rejects_invalid_documents_and_keeps_progress(string json)
    {
        var store = new SqliteProgressStore();
        store.RecordSolve("py-1-1", 50, Day1);

        Assert.Throws<InvalidOperationException>(() => store.ImportProgressJson(json));

        Assert.True(store.IsSolved("py-1-1"));
        Assert.Equal(50, store.Get().TotalXp);
    }

    [Fact]
    public void Progress_survives_a_new_store_instance()
    {
        var first = new SqliteProgressStore();
        first.RecordSolve("py-6-1", 120, Day1);
        first.RecordTheorySolve("python-6-t1", 15, Day1);
        first.RecordTheorySession("python", 6, 25, 30, 300, Day1);

        var second = new SqliteProgressStore();
        var progress = second.Get();
        Assert.True(second.IsSolved("py-6-1"));
        Assert.True(second.IsModulePassed("python", 6));
        Assert.Equal(435, progress.TotalXp); // 120 + 15 + 300
        Assert.Contains("py-6-1", progress.SolvedProblemIds);
        Assert.Contains("python-6-t1", progress.SolvedTheoryIds);
    }

    [Fact]
    public void Rust_base_levels_migration_moves_old_ids_once()
    {
        Directory.CreateDirectory(_dataDir);
        var database = Path.Combine(_dataDir, "progress.db");
        using (var conn = new SqliteConnection($"Data Source={database}"))
        {
            conn.Open();
            using var cmd = conn.CreateCommand();
            cmd.CommandText = """
                CREATE TABLE settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
                CREATE TABLE solved (problem_id TEXT PRIMARY KEY, solved_at TEXT NOT NULL, xp INTEGER NOT NULL);
                CREATE TABLE theory_solved (problem_id TEXT PRIMARY KEY, solved_at TEXT NOT NULL, xp INTEGER NOT NULL);
                CREATE TABLE module_pass (lang TEXT NOT NULL, level_id INTEGER NOT NULL, best_correct INTEGER NOT NULL DEFAULT 0, passed INTEGER NOT NULL DEFAULT 0, passed_at TEXT, PRIMARY KEY (lang, level_id));
                CREATE TABLE quiz_session (lang TEXT NOT NULL, level_id INTEGER NOT NULL, current_index INTEGER NOT NULL DEFAULT 0, correct_count INTEGER NOT NULL DEFAULT 0, session_xp INTEGER NOT NULL DEFAULT 0, finished INTEGER NOT NULL DEFAULT 0, passed INTEGER NOT NULL DEFAULT 0, updated_at TEXT NOT NULL, PRIMARY KEY (lang, level_id));
                INSERT INTO solved VALUES ('ps-5-1', '2026-12-01', 20);
                INSERT INTO solved VALUES ('ps-13-1', '2026-12-01', 20);
                INSERT INTO theory_solved VALUES ('ps-5-t1', '2026-12-01', 15);
                INSERT INTO module_pass VALUES ('rust', 5, 30, 1, '2026-12-01');
                INSERT INTO module_pass VALUES ('rust', 13, 30, 1, '2026-12-01');
                INSERT INTO quiz_session (lang, level_id, updated_at) VALUES ('rust', 5, '2026-12-01');
                """;
            cmd.ExecuteNonQuery();
        }

        var store = new SqliteProgressStore();

        // O progresso antigo do nivel 5 (Big-O) passou para 13 e o do 13 para 21.
        Assert.True(store.IsSolved("ps-13-1"));
        Assert.True(store.IsSolved("ps-21-1"));
        Assert.False(store.IsSolved("ps-5-1")); // agora Strings, nao jogado
        Assert.True(store.IsTheorySolved("ps-13-t1"));
        Assert.True(store.IsModulePassed("rust", 13));
        Assert.True(store.IsModulePassed("rust", 21));
        Assert.False(store.IsModulePassed("rust", 5));
        Assert.Equal(13, store.GetLastQuizSession()!.LevelId);

        // Uma segunda instancia nao volta a deslocar os ids.
        var again = new SqliteProgressStore();
        Assert.True(again.IsSolved("ps-13-1"));
        Assert.True(again.IsSolved("ps-21-1"));
        Assert.False(again.IsSolved("ps-29-1"));
    }
}