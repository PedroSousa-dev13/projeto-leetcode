namespace CodeQuest.Models;

/// <summary>Portable snapshot of everything the app persists, used for JSON export/import.</summary>
public record ProgressBackup(
    int Version,
    DateTimeOffset ExportedAt,
    IReadOnlyDictionary<string, string> Settings,
    IReadOnlyList<ProgressEntry> Solved,
    IReadOnlyList<ProgressEntry> TheorySolved,
    IReadOnlyList<ModulePassEntry> ModulePass,
    IReadOnlyList<QuizSessionEntry>? QuizSessions = null)
{
    public const int CurrentVersion = 1;
}

public record QuizSessionEntry(
    string Lang,
    int LevelId,
    int CurrentIndex,
    int CorrectCount,
    int SessionXp,
    bool Finished,
    bool Passed,
    string UpdatedAt);

public record ProgressEntry(string Id, string SolvedAt, int Xp);

public record ModulePassEntry(string Lang, int LevelId, int BestCorrect, bool Passed, string? PassedAt);

/// <summary>Summary shown after a successful import.</summary>
public record ProgressImportResult(int SolvedCount, int TheoryCount, int ModulePassCount);
