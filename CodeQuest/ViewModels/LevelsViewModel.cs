using System.Collections.ObjectModel;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using CodeQuest.Models;
using CodeQuest.Services;

namespace CodeQuest.ViewModels;

public record ProblemProgress(Problem Problem, bool Solved);

public record LevelProgress(int Id, string Title, string Description, int XpReward, bool Unlocked, IReadOnlyList<ProblemProgress> Problems)
{
    public bool AllSolved => Problems.Count > 0 && Problems.All(p => p.Solved);
}

public partial class LevelsViewModel : ObservableObject
{
    private readonly INavigationService _navigation;
    private readonly IProgressStore _progress;
    private readonly ILevelCatalog _catalog;

    [ObservableProperty] private string _languageTitle = "";
    [ObservableProperty] private CodingLanguage _language;
    [ObservableProperty] private ObservableCollection<LevelProgress> _levels = [];

    public LevelsViewModel(INavigationService navigation, IProgressStore progress, ILevelCatalog catalog)
    {
        _navigation = navigation;
        _progress = progress;
        _catalog = catalog;
    }

    public void Load(CodingLanguage language)
    {
        Language = language;
        LanguageTitle = $"{language.DisplayName()} — Levels";

        var catalog = _catalog.Get(language);
        var solved = _progress.Get().SolvedProblemIds;

        var levels = new List<LevelProgress>();
        bool previousUnlocked = true;
        foreach (var level in catalog.Levels)
        {
            var problems = level.Problems
                .Select(p => new ProblemProgress(p, solved.Contains(p.Id)))
                .ToList();

            levels.Add(new LevelProgress(
                level.Id, level.Title, level.Description, level.XpReward,
                Unlocked: previousUnlocked,
                problems));

            previousUnlocked = problems.Count > 0 && problems.All(p => p.Solved);
        }

        Levels = new ObservableCollection<LevelProgress>(levels);
    }

    [RelayCommand]
    private void OpenProblem(ProblemProgress progress) =>
        _navigation.NavigateTo(AppPage.Problem, new ProblemNavParam(Language, progress.Problem));

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(AppPage.Home);
}