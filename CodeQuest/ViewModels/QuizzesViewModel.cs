using CodeQuest.Localization;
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
    IReadOnlyList<TheoryQuestion> Questions,
    string BlockedText = "")
{
    public string StatusText => !Unlocked
        ? BlockedText
        : Passed
            ? LocalizationService.T("QuizPassed")
            : LocalizationService.Format("QuizAnswered", Answered, Total, CorrectNeeded, Total);

    public string ProgressText => $"{Answered}/{Total}";
}

public record QuizSection(
    CodingLanguage Language,
    string Name,
    string AccentColor,
    string Icon,
    string ProgressText,
    int PassedModules,
    int TotalModules,
    IReadOnlyList<QuizItem> Quizzes);

/// <summary>The "Quizzes" window: pick a language, then browse its theory modules.</summary>
public partial class QuizzesViewModel : ObservableObject
{
    private readonly INavigationService _navigation;

    public QuizzesViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress)
    {
        _navigation = navigation;
        var snapshot = progress.Get();

        Sections = catalog.GetAll().Select(content =>
        {
            var levels = ProgressOverview.BuildLevels(content, snapshot);
            var quizzes = levels.Select(l => new QuizItem(
                content.Language,
                l.Id,
                LocalizationService.Format("HomeLevelTitle", l.Id, l.Title),
                l.Description,
                l.QuizUnlocked,
                l.ModulePassed,
                l.TheorySolvedCount,
                l.TheoryQuestions.Count,
                (int)Math.Ceiling(l.TheoryQuestions.Count * UserProgress.TheoryPassThreshold),
                l.XpReward,
                l.TheoryQuestions,
                BlockedText(l))).ToList();

            return new QuizSection(
                content.Language,
                content.Language.DisplayName(),
                content.Language.AccentColor(),
                LanguageTab.IconFor(content.Language),
                LocalizationService.Format("QuizzesModulesPassed", quizzes.Count(q => q.Passed), quizzes.Count),
                quizzes.Count(q => q.Passed),
                quizzes.Count,
                quizzes);
        }).ToList();
    }

    /// <summary>One entry per language, shown as cards on the picker screen.</summary>
    public IReadOnlyList<QuizSection> Sections { get; }

    /// <summary>
    /// Why a module is closed. The two reasons are different problems for the player:
    /// the previous level is unfinished, or this level has not been practised enough yet.
    /// </summary>
    private static string BlockedText(LevelProgress level) => !level.Unlocked
        ? LocalizationService.T("CommonLockedPreviousLevel")
        : LocalizationService.Format("QuizBlockedPractice", level.RequiredForQuiz, level.SolvedCount);

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ShowDetail))]
    [NotifyPropertyChangedFor(nameof(ShowPicker))]
    private QuizSection? _selected;

    public bool ShowDetail => Selected is not null;
    public bool ShowPicker => Selected is null;

    [RelayCommand]
    private void SelectLanguage(QuizSection section) => Selected = section;

    [RelayCommand]
    private void Back() => Selected = null;

    [RelayCommand]
    private void OpenQuiz(QuizItem item)
    {
        if (!item.Unlocked)
            return;
        _navigation.NavigateTo(AppPage.Theory,
            new TheoryNavParam(item.Language, item.LevelId, item.Title, item.CompletionBonus, item.Questions));
    }
}
