using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record FrameworkQuizItem(
    string FrameworkId,
    int ModuleNumber,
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

public record FrameworkQuizSection(
    string Id,
    string Name,
    string Icon,
    string AccentColor,
    string Language,
    string Tagline,
    int PassedModules,
    int TotalModules,
    IReadOnlyList<FrameworkQuizItem> Quizzes)
{
    public string ProgressText =>
        LocalizationService.Format("FwTrackProgress", Language, PassedModules, TotalModules);
}

/// <summary>
/// The "Quizzes" page of the frameworks mode: one row per module, exactly like the
/// language quizzes. There is no code gate here - frameworks have no practice
/// problems to gate on - so a module opens when the previous one is passed.
/// </summary>
public partial class FrameworkQuizzesViewModel : ObservableObject
{
    private const int ModuleCompletionBonus = 50;

    private readonly INavigationService _navigation;

    public FrameworkQuizzesViewModel(INavigationService navigation, IFrameworkCatalog catalog, IProgressStore progress)
    {
        _navigation = navigation;
        var snapshot = progress.Get();

        Sections = catalog.GetAll().Select(framework =>
        {
            var quizzes = framework.Modules.Select(module =>
            {
                bool passed = progress.IsModulePassed(framework.Id, module.Number);
                bool unlocked = module.Number == 1 || progress.IsModulePassed(framework.Id, module.Number - 1);
                int answered = module.Questions.Count(q => snapshot.SolvedTheoryIds.Contains(q.Id));

                return new FrameworkQuizItem(
                    framework.Id,
                    module.Number,
                    LocalizationService.Format("FrameworksModuleTitle", module.Number, module.Title),
                    module.Description,
                    unlocked,
                    passed,
                    answered,
                    module.Questions.Count,
                    (int)Math.Ceiling(module.Questions.Count * UserProgress.TheoryPassThreshold),
                    ModuleCompletionBonus,
                    module.Questions,
                    unlocked ? "" : LocalizationService.T("FrameworksLocked"));
            }).ToList();

            return new FrameworkQuizSection(
                framework.Id,
                framework.Name,
                framework.Icon,
                framework.AccentColor,
                framework.Language,
                framework.Tagline,
                quizzes.Count(q => q.Passed),
                quizzes.Count,
                quizzes);
        }).ToList();

        Languages = Sections
            .GroupBy(s => s.Language)
            .Select(group => new FrameworkLanguageCard(
                group.Key,
                FrameworkLanguageIndex.IconFor(group.Key),
                FrameworkLanguageIndex.AccentColorFor(group.Key),
                group.Count(),
                LocalizationService.Format(
                    "FrameworksLanguageDetail",
                    group.Count(),
                    group.Sum(s => s.PassedModules),
                    group.Sum(s => s.TotalModules))))
            .ToList();
    }

    public IReadOnlyList<FrameworkQuizSection> Sections { get; }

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
    private FrameworkQuizSection? _selected;

    /// <summary>Choose the language first; its quizzes come next.</summary>
    public bool ShowLanguages => SelectedLanguage is null;

    /// <summary>The frameworks of the chosen language.</summary>
    public IReadOnlyList<FrameworkQuizSection> LanguageSections =>
        SelectedLanguage is null
            ? []
            : Sections.Where(s => s.Language == SelectedLanguage.Name).ToList();

    public string LanguageBackText =>
        SelectedLanguage is null ? "" : LocalizationService.Format("FrameworksBackLanguage", SelectedLanguage.Name);

    public bool ShowDetail => Selected is not null;
    public bool ShowPicker => SelectedLanguage is not null && Selected is null;

    [RelayCommand]
    private void SelectLanguage(FrameworkLanguageCard language) => SelectedLanguage = language;

    [RelayCommand]
    private void SelectFramework(FrameworkQuizSection section) => Selected = section;

    [RelayCommand]
    private void Back()
    {
        if (Selected is not null)
            Selected = null;
        else
            SelectedLanguage = null;
    }

    [RelayCommand]
    private void OpenQuiz(FrameworkQuizItem item)
    {
        if (!item.Unlocked)
            return;

        _navigation.NavigateTo(AppPage.Theory, new FrameworkTheoryNavParam(
            item.FrameworkId,
            item.ModuleNumber,
            item.Title,
            item.CompletionBonus,
            item.Questions));
    }
}
