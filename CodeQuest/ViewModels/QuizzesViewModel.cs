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
        ? "Locked"
        : Passed ? "✔ Passed" : $"{Answered}/{Total} answered · pass needs {CorrectNeeded}/{Total}";
}

public record QuizSection(CodingLanguage Language, string Name, string AccentColor, IReadOnlyList<QuizItem> Quizzes);

/// <summary>The "Quizzes" window: every theory module, grouped by language.</summary>
public partial class QuizzesViewModel : ObservableObject
{
    private readonly INavigationService _navigation;

    public QuizzesViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress)
    {
        _navigation = navigation;
        var snapshot = progress.Get();

        var sections = new List<QuizSection>();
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

            sections.Add(new QuizSection(
                content.Language,
                content.Language.DisplayName(),
                content.Language.AccentColor(),
                quizzes));
        }

        Sections = new ObservableCollection<QuizSection>(sections);
    }

    public ObservableCollection<QuizSection> Sections { get; }

    [RelayCommand]
    private void OpenQuiz(QuizItem item)
    {
        if (!item.Unlocked)
            return;
        _navigation.NavigateTo(AppPage.Theory,
            new TheoryNavParam(item.Language, item.LevelId, item.Title, item.CompletionBonus, item.Questions));
    }
}
