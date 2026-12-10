using CodeQuest.Localization;

namespace CodeQuest.Models;

/// <summary>A badge derived from progress (never persisted: recomputed from the store).</summary>
public record Achievement(string Id, string Title, string Description, string Icon, int Progress, int Target)
{
    public bool Earned => Progress >= Target;

    public string ProgressText => Earned
        ? LocalizationService.T("BadgeEarned")
        : $"{Math.Clamp(Progress, 0, Target)}/{Target}";
}

/// <summary>Aggregate numbers shown on the Home page.</summary>
public record ProgressStatistics(
    int TotalXp,
    int PlayerLevel,
    int CurrentStreak,
    int ProblemsSolved,
    int ProblemsTotal,
    int TheorySolved,
    int TheoryTotal,
    int ModulesPassed,
    int ModulesTotal)
{
    public double ProblemRatio => ProblemsTotal == 0 ? 0 : (double)ProblemsSolved / ProblemsTotal;
    public double TheoryRatio => TheoryTotal == 0 ? 0 : (double)TheorySolved / TheoryTotal;
    public double ModuleRatio => ModulesTotal == 0 ? 0 : (double)ModulesPassed / ModulesTotal;

    public string ProblemsText => $"{ProblemsSolved} / {ProblemsTotal}";
    public string TheoryText => $"{TheorySolved} / {TheoryTotal}";
    public string ModulesText => $"{ModulesPassed} / {ModulesTotal}";
    public string SummaryText =>
        LocalizationService.Format("StatsSummary", PlayerLevel, TotalXp, CurrentStreak);
}
