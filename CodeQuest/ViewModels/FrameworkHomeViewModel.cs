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
    public string ModulesText => $"{PassedModules}/{TotalModules} módulos";

    public string ExercisesText => TotalExercises == 0
        ? LocalizationService.T("FrameworksNoExercises")
        : $"{SolvedExercises}/{TotalExercises} exercícios";

    public int ProgressValue => TotalModules == 0 ? 0 : PassedModules;
}

/// <summary>
/// The home of the frameworks mode: one card per framework with where the player
/// stands in it, plus the totals. The language home stays untouched.
/// </summary>
public partial class FrameworkHomeViewModel : ObservableObject
{
    private readonly INavigationService _navigation;

    public FrameworkHomeViewModel(
        INavigationService navigation,
        IFrameworkCatalog catalog,
        IFrameworkExerciseCatalog exercises,
        IProgressStore progress)
    {
        _navigation = navigation;
        var snapshot = progress.Get();

        Cards = catalog.GetAll().Select(framework =>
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
    }

    public IReadOnlyList<FrameworkHomeCard> Cards { get; }

    public string HeadlineText =>
        $"{Cards.Sum(c => c.PassedModules)}/{Cards.Sum(c => c.TotalModules)} módulos passados · " +
        $"{Cards.Sum(c => c.SolvedExercises)}/{Cards.Sum(c => c.TotalExercises)} exercícios resolvidos";

    [RelayCommand]
    private void OpenLearn() => _navigation.NavigateToSlot(NavSlot.Learn);

    [RelayCommand]
    private void OpenQuizzes() => _navigation.NavigateToSlot(NavSlot.Quizzes);

    [RelayCommand]
    private void OpenExercises() => _navigation.NavigateToSlot(NavSlot.Exercises);
}
