using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record FrameworkExerciseItem(CodingLanguage Language, Problem Problem, bool Solved, bool IsSql);

/// <summary>One step of the guided project, with its completion state.</summary>
public record GuidedStepItem(int Number, string Title, string Goal, bool Solved);

/// <summary>The project header: what it builds, and how far along the player is.</summary>
public record GuidedProjectItem(
    string Title,
    string Summary,
    string ProgressText,
    int SolvedSteps,
    int TotalSteps,
    IReadOnlyList<GuidedStepItem> Steps);

public record FrameworkExerciseSection(
    string Id,
    string Name,
    string Icon,
    string AccentColor,
    string LanguageName,
    bool RuntimeAvailable,
    string ProgressText,
    int SolvedCount,
    int TotalProblems,
    IReadOnlyList<FrameworkExerciseItem> Problems,
    GuidedProjectItem? Project = null)
{
    public bool HasProblems => Problems.Count > 0;

    public bool HasProject => Project is not null;
}

/// <summary>
/// The "Exercícios" page of the frameworks mode: the same shape as the language
/// exercises, but each problem practises the mechanism of one framework and runs
/// on the same judge.
/// </summary>
public partial class FrameworkExercisesViewModel : ObservableObject
{
    private readonly INavigationService _navigation;

    public FrameworkExercisesViewModel(
        INavigationService navigation,
        IFrameworkCatalog frameworks,
        IFrameworkExerciseCatalog exercises,
        IProgressStore progress,
        IRuntimeDetector runtime)
    {
        _navigation = navigation;

        Sections = frameworks.GetAll().Select(framework =>
        {
            var track = exercises.Find(framework.Id);
            var items = (track?.Problems ?? [])
                .Select(p => new FrameworkExerciseItem(
                    track!.Language, p, progress.IsSolved(p.Id), track.IsSql))
                .ToList();
            int solved = items.Count(i => i.Solved);
            bool available = track is null || runtime.IsAvailable(track.Language);

            var project = BuildProject(track, progress);

            return new FrameworkExerciseSection(
                framework.Id,
                framework.Name,
                framework.Icon,
                framework.AccentColor,
                framework.Language,
                available,
                items.Count == 0
                    ? LocalizationService.Format("FwExercisesNoProblemsInline", framework.Language)
                    : LocalizationService.Format("FwExercisesSolved", framework.Language, solved, items.Count),
                solved,
                items.Count,
                items,
                project);
        }).ToList();

        Languages = Sections
            .GroupBy(s => s.LanguageName)
            .Select(group => new FrameworkLanguageCard(
                group.Key,
                FrameworkLanguageIndex.IconFor(group.Key),
                FrameworkLanguageIndex.AccentColorFor(group.Key),
                group.Count(),
                LocalizationService.Format(
                    "FrameworksLanguageExercises",
                    group.Count(),
                    group.Sum(s => s.SolvedCount),
                    group.Sum(s => s.TotalProblems))))
            .ToList();
    }

    /// <summary>Turns the project metadata into rows, resolving each step's completion.</summary>
    private static GuidedProjectItem? BuildProject(FrameworkExerciseTrack? track, IProgressStore progress)
    {
        if (track?.Project is null)
            return null;

        var steps = track.Project.Steps
            .Select((s, i) => new GuidedStepItem(i + 1, s.Title, s.Goal, progress.IsSolved(s.ProblemId)))
            .ToList();

        var done = steps.Count(s => s.Solved);
        return new GuidedProjectItem(
            track.Project.Title,
            track.Project.Summary,
            LocalizationService.Format("FwProjectProgress", done, steps.Count),
            done,
            steps.Count,
            steps);
    }

    public IReadOnlyList<FrameworkExerciseSection> Sections { get; }

    /// <summary>First level of the picker: one card per language, in file order.</summary>
    public IReadOnlyList<FrameworkLanguageCard> Languages { get; }

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ShowLanguages))]
    [NotifyPropertyChangedFor(nameof(ShowPicker))]
    [NotifyPropertyChangedFor(nameof(LanguageSections))]
    [NotifyPropertyChangedFor(nameof(LanguageBackText))]
    private FrameworkLanguageCard? _selectedLanguage;

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ShowDetail))]
    [NotifyPropertyChangedFor(nameof(ShowPicker))]
    private FrameworkExerciseSection? _selected;

    public bool ShowLanguages => SelectedLanguage is null;

    public IReadOnlyList<FrameworkExerciseSection> LanguageSections =>
        SelectedLanguage is null
            ? []
            : Sections.Where(s => s.LanguageName == SelectedLanguage.Name).ToList();

    public string LanguageBackText =>
        SelectedLanguage is null ? "" : LocalizationService.Format("FrameworksBackLanguage", SelectedLanguage.Name);

    public bool ShowDetail => Selected is not null;
    public bool ShowPicker => SelectedLanguage is not null && Selected is null;

    [RelayCommand]
    private void SelectLanguage(FrameworkLanguageCard language) => SelectedLanguage = language;

    [RelayCommand]
    private void SelectFramework(FrameworkExerciseSection section) => Selected = section;

    [RelayCommand]
    private void Back()
    {
        if (Selected is not null)
            Selected = null;
        else
            SelectedLanguage = null;
    }

    [RelayCommand]
    private void OpenProblem(FrameworkExerciseItem item)
    {
        _navigation.NavigateTo(AppPage.Problem, item.IsSql
            ? new SqlProblemNavParam(item.Problem)
            : new ProblemNavParam(item.Language, item.Problem));
    }
}
