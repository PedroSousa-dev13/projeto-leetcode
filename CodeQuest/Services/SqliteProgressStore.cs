using System.IO;
using System.Globalization;
using System.Text.Json;
using CodeQuest.Localization;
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

    public event EventHandler? ProgressChanged;

    public SqliteProgressStore()
    {
        _dbPath = Path.Combine(AppPaths.DataDirectory, "progress.db");

        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var cmd = conn.CreateCommand();
            cmd.CommandText = """
                CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS solved (problem_id TEXT PRIMARY KEY, solved_at TEXT NOT NULL, xp INTEGER NOT NULL);
                """;
            cmd.ExecuteNonQuery();

            // theory_solved reuses the column name problem_id to hold the theory question id
            CreateTheorySolvedTable(conn, """
                CREATE TABLE IF NOT EXISTS theory_solved (problem_id TEXT PRIMARY KEY, solved_at TEXT NOT NULL, xp INTEGER NOT NULL);
                """);

            using (var module = conn.CreateCommand())
            {
                module.CommandText = """
                    CREATE TABLE IF NOT EXISTS module_pass (
                        lang TEXT NOT NULL,
                        level_id INTEGER NOT NULL,
                        best_correct INTEGER NOT NULL DEFAULT 0,
                        passed INTEGER NOT NULL DEFAULT 0,
                        passed_at TEXT,
                        PRIMARY KEY (lang, level_id));
                    CREATE TABLE IF NOT EXISTS quiz_session (
                        lang TEXT NOT NULL,
                        level_id INTEGER NOT NULL,
                        current_index INTEGER NOT NULL DEFAULT 0,
                        correct_count INTEGER NOT NULL DEFAULT 0,
                        session_xp INTEGER NOT NULL DEFAULT 0,
                        finished INTEGER NOT NULL DEFAULT 0,
                        passed INTEGER NOT NULL DEFAULT 0,
                        updated_at TEXT NOT NULL,
                        PRIMARY KEY (lang, level_id));
                    """;
                module.ExecuteNonQuery();
            }

            MigrateRustBaseLevels(conn);
        }
    }

    /// <summary>
    /// Creates theory_solved, migrating an older variant that used a question_id column.
    /// </summary>
    private static void CreateTheorySolvedTable(SqliteConnection conn, string createSql)
    {
        var columns = new List<string>();
        using (var info = conn.CreateCommand())
        {
            info.CommandText = "PRAGMA table_info(theory_solved);";
            using var reader = info.ExecuteReader();
            while (reader.Read())
                columns.Add(reader.GetString(1));
        }

        if (columns.Count == 0)
        {
            using var create = conn.CreateCommand();
            create.CommandText = createSql;
            create.ExecuteNonQuery();
            return;
        }

        if (columns.Contains("problem_id"))
            return; // already current

        // Old layout: rename, recreate, copy, drop.
        using (var rename = conn.CreateCommand())
        {
            rename.CommandText = "ALTER TABLE theory_solved RENAME TO theory_solved_old;";
            rename.ExecuteNonQuery();
        }

        using (var createNew = conn.CreateCommand())
        {
            createNew.CommandText = createSql;
            createNew.ExecuteNonQuery();
        }

        using (var copy = conn.CreateCommand())
        {
            copy.CommandText = "INSERT INTO theory_solved (problem_id, solved_at, xp) SELECT question_id, solved_at, xp FROM theory_solved_old;";
            copy.ExecuteNonQuery();
        }

        using (var drop = conn.CreateCommand())
        {
            drop.CommandText = "DROP TABLE theory_solved_old;";
            drop.ExecuteNonQuery();
        }
    }

    /// <summary>
    /// Oito modulos base entraram no Rust entre os niveis 4 e 5, e os niveis
    /// antigos 5..18 passaram a 13..26. Remapeia o progresso guardado (ids de
    /// nivel e de problema) uma unica vez; uma base nova fica marcada sem tocar
    /// em nada, porque a marca e escrita antes de o jogador poder jogar.
    /// </summary>
    private static void MigrateRustBaseLevels(SqliteConnection conn)
    {
        const string marker = "schema.rustBaseLevels";

        using var tx = conn.BeginTransaction();
        if (GetSetting(conn, tx, marker) is not null)
        {
            tx.Commit();
            return;
        }

        // +1000 e depois -992 evita colisoes: 5 -> 13 enquanto 13 ainda existe.
        foreach (var table in new[] { "module_pass", "quiz_session" })
        {
            using var up = conn.CreateCommand();
            up.Transaction = tx;
            up.CommandText = $"UPDATE {table} SET level_id = level_id + 1000 " +
                             "WHERE lang = 'rust' AND level_id BETWEEN 5 AND 18;";
            up.ExecuteNonQuery();

            using var down = conn.CreateCommand();
            down.Transaction = tx;
            down.CommandText = $"UPDATE {table} SET level_id = level_id - 992 " +
                               "WHERE lang = 'rust' AND level_id BETWEEN 1005 AND 1018;";
            down.ExecuteNonQuery();
        }

        // De baixo para cima, para o destino (N+8) ja estar livre.
        for (var level = 18; level >= 5; level--)
        {
            foreach (var table in new[] { "solved", "theory_solved" })
            {
                using var cmd = conn.CreateCommand();
                cmd.Transaction = tx;
                cmd.CommandText = $"""
                    UPDATE {table}
                       SET problem_id = $newPrefix || substr(problem_id, length($oldPrefix) + 1)
                     WHERE problem_id LIKE $oldPrefix || '%';
                    """;
                cmd.Parameters.AddWithValue("$newPrefix", $"ps-{level + 8}-");
                cmd.Parameters.AddWithValue("$oldPrefix", $"ps-{level}-");
                cmd.ExecuteNonQuery();
            }
        }

        SetSetting(conn, tx, marker, "1");
        tx.Commit();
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
            return Exists(conn, "solved", problemId);
        }
    }

    public AppearanceSettings GetAppearance()
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var cmd = conn.CreateCommand();
            cmd.CommandText = "SELECT key, value FROM settings WHERE key IN ('themeLight', 'accentHex', 'sectionHex', 'language')";
            var light = false;
            var hex = AppearanceSettings.DefaultAccentHex;
            var section = AppearanceSettings.DefaultSectionHex;
            var language = "pt";
            using var reader = cmd.ExecuteReader();
            while (reader.Read())
            {
                switch (reader.GetString(0))
                {
                    case "themeLight":
                        light = reader.GetString(1) == "1";
                        break;
                    case "accentHex":
                        hex = reader.GetString(1);
                        break;
                    case "sectionHex":
                        section = reader.GetString(1);
                        break;
                    case "language":
                        language = reader.GetString(1);
                        break;
                }
            }
            return AppearanceSettings.Sanitize(new AppearanceSettings(light, hex) { Language = language, SectionHex = section });
        }
    }

    public void SaveAppearance(AppearanceSettings settings)
    {
        var clean = AppearanceSettings.Sanitize(settings);
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var tx = conn.BeginTransaction();
            SetSetting(conn, tx, "themeLight", clean.Light ? "1" : "0");
            SetSetting(conn, tx, "accentHex", clean.AccentHex);
            SetSetting(conn, tx, "sectionHex", clean.SectionHex);
            SetSetting(conn, tx, "language", clean.AppLanguage.ToSetting());
            tx.Commit();
        }
    }

    public NavMode GetNavMode()
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            var raw = GetSetting(conn, null, "navMode");
            return string.Equals(raw, "frameworks", StringComparison.OrdinalIgnoreCase)
                ? NavMode.Frameworks
                : NavMode.Languages;
        }
    }

    public void SaveNavMode(NavMode mode)
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var tx = conn.BeginTransaction();
            SetSetting(conn, tx, "navMode", mode == NavMode.Frameworks ? "frameworks" : "languages");
            tx.Commit();
        }
    }

    public int RecordSolve(string problemId, int xpReward, DateOnly today)
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var tx = conn.BeginTransaction();

            if (Exists(conn, "solved", problemId, tx))
                return 0; // already solved: no double XP

            InsertSolve(conn, tx, "solved", problemId, xpReward, today);
            AwardXp(conn, tx, xpReward, today);

            tx.Commit();
            ProgressChanged?.Invoke(this, EventArgs.Empty);
            return xpReward;
        }
    }

    public bool IsTheorySolved(string questionId)
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            return Exists(conn, "theory_solved", questionId);
        }
    }

    public int RecordTheorySolve(string questionId, int xpReward, DateOnly today)
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var tx = conn.BeginTransaction();

            if (Exists(conn, "theory_solved", questionId, tx))
                return 0; // already answered: no double XP

            InsertSolve(conn, tx, "theory_solved", questionId, xpReward, today);
            AwardXp(conn, tx, xpReward, today);

            tx.Commit();
            ProgressChanged?.Invoke(this, EventArgs.Empty);
            return xpReward;
        }
    }

    public bool IsModulePassed(string languageSlug, int levelId)
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var cmd = conn.CreateCommand();
            cmd.CommandText = "SELECT COUNT(1) FROM module_pass WHERE lang = $l AND level_id = $v AND passed = 1";
            cmd.Parameters.AddWithValue("$l", languageSlug);
            cmd.Parameters.AddWithValue("$v", levelId);
            return cmd.ExecuteScalar() is long count && count > 0;
        }
    }

    public TheorySessionOutcome RecordTheorySession(
        string languageSlug, int levelId, int correctCount, int totalCount, int completionBonus, DateOnly today)
    {
        const double PassThreshold = 0.8;
        bool passedNow = totalCount > 0 && correctCount >= totalCount * PassThreshold;

        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var tx = conn.BeginTransaction();

            int best = GetModuleBest(conn, tx, languageSlug, levelId);
            bool wasPassed = IsModulePassedIn(conn, tx, languageSlug, levelId);
            if (correctCount > best)
                best = correctCount;

            UpsertModule(conn, tx, languageSlug, levelId, best,
                wasPassed || passedNow,
                (wasPassed || passedNow) ? today : (DateOnly?)null);

            int completionXp = 0;
            if (passedNow && !wasPassed && completionBonus > 0)
            {
                completionXp = completionBonus;
                AwardXp(conn, tx, completionXp, today);
            }

            tx.Commit();
            if (completionXp > 0)
                ProgressChanged?.Invoke(this, EventArgs.Empty);
            return new TheorySessionOutcome(passedNow, correctCount, totalCount, completionXp, best);
        }
    }

    public QuizSession? GetLastQuizSession(string? trackKey = null)
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var cmd = conn.CreateCommand();
            cmd.CommandText = """
                SELECT lang, level_id, current_index, correct_count, session_xp, finished, passed, updated_at
                FROM quiz_session
                WHERE $t IS NULL OR lang = $t
                ORDER BY updated_at DESC LIMIT 1
                """;
            cmd.Parameters.AddWithValue("$t", (object?)trackKey ?? DBNull.Value);
            using var reader = cmd.ExecuteReader();
            if (!reader.Read())
                return null;
            return new QuizSession(
                reader.GetString(0),
                reader.GetInt32(1),
                reader.GetInt32(2),
                reader.GetInt32(3),
                reader.GetInt32(4),
                reader.GetInt64(5) == 1,
                reader.GetInt64(6) == 1,
                DateTimeOffset.Parse(reader.GetString(7), CultureInfo.InvariantCulture));
        }
    }

    public void SaveQuizSession(QuizSession session)
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var cmd = conn.CreateCommand();
            cmd.CommandText = """
                INSERT INTO quiz_session (lang, level_id, current_index, correct_count, session_xp, finished, passed, updated_at)
                VALUES ($l, $v, $i, $c, $x, $f, $p, $at)
                ON CONFLICT(lang, level_id) DO UPDATE SET
                    current_index = $i,
                    correct_count = $c,
                    session_xp = $x,
                    finished = $f,
                    passed = $p,
                    updated_at = $at;
                """;
            cmd.Parameters.AddWithValue("$l", session.TrackKey);
            cmd.Parameters.AddWithValue("$v", session.LevelId);
            cmd.Parameters.AddWithValue("$i", session.CurrentIndex);
            cmd.Parameters.AddWithValue("$c", session.CorrectCount);
            cmd.Parameters.AddWithValue("$x", session.SessionXp);
            cmd.Parameters.AddWithValue("$f", session.Finished ? 1 : 0);
            cmd.Parameters.AddWithValue("$p", session.Passed ? 1 : 0);
            cmd.Parameters.AddWithValue("$at", session.UpdatedAt.ToString("O", CultureInfo.InvariantCulture));
            cmd.ExecuteNonQuery();
        }
    }

    public string ExportProgressJson()
    {
        lock (_dbLock)
        {
            using var conn = Open(_dbPath);

            var settings = new Dictionary<string, string>(StringComparer.Ordinal);
            using (var cmd = conn.CreateCommand())
            {
                cmd.CommandText = "SELECT key, value FROM settings ORDER BY key";
                using var reader = cmd.ExecuteReader();
                while (reader.Read())
                    settings[reader.GetString(0)] = reader.GetString(1);
            }

            var backup = new ProgressBackup(
                ProgressBackup.CurrentVersion,
                DateTimeOffset.Now,
                settings,
                ReadEntries(conn, "solved"),
                ReadEntries(conn, "theory_solved"),
                ReadModulePasses(conn),
                ReadQuizSessions(conn));

            return JsonSerializer.Serialize(backup, new JsonSerializerOptions { WriteIndented = true });
        }
    }

    public ProgressImportResult ImportProgressJson(string json)
    {
        var backup = ParseBackup(json);

        lock (_dbLock)
        {
            using var conn = Open(_dbPath);
            using var tx = conn.BeginTransaction();

            using (var wipe = conn.CreateCommand())
            {
                wipe.Transaction = tx;
                wipe.CommandText = "DELETE FROM solved; DELETE FROM theory_solved; DELETE FROM module_pass; DELETE FROM quiz_session; DELETE FROM settings;";
                wipe.ExecuteNonQuery();
            }

            foreach (var (key, value) in backup.Settings)
                SetSetting(conn, tx, key, value);

            foreach (var entry in backup.Solved)
                InsertEntry(conn, tx, "solved", entry);
            foreach (var entry in backup.TheorySolved)
                InsertEntry(conn, tx, "theory_solved", entry);

            foreach (var module in backup.ModulePass)
            {
                using var insert = conn.CreateCommand();
                insert.Transaction = tx;
                insert.CommandText = """
                    INSERT INTO module_pass (lang, level_id, best_correct, passed, passed_at)
                    VALUES ($l, $v, $b, $p, $at)
                    """;
                insert.Parameters.AddWithValue("$l", module.Lang);
                insert.Parameters.AddWithValue("$v", module.LevelId);
                insert.Parameters.AddWithValue("$b", module.BestCorrect);
                insert.Parameters.AddWithValue("$p", module.Passed ? 1 : 0);
                insert.Parameters.AddWithValue("$at", (object?)module.PassedAt ?? DBNull.Value);
                insert.ExecuteNonQuery();
            }

            foreach (var session in backup.QuizSessions ?? [])
            {
                using var insert = conn.CreateCommand();
                insert.Transaction = tx;
                insert.CommandText = """
                    INSERT INTO quiz_session (lang, level_id, current_index, correct_count, session_xp, finished, passed, updated_at)
                    VALUES ($l, $v, $i, $c, $x, $f, $p, $at)
                    """;
                insert.Parameters.AddWithValue("$l", session.Lang);
                insert.Parameters.AddWithValue("$v", session.LevelId);
                insert.Parameters.AddWithValue("$i", session.CurrentIndex);
                insert.Parameters.AddWithValue("$c", session.CorrectCount);
                insert.Parameters.AddWithValue("$x", session.SessionXp);
                insert.Parameters.AddWithValue("$f", session.Finished ? 1 : 0);
                insert.Parameters.AddWithValue("$p", session.Passed ? 1 : 0);
                insert.Parameters.AddWithValue("$at", session.UpdatedAt);
                insert.ExecuteNonQuery();
            }

            tx.Commit();
            return new ProgressImportResult(backup.Solved.Count, backup.TheorySolved.Count, backup.ModulePass.Count);
        }
    }

    private static ProgressBackup ParseBackup(string json)
    {
        ProgressBackup? backup;
        try
        {
            backup = JsonSerializer.Deserialize<ProgressBackup>(
                json, new JsonSerializerOptions { PropertyNameCaseInsensitive = true });
        }
        catch (JsonException ex)
        {
            throw new InvalidOperationException(LocalizationService.T("ImportInvalidJson"), ex);
        }

        if (backup is null)
            throw new InvalidOperationException(LocalizationService.T("ImportEmpty"));
        if (backup.Version != ProgressBackup.CurrentVersion)
            throw new InvalidOperationException(LocalizationService.Format(
                "ImportUnsupportedVersion", backup.Version, ProgressBackup.CurrentVersion));
        if (backup.Settings is null || backup.Solved is null || backup.TheorySolved is null || backup.ModulePass is null)
            throw new InvalidOperationException(LocalizationService.T("ImportIncomplete"));
        if (backup.Solved.Any(x => string.IsNullOrWhiteSpace(x.Id)) ||
            backup.TheorySolved.Any(x => string.IsNullOrWhiteSpace(x.Id)))
            throw new InvalidOperationException(LocalizationService.T("ImportMissingIds"));

        return backup;
    }

    private static List<ProgressEntry> ReadEntries(SqliteConnection conn, string table)
    {
        var entries = new List<ProgressEntry>();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = $"SELECT problem_id, solved_at, xp FROM {table} ORDER BY solved_at";
        using var reader = cmd.ExecuteReader();
        while (reader.Read())
            entries.Add(new ProgressEntry(reader.GetString(0), reader.GetString(1), reader.GetInt32(2)));
        return entries;
    }

    private static List<ModulePassEntry> ReadModulePasses(SqliteConnection conn)
    {
        var entries = new List<ModulePassEntry>();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = "SELECT lang, level_id, best_correct, passed, passed_at FROM module_pass ORDER BY lang, level_id";
        using var reader = cmd.ExecuteReader();
        while (reader.Read())
            entries.Add(new ModulePassEntry(
                reader.GetString(0),
                reader.GetInt32(1),
                reader.GetInt32(2),
                reader.GetInt64(3) == 1,
                reader.IsDBNull(4) ? null : reader.GetString(4)));
        return entries;
    }

    private static List<QuizSessionEntry> ReadQuizSessions(SqliteConnection conn)
    {
        var entries = new List<QuizSessionEntry>();
        using var cmd = conn.CreateCommand();
        cmd.CommandText = """
            SELECT lang, level_id, current_index, correct_count, session_xp, finished, passed, updated_at
            FROM quiz_session ORDER BY updated_at
            """;
        using var reader = cmd.ExecuteReader();
        while (reader.Read())
            entries.Add(new QuizSessionEntry(
                reader.GetString(0), reader.GetInt32(1), reader.GetInt32(2), reader.GetInt32(3),
                reader.GetInt32(4), reader.GetInt64(5) == 1, reader.GetInt64(6) == 1, reader.GetString(7)));
        return entries;
    }

    private static void InsertEntry(SqliteConnection conn, SqliteTransaction tx, string table, ProgressEntry entry)
    {
        using var insert = conn.CreateCommand();
        insert.Transaction = tx;
        insert.CommandText = $"INSERT INTO {table} (problem_id, solved_at, xp) VALUES ($id, $at, $xp)";
        insert.Parameters.AddWithValue("$id", entry.Id);
        insert.Parameters.AddWithValue("$at", entry.SolvedAt);
        insert.Parameters.AddWithValue("$xp", entry.Xp);
        insert.ExecuteNonQuery();
    }

    private static int GetModuleBest(SqliteConnection conn, SqliteTransaction tx, string languageSlug, int levelId)
    {
        using var cmd = conn.CreateCommand();
        cmd.Transaction = tx;
        cmd.CommandText = "SELECT best_correct FROM module_pass WHERE lang = $l AND level_id = $v";
        cmd.Parameters.AddWithValue("$l", languageSlug);
        cmd.Parameters.AddWithValue("$v", levelId);
        return cmd.ExecuteScalar() is long value ? (int)value : 0;
    }

    private static bool IsModulePassedIn(SqliteConnection conn, SqliteTransaction tx, string languageSlug, int levelId)
    {
        using var cmd = conn.CreateCommand();
        cmd.Transaction = tx;
        cmd.CommandText = "SELECT passed FROM module_pass WHERE lang = $l AND level_id = $v";
        cmd.Parameters.AddWithValue("$l", languageSlug);
        cmd.Parameters.AddWithValue("$v", levelId);
        return cmd.ExecuteScalar() is long value && value == 1;
    }

    private static void UpsertModule(SqliteConnection conn, SqliteTransaction tx, string languageSlug, int levelId, int best, bool passed, DateOnly? passedAt)
    {
        using var cmd = conn.CreateCommand();
        cmd.Transaction = tx;
        cmd.CommandText = """
            INSERT INTO module_pass (lang, level_id, best_correct, passed, passed_at)
            VALUES ($l, $v, $b, $p, $at)
            ON CONFLICT(lang, level_id) DO UPDATE SET
                best_correct = $b,
                passed = $p,
                passed_at = COALESCE($at, passed_at);
            """;
        cmd.Parameters.AddWithValue("$l", languageSlug);
        cmd.Parameters.AddWithValue("$v", levelId);
        cmd.Parameters.AddWithValue("$b", best);
        cmd.Parameters.AddWithValue("$p", passed ? 1 : 0);
        cmd.Parameters.AddWithValue("$at", passedAt?.ToString("O") ?? (object)DBNull.Value);
        cmd.ExecuteNonQuery();
    }

    private static void InsertSolve(SqliteConnection conn, SqliteTransaction tx, string table, string id, int xpReward, DateOnly today)
    {
        using var insert = conn.CreateCommand();
        insert.Transaction = tx;
        insert.CommandText = $"INSERT INTO {table} (problem_id, solved_at, xp) VALUES ($id, $at, $xp)";
        // theory_solved reuses the same column name (problem_id = question id)
        insert.Parameters.AddWithValue("$id", id);
        insert.Parameters.AddWithValue("$at", today.ToString("O", CultureInfo.InvariantCulture));
        insert.Parameters.AddWithValue("$xp", xpReward);
        insert.ExecuteNonQuery();
    }

    /// <summary>Adds XP and advances/keeps/drops the daily streak. Call inside a transaction.</summary>
    private static void AwardXp(SqliteConnection conn, SqliteTransaction tx, int xpReward, DateOnly today)
    {
        var progress = ReadProgress(conn, tx);

        var streak = 1;
        if (progress.LastActivityDate.HasValue)
        {
            if (progress.LastActivityDate.Value == today)
                streak = progress.CurrentStreak; // already active today
            else if (progress.LastActivityDate.Value == today.AddDays(-1))
                streak = progress.CurrentStreak + 1; // consecutive day
        }

        SetSetting(conn, tx, "totalXp", (progress.TotalXp + xpReward).ToString(CultureInfo.InvariantCulture));
        SetSetting(conn, tx, "currentStreak", streak.ToString(CultureInfo.InvariantCulture));
        SetSetting(conn, tx, "lastActivityDate", today.ToString("O", CultureInfo.InvariantCulture));
    }

    private static UserProgress ReadProgress(SqliteConnection conn, SqliteTransaction? tx = null)
    {
        int totalXp = GetSettingInt(conn, tx, "totalXp");
        int streak = GetSettingInt(conn, tx, "currentStreak");
        DateOnly? last = GetSettingDate(conn, tx, "lastActivityDate");

        var solved = new HashSet<string>();
        var theory = new HashSet<string>();
        using (var cmd = conn.CreateCommand())
        {
            if (tx is not null) cmd.Transaction = tx;
            cmd.CommandText = "SELECT problem_id FROM solved";
            using var reader = cmd.ExecuteReader();
            while (reader.Read())
                solved.Add(reader.GetString(0));
        }

        using (var cmd = conn.CreateCommand())
        {
            if (tx is not null) cmd.Transaction = tx;
            cmd.CommandText = "SELECT problem_id FROM theory_solved";
            using var reader = cmd.ExecuteReader();
            while (reader.Read())
                theory.Add(reader.GetString(0));
        }

        var passedModules = new HashSet<string>();
        using (var cmd = conn.CreateCommand())
        {
            if (tx is not null) cmd.Transaction = tx;
            cmd.CommandText = "SELECT lang, level_id FROM module_pass WHERE passed = 1";
            using var reader = cmd.ExecuteReader();
            while (reader.Read())
                passedModules.Add(UserProgress.ModuleKey(reader.GetString(0), reader.GetInt32(1)));
        }

        return new UserProgress(totalXp, UserProgress.LevelForXp(totalXp), streak, last, solved, theory, passedModules);
    }

    private static bool Exists(SqliteConnection conn, string table, string id, SqliteTransaction? tx = null)
    {
        using var cmd = conn.CreateCommand();
        if (tx is not null) cmd.Transaction = tx;
        cmd.CommandText = $"SELECT COUNT(1) FROM {table} WHERE problem_id = $id";
        cmd.Parameters.AddWithValue("$id", id);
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

