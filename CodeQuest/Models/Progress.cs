namespace CodeQuest.Models;

public record UserProgress(
    int TotalXp,
    int PlayerLevel,
    int CurrentStreak,
    DateOnly? LastActivityDate,
    IReadOnlySet<string> SolvedProblemIds,
    IReadOnlySet<string> SolvedTheoryIds)
{
    public static UserProgress Empty => new(0, 1, 0, null, new HashSet<string>(), new HashSet<string>());

    /// <summary>Player level grows with total XP: level = floor(sqrt(xp / 50)) + 1.</summary>
    public static int LevelForXp(int totalXp) => (int)Math.Floor(Math.Sqrt(Math.Max(0, totalXp) / 50.0)) + 1;

    /// <summary>XP needed to reach the next player level.</summary>
    public static int XpForNextLevel(int playerLevel) => 50 * playerLevel * playerLevel;
}
