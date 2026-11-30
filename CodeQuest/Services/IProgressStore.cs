using CodeQuest.Models;

namespace CodeQuest.Services;

public interface IProgressStore
{
    UserProgress Get();

    bool IsSolved(string problemId);

    /// <summary>
    /// Records a first-time solve: awards XP and updates the daily streak.
    /// Returns the XP earned, or 0 when the problem was already solved before.
    /// </summary>
    int RecordSolve(string problemId, int xpReward, DateOnly today);
}