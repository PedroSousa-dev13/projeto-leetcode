using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record FrameworkHomeCard(
    string Id,
    string Name,
    string Icon,
    string AccentColor,
    string Language,
    string Tagline,
    int PassedModules,
    int TotalModules,
    int SolvedExercises,
    int TotalExercises,
    string NextStepText)
{
    public string ModulesText =>
        LocalizationService.Format("FwModulesCount", PassedModules, TotalModules);

    public string ExercisesText => TotalExercises == 0
        ? LocalizationService.T("FrameworksNoExercises")
        : LocalizationService.Format("FwExercisesCount", SolvedExercises, TotalExercises);

    public int ProgressValue => TotalModules == 0 ? 0 : PassedModules;
}

/// <summary>One language heading of the explore grid on the frameworks home.</summary>
public record FrameworkHomeGroup(
    string Name,
    string Icon,
    string AccentColor,
    IReadOnlyList<FrameworkHomeCard> Frameworks);

/// <summary>The primary card: the module the player is up to, one click from the quiz.</summary>
public record FrameworkContinueCard(
    string Icon,
    string AccentColor,
    string Title,
    string Detail,
    string ActionLabel,
    FrameworkTheoryNavParam Parameter);

/// <summary>The secondary card: a concrete exercise or a fresh framework to start.</summary>
public record FrameworkNextStepCard(
    string Icon,
    string Title,
    string Detail,
    string ActionLabel,
    object? Parameter);

/// <summary>
/// The home of the frameworks mode. It is the same command centre as the language
/// home - greeting, streak, level ring, Continue, next step, onboarding, next badge,
/// last seven days and an explore grid - with framework data, and the grid grouped
/// by language (FW-4). The language home stays untouched.
/// </summary>
public partial class FrameworkHomeViewModel : ObservableObject
{
    private const int ModuleCompletionBonus = 50;

    private readonly INavigationService _navigation;

    public FrameworkHomeViewModel(
        INavigationService navigation,
        ILevelCatalog languages,
        IFrameworkCatalog catalog,
        IFrameworkExerciseCatalog exercises,
        IProgressStore progress)
    {
        _navigation = navigation;
        var snapshot = progress.Get();
        var allFrameworks = catalog.GetAll();

        Player = PlayerXp.From(snapshot);
        CurrentStreak = snapshot.CurrentStreak;
        ActiveToday = snapshot.LastActivityDate == DateOnly.FromDateTime(DateTime.Today);
        StreakText = snapshot.CurrentStreak <= 0
            ? LocalizationService.T("HomeStreakNone")
            : LocalizationService.Format(
                snapshot.CurrentStreak == 1 ? "HomeStreakOne" : "HomeStreakMany", snapshot.CurrentStreak);

        Cards = allFrameworks.Select(framework =>
        {
            var track = exercises.Find(framework.Id);
            int totalExercises = track?.Problems.Count ?? 0;
            int solvedExercises = track?.Problems.Count(p => snapshot.SolvedProblemIds.Contains(p.Id)) ?? 0;
            int passedModules = framework.Modules.Count(m => progress.IsModulePassed(framework.Id, m.Number));

            var nextModule = framework.Modules.FirstOrDefault(m => !progress.IsModulePassed(framework.Id, m.Number));
            string next = nextModule is null
                ? LocalizationService.T("FrameworksAllPassed")
                : LocalizationService.Format("FrameworksNext", nextModule.Number, nextModule.Title);

            return new FrameworkHomeCard(
                framework.Id,
                framework.Name,
                framework.Icon,
                framework.AccentColor,
                framework.Language,
                framework.Tagline,
                passedModules,
                framework.Modules.Count,
                solvedExercises,
                totalExercises,
                next);
        }).ToList();

        Groups = allFrameworks
            .GroupBy(f => f.Language)
            .Select(group => new FrameworkHomeGroup(
                group.Key,
                FrameworkLanguageIndex.IconFor(group.Key),
                FrameworkLanguageIndex.AccentColorFor(group.Key),
                group.Select(f => Cards.First(c => c.Id == f.Id)).ToList()))
            .ToList();

        HasFrameworkProgress =
            Cards.Any(c => c.PassedModules > 0 || c.SolvedExercises > 0) ||
            allFrameworks.SelectMany(f => f.AllQuestions).Any(q => snapshot.SolvedTheoryIds.Contains(q.Id));

        // Continue: the framework closest to the end that still has a module to pass.
        var target = Cards
            .Where(c => c.PassedModules < c.TotalModules)
            .OrderByDescending(c => c.TotalModules == 0 ? 0 : (double)c.PassedModules / c.TotalModules)
            .FirstOrDefault();

        if (target is not null)
        {
            var framework = allFrameworks.First(f => f.Id == target.Id);
            var module = framework.Modules.First(m => !progress.IsModulePassed(framework.Id, m.Number));
            Continue = new FrameworkContinueCard(
                framework.Icon,
                framework.AccentColor,
                LocalizationService.Format("FwHomeContinueTitle", framework.Name, module.Number, module.Title),
                LocalizationService.Format("FwHomeContinueDetail", target.PassedModules, target.TotalModules),
                LocalizationService.T("FwHomeContinue"),
                new FrameworkTheoryNavParam(
                    framework.Id,
                    module.Number,
                    $"{framework.Name} · {module.Title}",
                    ModuleCompletionBonus,
                    module.Questions));
        }

        // Next step: an unsolved exercise of the framework being continued, else a fresh track.
        var targetTrack = target is null ? null : exercises.Find(target.Id);
        var unsolved = targetTrack?.Problems.FirstOrDefault(p => !snapshot.SolvedProblemIds.Contains(p.Id));
        if (target is not null && targetTrack is not null && unsolved is not null)
        {
            NextStep = new FrameworkNextStepCard(
                "▚",
                LocalizationService.Format("FwHomeNextExercises", target.Name),
                LocalizationService.Format("FwHomeNextExercise", unsolved.Title),
                LocalizationService.T("FwHomeOpenExercise"),
                targetTrack.IsSql
                    ? new SqlProblemNavParam(unsolved)
                    : new ProblemNavParam(targetTrack.Language, unsolved));
        }
        else
        {
            var fresh = Cards.FirstOrDefault(c => c.PassedModules == 0 && c.SolvedExercises == 0);
            if (fresh is not null)
            {
                var framework = allFrameworks.First(f => f.Id == fresh.Id);
                var module = framework.Modules[0];
                NextStep = new FrameworkNextStepCard(
                    "🧠",
                    framework.Name,
                    LocalizationService.Format("FwHomeNextModule", module.Number, module.Title),
                    LocalizationService.Format("FwHomeStartFramework", framework.Name),
                    new FrameworkTheoryNavParam(
                        framework.Id,
                        module.Number,
                        $"{framework.Name} · {module.Title}",
                        ModuleCompletionBonus,
                        module.Questions));
            }
        }

        var achievements = AchievementCatalog.Evaluate(snapshot, languages.GetAll());
        FeaturedAchievement =
            achievements.Where(a => !a.Earned)
                .OrderByDescending(a => a.Target == 0 ? 0 : (double)a.Progress / a.Target)
                .FirstOrDefault()
            ?? achievements.LastOrDefault();
    }

