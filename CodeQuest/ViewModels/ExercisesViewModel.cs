using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record ExerciseItem(CodingLanguage Language, Problem Problem, bool Solved, bool Unlocked)
{
    /// <summary>One to three dots, so the row says why the list is in this order.</summary>
    public string DifficultyDots => new string('●', Math.Clamp(Problem.Difficulty, 1, 3));
}

/// <summary>
/// One level of a language: a clickable header and its problem rows. A level that has
/// nothing left to open starts collapsed, so a finished level folds away once the player
/// moves on to the next one. The header toggles it back at any time.
/// </summary>
public partial class ExerciseLevelGroup : ObservableObject
{
    public ExerciseLevelGroup(
        int id,
        string title,
        string statusText,
        string progressText,
        int theorySolvedCount,
        int theoryQuestionCount,
        IReadOnlyList<ExerciseItem> problems)
    {
        Id = id;
        Title = title;
        StatusText = statusText;
        ProgressText = progressText;
        TheorySolvedCount = theorySolvedCount;
        TheoryQuestionCount = theoryQuestionCount;
        Problems = problems;
        _isExpanded = problems.Any(p => !p.Solved);
    }

    public int Id { get; }
    public string Title { get; }
    public string StatusText { get; }
    public string ProgressText { get; }
    public int TheorySolvedCount { get; }
    public int TheoryQuestionCount { get; }
    public IReadOnlyList<ExerciseItem> Problems { get; }

    [ObservableProperty]
    private bool _isExpanded;

    [RelayCommand]
    private void Toggle() => IsExpanded = !IsExpanded;
}

public record ExerciseSection(
    CodingLanguage Language,
    string Name,
    string AccentColor,
    string Icon,
    bool RuntimeAvailable,
    string ProgressText,
    string LevelProgressText,
    int SolvedCount,
    int TotalProblems,
    int CompletedLevels,
    int TotalLevels,
    IReadOnlyList<ExerciseLevelGroup> Levels);

/// <summary>The "Exercises" window: pick a language, then browse its levels and problems.</summary>
public partial class ExercisesViewModel : ObservableObject
{
    private readonly INavigationService _navigation;

    public ExercisesViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress, IRuntimeDetector runtime)
    {
        _navigation = navigation;
        var snapshot = progress.Get();

        var sections = new List<ExerciseSection>();
        foreach (var content in catalog.GetAll())
        {
            var levels = ProgressOverview.BuildLevels(content, snapshot);
            var groups = levels.Select(l =>
            {
                // Easy first, and the authored order stays inside the same difficulty.
                var items = l.Problems
                    .OrderBy(p => p.Problem.Difficulty)
                    .Select(p => new ExerciseItem(content.Language, p.Problem, p.Solved, p.Unlocked))
                    .ToList();
                return new ExerciseLevelGroup(
                    l.Id,
                    LocalizationService.Format("HomeLevelTitle", l.Id, l.Title),
                    l.StatusText,
                    LocalizationService.Format("ExercisesLevelSolved", items.Count(x => x.Solved), items.Count),
                    l.TheorySolvedCount,
                    l.TheoryQuestions.Count,
                    items);
            }).ToList();

            var total = groups.Sum(g => g.Problems.Count);
            var done = groups.Sum(g => g.Problems.Count(p => p.Solved));
            var completedLevels = levels.Count(l => l.IsComplete);
            sections.Add(new ExerciseSection(
                content.Language,
                content.Language.DisplayName(),
                content.Language.AccentColor(),
                LanguageTab.IconFor(content.Language),
                runtime.IsAvailable(content.Language),
                LocalizationService.Format("ExercisesProgress", done, total),
                LocalizationService.Format("ExercisesLevelsComplete", completedLevels, levels.Count),
                done,
                total,
                completedLevels,
                levels.Count,
                groups));
        }

        Sections = sections;
    }

    /// <summary>One entry per language, shown as cards on the picker screen.</summary>
    public IReadOnlyList<ExerciseSection> Sections { get; }

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ShowDetail))]
    [NotifyPropertyChangedFor(nameof(ShowPicker))]
    private ExerciseSection? _selected;

    public bool ShowDetail => Selected is not null;
    public bool ShowPicker => Selected is null;

    [RelayCommand]
    private void SelectLanguage(ExerciseSection section) => Selected = section;

    /// <summary>Opens straight on one language (used when a lesson sends the player to practise).</summary>
    public void OpenLanguage(CodingLanguage language) =>
        Selected = Sections.FirstOrDefault(s => s.Language == language);

    [RelayCommand]
    private void Back() => Selected = null;

    [RelayCommand]
    private void OpenProblem(ExerciseItem item)
    {
        if (!item.Unlocked)
            return;
        _navigation.NavigateTo(AppPage.Problem, new ProblemNavParam(item.Language, item.Problem));
    }
}
