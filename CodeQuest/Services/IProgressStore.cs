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

    bool IsTheorySolved(string questionId);

    /// <summary>
    /// Records a first-time correct theory answer: awards XP and updates the streak.
    /// Returns the XP earned, or 0 when the question was already answered before.
    /// </summary>
    int RecordTheorySolve(string questionId, int xpReward, DateOnly today);
}