    public IReadOnlyList<FrameworkHomeCard> Cards { get; }

    /// <summary>The explore grid, grouped by language.</summary>
    public IReadOnlyList<FrameworkHomeGroup> Groups { get; }

    /// <summary>Nível e XP do cabeçalho (ver <see cref="PlayerXp"/>).</summary>
    public PlayerXp Player { get; }

    public int CurrentStreak { get; }
    public bool ActiveToday { get; }
    public string StreakText { get; }

    [ObservableProperty] private FrameworkContinueCard? _continue;
    [ObservableProperty] private FrameworkNextStepCard? _nextStep;
    [ObservableProperty] private Achievement? _featuredAchievement;

    public bool HasContinue => Continue is not null;
    public bool HasNextStep => NextStep is not null;
    public bool HasFeaturedAchievement => FeaturedAchievement is not null;

    /// <summary>The Continue/next-step pair only after the player has entered the frameworks world.</summary>
    public bool ShowContinue => HasContinue && !ShowOnboarding;

    /// <summary>Onboarding only for a player who has not touched the frameworks world yet.</summary>
    public bool ShowOnboarding => !HasFrameworkProgress;

    public bool HasFrameworkProgress { get; }

    public string HeadlineText => LocalizationService.Format(
        "FwHomeHeadline",
        Cards.Sum(c => c.PassedModules),
        Cards.Sum(c => c.TotalModules),
        Cards.Sum(c => c.SolvedExercises),
        Cards.Sum(c => c.TotalExercises));

    [RelayCommand]
    private void ResumeQuiz()
    {
        if (Continue is not null)
            _navigation.NavigateTo(AppPage.Theory, Continue.Parameter);
    }

    [RelayCommand]
    private void OpenNextStep()
    {
        switch (NextStep?.Parameter)
        {
            case FrameworkTheoryNavParam theory:
                _navigation.NavigateTo(AppPage.Theory, theory);
                break;
            case SqlProblemNavParam sql:
                _navigation.NavigateTo(AppPage.Problem, sql);
                break;
            case ProblemNavParam problem:
                _navigation.NavigateTo(AppPage.Problem, problem);
                break;
        }
    }

    [RelayCommand]
    private void Start()
    {
        if (Continue is not null)
            _navigation.NavigateTo(AppPage.Theory, Continue.Parameter);
        else
            OpenNextStep();
    }

    [RelayCommand]
    private void OpenLearn() => _navigation.NavigateToSlot(NavSlot.Learn);

    [RelayCommand]
    private void OpenQuizzes() => _navigation.NavigateToSlot(NavSlot.Quizzes);

    [RelayCommand]
    private void OpenExercises() => _navigation.NavigateToSlot(NavSlot.Exercises);

    [RelayCommand]
    private void OpenFramework(FrameworkHomeCard card) => _navigation.NavigateToSlot(NavSlot.Learn);
}
