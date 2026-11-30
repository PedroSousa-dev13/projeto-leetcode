using System.Collections.ObjectModel;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using CodeQuest.Models;
using CodeQuest.Services;

namespace CodeQuest.ViewModels;

public record ProblemProgress(Problem Problem, bool Solved, bool Unlocked);

public record LevelProgress(int Id, string Title, string Description, int XpReward, bool Unlocked,
    IReadOnlyList<ProblemProgress> Problems, IReadOnlyList<TheoryQuestion> TheoryQuestions, int TheorySolvedCount)
{
    public bool AllSolved => Problems.Count > 0 && Problems.All(p => p.Solved);

    public bool AllTheoryAnswered => TheoryQuestions.Count > 0 && TheorySolvedCount == TheoryQuestions.Count;

    public bool IsComplete => AllSolved && AllTheoryAnswered;

    public string TheoryProgressText => $"{TheorySolvedCount}/{TheoryQuestions.Count} answered";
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
        var progress = _progress.Get();
        var solved = progress.SolvedProblemIds;
        var theorySolved = progress.SolvedTheoryIds;

        var levels = new List<LevelProgress>();
        bool previousComplete = true;
        foreach (var level in catalog.Levels)
        {
            var problems = level.Problems
                .Select(p => new ProblemProgress(p, solved.Contains(p.Id), previousComplete))
                .ToList();

            var theoryCount = level.TheoryQuestions.Count(q => theorySolved.Contains(q.Id));

            var levelProgress = new LevelProgress(
                level.Id, level.Title, level.Description, level.XpReward,
                Unlocked: previousComplete,
                problems,
                level.TheoryQuestions,
                theoryCount);

            levels.Add(levelProgress);
            previousComplete = levelProgress.IsComplete;
        }

        Levels = new ObservableCollection<LevelProgress>(levels);
    }

    [RelayCommand]
    private void OpenProblem(ProblemProgress progress)
    {
        if (!progress.Unlocked)
            return;
        _navigation.NavigateTo(AppPage.Problem, new ProblemNavParam(Language, progress.Problem));
    }

    [RelayCommand]
    private void OpenTheory(LevelProgress level)
    {
        if (!level.Unlocked)
            return;
        _navigation.NavigateTo(AppPage.Theory,
            new TheoryNavParam(Language, $"Level {level.Id}: {level.Title}", level.TheoryQuestions));
    }

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(AppPage.Home);
}