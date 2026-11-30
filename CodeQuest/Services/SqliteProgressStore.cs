using System.IO;
using System.Globalization;
using CodeQuest.Models;
using Microsoft.Data.Sqlite;

namespace CodeQuest.Services;

/// <summary>
/// Local SQLite progress store (XP, player level, daily streak, solved problems).
/// Stored under %AppData%\CodeQuest so the app is fully offline.
/// </summary>
public class SqliteProgressStore : IProgressStore
{
    private readonly string _dbPath;
    private readonly object _dbLock = new();

    public SqliteProgressStore()
    {
        var dir = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), "CodeQuest");
        Directory.CreateDirectory(dir);
        _dbPath = Path.Combine(dir, "progress.db");

        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var cmd = conn.CreateCommand();
            cmd.CommandText = """
                CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS solved (problem_id TEXT PRIMARY KEY, solved_at TEXT NOT NULL, xp INTEGER NOT NULL);
                """;
            cmd.ExecuteNonQuery();
        }
    }

    public UserProgress Get()
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            return ReadProgress(conn);
        }
    }

    public bool IsSolved(string problemId)
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            return Exists(conn, problemId);
        }
    }

    public int RecordSolve(string problemId, int xpReward, DateOnly today)
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var tx = conn.BeginTransaction();

            if (Exists(conn, problemId, tx))
                return 0; // already solved: no double XP

            using (var insert = conn.CreateCommand())
            {
                insert.Transaction = tx;
                insert.CommandText = "INSERT INTO solved (problem_id, solved_at, xp) VALUES ($id, $at, $xp)";
                insert.Parameters.AddWithValue("$id", problemId);
                insert.Parameters.AddWithValue("$at", today.ToString("O", CultureInfo.InvariantCulture));
                insert.Parameters.AddWithValue("$xp", xpReward);
                insert.ExecuteNonQuery();
            }

            var progress = ReadProgress(conn, tx);

            var streak = 1;
            if (progress.LastActivityDate.HasValue)
            {
                if (progress.LastActivityDate.Value == today)
                    streak = progress.CurrentStreak; // fresh, nothing new today yet
                else if (progress.LastActivityDate.Value == today.AddDays(-1))
                    streak = progress.CurrentStreak + 1; // consecutive day
            }

            SetSetting(conn, tx, "totalXp", (progress.TotalXp + xpReward).ToString(CultureInfo.InvariantCulture));
            SetSetting(conn, tx, "currentStreak", streak.ToString(CultureInfo.InvariantCulture));
            SetSetting(conn, tx, "lastActivityDate", today.ToString("O", CultureInfo.InvariantCulture));

            tx.Commit();
            return xpReward;
        }
    }

    private static UserProgress ReadProgress(SqliteConnection conn, SqliteTransaction? tx = null)
    {
        int totalXp = GetSettingInt(conn, tx, "totalXp");
        int streak = GetSettingInt(conn, tx, "currentStreak");
        DateOnly? last = GetSettingDate(conn, tx, "lastActivityDate");

        var solved = new HashSet<string>();
        using (var cmd = conn.CreateCommand())
        {
            if (tx is not null) cmd.Transaction = tx;
            cmd.CommandText = "SELECT problem_id FROM solved";
            using var reader = cmd.ExecuteReader();
            while (reader.Read())
                solved.Add(reader.GetString(0));
        }

        return new UserProgress(totalXp, UserProgress.LevelForXp(totalXp), streak, last, solved);
    }

    private static bool Exists(SqliteConnection conn, string problemId, SqliteTransaction? tx = null)
    {
        using var cmd = conn.CreateCommand();
        if (tx is not null) cmd.Transaction = tx;
        cmd.CommandText = "SELECT COUNT(1) FROM solved WHERE problem_id = $id";
        cmd.Parameters.AddWithValue("$id", problemId);
        return cmd.ExecuteScalar() is long count && count > 0;
    }

    private static int GetSettingInt(SqliteConnection conn, SqliteTransaction? tx, string key)
    {
        var raw = GetSetting(conn, tx, key);
        return int.TryParse(raw, CultureInfo.InvariantCulture, out var value) ? value : 0;
    }

    private static DateOnly? GetSettingDate(SqliteConnection conn, SqliteTransaction? tx, string key)
    {
        var raw = GetSetting(conn, tx, key);
        return DateOnly.TryParse(raw, CultureInfo.InvariantCulture, DateTimeStyles.None, out var value) ? value : null;
    }

    private static string? GetSetting(SqliteConnection conn, SqliteTransaction? tx, string key)
    {
        using var cmd = conn.CreateCommand();
        if (tx is not null) cmd.Transaction = tx;
        cmd.CommandText = "SELECT value FROM settings WHERE key = $key";
        cmd.Parameters.AddWithValue("$key", key);
        return cmd.ExecuteScalar() as string;
    }

    private static void SetSetting(SqliteConnection conn, SqliteTransaction tx, string key, string value)
    {
        using var cmd = conn.CreateCommand();
        cmd.Transaction = tx;
        cmd.CommandText = "INSERT INTO settings (key, value) VALUES ($key, $value) ON CONFLICT(key) DO UPDATE SET value = $value";
        cmd.Parameters.AddWithValue("$key", key);
        cmd.Parameters.AddWithValue("$value", value);
        cmd.ExecuteNonQuery();
    }

    private static SqliteConnection Open(string dbPath)
    {
        var conn = new SqliteConnection($"Data Source={dbPath}");
        conn.Open();
        return conn;
    }
}
