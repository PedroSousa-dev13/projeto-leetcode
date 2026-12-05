using System.Collections.ObjectModel;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record QuizItem(
    CodingLanguage Language,
    int LevelId,
    string Title,
    string Description,
    bool Unlocked,
    bool Passed,
    int Answered,
    int Total,
    int CorrectNeeded,
    int CompletionBonus,
    IReadOnlyList<TheoryQuestion> Questions)
{
    public string StatusText => !Unlocked
        ? "Locked - finish the previous level first"
        : Passed ? "✔ Passed" : $"{Answered}/{Total} answered · pass needs {CorrectNeeded}/{Total}";

    public string ProgressText => $"{Answered}/{Total}";
}

public record QuizSection(
    CodingLanguage Language,
    string Name,
    string AccentColor,
    string Icon,
    string ProgressText,
    IReadOnlyList<QuizItem> Quizzes);

/// <summary>The "Quizzes" window: every theory module, one language at a time.</summary>
public partial class QuizzesViewModel : ObservableObject
{
    private readonly INavigationService _navigation;
    private readonly List<QuizSection> _sections;

    public QuizzesViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress)
    {
        _navigation = navigation;
        var snapshot = progress.Get();

        _sections = [];
        foreach (var content in catalog.GetAll())
        {
            var levels = ProgressOverview.BuildLevels(content, snapshot);
            var quizzes = levels.Select(l => new QuizItem(
                content.Language,
                l.Id,
                $"Level {l.Id} · {l.Title}",
                l.Description,
                l.Unlocked,
                l.ModulePassed,
                l.TheorySolvedCount,
                l.TheoryQuestions.Count,
                (int)Math.Ceiling(l.TheoryQuestions.Count * UserProgress.TheoryPassThreshold),
                l.XpReward,
                l.TheoryQuestions)).ToList();

            _sections.Add(new QuizSection(
                content.Language,
                content.Language.DisplayName(),
                content.Language.AccentColor(),
                LanguageTab.IconFor(content.Language),
                $"{quizzes.Count(q => q.Passed)}/{quizzes.Count} modules passed",
                quizzes));
        }

        Tabs = new ObservableCollection<LanguageTab>(_sections.Select(s => LanguageTab.From(s.Language)));
        SelectLanguage(Tabs[0]);
    }

    public ObservableCollection<LanguageTab> Tabs { get; }

    [ObservableProperty] private QuizSection? _selected;

    [RelayCommand]
    private void SelectLanguage(LanguageTab tab)
    {
        foreach (var t in Tabs)
            t.IsSelected = ReferenceEquals(t, tab);
        Selected = _sections.FirstOrDefault(s => s.Language == tab.Language);
    }

    [RelayCommand]
    private void OpenQuiz(QuizItem item)
    {
        if (!item.Unlocked)
            return;
        _navigation.NavigateTo(AppPage.Theory,
            new TheoryNavParam(item.Language, item.LevelId, item.Title, item.CompletionBonus, item.Questions));
    }
}
