using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

/// <summary>The most recent quiz attempt, shown at the top of the Home page.</summary>
public record LastQuizCard(
    string LanguageName,
    string AccentColor,
    string Icon,
    string Title,
    string Detail,
    string ActionLabel,
    TheoryNavParam Parameter);

/// <summary>What to do next, derived from progress.</summary>
public record NextStepCard(
    string Icon,
    string Title,
    string Detail,
    string ActionLabel,
    TheoryNavParam? Theory,
    ProblemNavParam? Problem);

/// <summary>Resumo de uma linguagem na Home, tingido pela cor dela.</summary>
public record HomeLanguageCard(
    string Name,
    string AccentColor,
    string Icon,
    int SolvedCount,
    int TotalProblems)
{
    public string ProgressText => $"{SolvedCount}/{TotalProblems}";
}

public partial class HomeViewModel : ObservableObject
{
    private readonly INavigationService _navigation;

    [ObservableProperty] private LastQuizCard? _lastQuiz;
    [ObservableProperty] private bool _hasLastQuiz;
    [ObservableProperty] private string _streakText = "";
    [ObservableProperty] private NextStepCard? _nextStep;
    [ObservableProperty] private Achievement? _featuredAchievement;
    [ObservableProperty] private bool _activeToday;

    public IReadOnlyList<HomeLanguageCard> Languages { get; }

    /// <summary>Nível e XP do cabeçalho (ver <see cref="PlayerXp"/>).</summary>
    public PlayerXp Player { get; }

    public int CurrentStreak { get; }

    public bool HasNextStep => NextStep is not null;
    public bool HasFeaturedAchievement => FeaturedAchievement is not null;

    public HomeViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress)
    {
        _navigation = navigation;

        var snapshot = progress.Get();
        var allCatalogs = catalog.GetAll();

        Player = PlayerXp.From(snapshot);
        CurrentStreak = snapshot.CurrentStreak;
        ActiveToday = snapshot.LastActivityDate == DateOnly.FromDateTime(DateTime.Today);

        Languages = allCatalogs.Select(content =>
        {
            var problems = content.Levels.SelectMany(l => l.Problems).ToList();
            var solved = problems.Count(p => snapshot.SolvedProblemIds.Contains(p.Id));
            return new HomeLanguageCard(
                content.Language.DisplayName(),
                content.Language.AccentColor(),
                LanguageTab.IconFor(content.Language),
                solved,
                problems.Count);
        }).ToList();

        StreakText = snapshot.CurrentStreak <= 0
            ? LocalizationService.T("HomeStreakNone")
            : LocalizationService.Format(
                snapshot.CurrentStreak == 1 ? "HomeStreakOne" : "HomeStreakMany", snapshot.CurrentStreak);

        // a conquista mais próxima de ser desbloqueada (ou a última, se já foram todas)
        var achievements = AchievementCatalog.Evaluate(snapshot, allCatalogs);
        FeaturedAchievement =
            achievements.Where(a => !a.Earned)
                .OrderByDescending(a => a.Target == 0 ? 0 : (double)a.Progress / a.Target)
                .FirstOrDefault()
            ?? achievements.LastOrDefault();

        NextStep = FindNextStep(allCatalogs, snapshot);

        // the most recent quiz attempt: resume it or summarise it. Framework sessions live
        // in the same store, so if the newest one is a framework, fall back to the newest
        // language attempt - the framework home shows its own Continue card.
        var last = progress.GetLastQuizSession();
        var content = last is null ? null : allCatalogs.FirstOrDefault(c => c.Language.Slug() == last.TrackKey);
        if (content is null)
        {
            last = allCatalogs
                .Select(c => progress.GetLastQuizSession(c.Language.Slug()))
                .Where(s => s is not null)
                .MaxBy(s => s!.UpdatedAt);
            content = last is null ? null : allCatalogs.FirstOrDefault(c => c.Language.Slug() == last.TrackKey);
        }

        if (last is null || content is null)
            return;

        var level = content.Levels.FirstOrDefault(l => l.Id == last.LevelId);
        if (level is null)
            return;

        var total = level.TheoryQuestions.Count;
        var detail = last.Finished
            ? LocalizationService.Format(
                last.Passed ? "HomeQuizFinishedPassed" : "HomeQuizFinishedFailed",
                last.CorrectCount, total)
            : LocalizationService.Format(
                "HomeQuizInProgress", Math.Min(last.CurrentIndex + 1, total), total, last.CorrectCount);
        LastQuiz = new LastQuizCard(
            content.Language.DisplayName(),
            content.Language.AccentColor(),
            LanguageTab.IconFor(content.Language),
            LocalizationService.Format("HomeLevelTitle", level.Id, level.Title),
            detail,
            LocalizationService.T(last.Finished ? "HomeTryAgain" : "HomeContinueArrow"),
            new TheoryNavParam(content.Language, level.Id,
                LocalizationService.Format("HomeLevelTitleColon", level.Id, level.Title),
                level.XpReward, level.TheoryQuestions));
        HasLastQuiz = true;
    }

    /// <summary>First unlocked level with something left to do: an unsolved problem, then its quiz.</summary>
    private static NextStepCard? FindNextStep(IReadOnlyList<LanguageCatalog> catalogs, UserProgress snapshot)
    {
        foreach (var content in catalogs)
        {
            foreach (var level in ProgressOverview.BuildLevels(content, snapshot))
            {
                if (!level.Unlocked)
                    continue;

                var problem = level.Problems.FirstOrDefault(p => !p.Solved);
                if (problem is not null)
                {
                    return new NextStepCard(
                        "▚",
                        $"{content.Language.DisplayName()} · {LocalizationService.Format("HomeLevelTitle", level.Id, level.Title)}",
                        LocalizationService.Format("HomeResolve", problem.Problem.Title),
                        LocalizationService.T("HomeOpenExercise"),
                        null,
                        new ProblemNavParam(content.Language, problem.Problem));
                }

                if (!level.ModulePassed)
                {
                    return new NextStepCard(
                        "🧠",
                        $"{content.Language.DisplayName()} · {LocalizationService.Format("HomeLevelTitle", level.Id, level.Title)}",
                        LocalizationService.T("FwHomeQuizPending"),
                        LocalizationService.T("HomeOpenQuiz"),
                        new TheoryNavParam(content.Language, level.Id,
                            LocalizationService.Format("HomeLevelTitleColon", level.Id, level.Title),
                            level.XpReward, level.TheoryQuestions),
                        null);
                }
            }
        }

        return null;
    }

    [RelayCommand]
    private void ResumeQuiz()
    {
        if (LastQuiz is not null)
            _navigation.NavigateTo(AppPage.Theory, LastQuiz.Parameter);
    }

    [RelayCommand]
    private void OpenNextStep()
    {
        if (NextStep is null)
            return;
        if (NextStep.Theory is not null)
            _navigation.NavigateTo(AppPage.Theory, NextStep.Theory);
        else if (NextStep.Problem is not null)
            _navigation.NavigateTo(AppPage.Problem, NextStep.Problem);
    }

    [RelayCommand]
    private void OpenQuizzes() => _navigation.NavigateTo(AppPage.Quizzes);

    [RelayCommand]
    private void OpenLanguage(HomeLanguageCard card) => _navigation.NavigateTo(AppPage.Exercises);
}
