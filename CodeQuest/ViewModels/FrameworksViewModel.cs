using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

/// <summary>One module row inside a framework track.</summary>
public record FrameworkModuleItem(
    string FrameworkId,
    FrameworkModule Module,
    bool Unlocked,
    bool Passed,
    int Answered,
    int Total)
{
    public string Title => LocalizationService.Format("FrameworksModuleTitle", Module.Number, Module.Title);

    public string StatusText => !Unlocked
        ? LocalizationService.T("FrameworksLocked")
        : Passed
            ? LocalizationService.T("QuizPassed")
            : LocalizationService.Format("QuizAnswered", Answered, Total, CorrectNeeded, Total);

    public int CorrectNeeded => (int)Math.Ceiling(Total * UserProgress.TheoryPassThreshold);

    public string ProgressText => $"{Answered}/{Total}";

    public string ReadingCount => Module.Reading.Count == 1
        ? LocalizationService.T("FwReadingPointsOne")
        : LocalizationService.Format("FwReadingPointsMany", Module.Reading.Count);

    public string QuestionsReadLabel =>
        LocalizationService.Format("FwModuleQuestionsRead", Module.Questions.Count);

    public string PractiseCountLabel =>
        LocalizationService.Format("FwModulePractiseCount", Module.Questions.Count);
}

/// <summary>One framework card on the picker screen.</summary>
public record FrameworkSection(
    string Id,
    string Name,
    string Icon,
    string AccentColor,
    string Language,
    string Tagline,
    int PassedModules,
    int TotalModules,
    IReadOnlyList<FrameworkModuleItem> Modules)
{
    public string ProgressText =>
        LocalizationService.Format("FwTrackProgress", Language, PassedModules, TotalModules);

    public string QuestionsText =>
        LocalizationService.Format("FwQuestionsCount", Modules.Sum(m => m.Total));
}

/// <summary>
/// The "Frameworks" tab: pick a framework, browse its modules, read the module and
/// then practise it as a quiz. Reuses the theory quiz engine - frameworks are not
/// executed by the judge, so the practice is code reading, not compilation.
/// </summary>
public partial class FrameworksViewModel : ObservableObject
{
    /// <summary>Completion bonus of a module, the same value a language level pays.</summary>
    private const int ModuleCompletionBonus = 50;

    private readonly INavigationService _navigation;

    public FrameworksViewModel(INavigationService navigation, IFrameworkCatalog catalog, IProgressStore progress)
    {
        _navigation = navigation;
        var snapshot = progress.Get();

        Sections = catalog.GetAll().Select(framework =>
        {
            var modules = framework.Modules.Select(module =>
            {
                bool passed = progress.IsModulePassed(framework.Id, module.Number);
                bool unlocked = module.Number == 1 || progress.IsModulePassed(framework.Id, module.Number - 1);
                int answered = module.Questions.Count(q => snapshot.SolvedTheoryIds.Contains(q.Id));
                return new FrameworkModuleItem(framework.Id, module, unlocked, passed, answered, module.Questions.Count);
            }).ToList();

            return new FrameworkSection(
                framework.Id,
                framework.Name,
                framework.Icon,
                framework.AccentColor,
                framework.Language,
                framework.Tagline,
                modules.Count(m => m.Passed),
                modules.Count,
                modules);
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

    public IReadOnlyList<FrameworkSection> Sections { get; }

    /// <summary>First level of the picker: one card per language, in file order.</summary>
    public IReadOnlyList<FrameworkLanguageCard> Languages { get; }

    public bool HasContent => Sections.Count > 0;

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ShowLanguages))]
    [NotifyPropertyChangedFor(nameof(ShowPicker))]
    [NotifyPropertyChangedFor(nameof(LanguageFrameworks))]
    [NotifyPropertyChangedFor(nameof(LanguageBackText))]
    private FrameworkLanguageCard? _selectedLanguage;

    /// <summary>Choose the language first; the frameworks of that language come next.</summary>
    public bool ShowLanguages => SelectedLanguage is null;

    /// <summary>The frameworks of the chosen language.</summary>
    public IReadOnlyList<FrameworkSection> LanguageFrameworks =>
        SelectedLanguage is null
            ? []
            : Sections.Where(s => s.Language == SelectedLanguage.Name).ToList();

    /// <summary>"← Python" for the detail page's back button.</summary>
    public string LanguageBackText =>
        SelectedLanguage is null ? "" : LocalizationService.Format("FrameworksBackLanguage", SelectedLanguage.Name);

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ShowPicker))]
    [NotifyPropertyChangedFor(nameof(ShowDetail))]
    private FrameworkSection? _selected;

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ShowDetail))]
    [NotifyPropertyChangedFor(nameof(ShowModule))]
    private FrameworkModuleItem? _selectedModule;

    /// <summary>Framework picker: no framework chosen yet.</summary>
    public bool ShowPicker => SelectedLanguage is not null && Selected is null;

    /// <summary>Module list of the chosen framework (the reading page is a third state).</summary>
    public bool ShowDetail => Selected is not null && SelectedModule is null;

    /// <summary>The reading page of one module.</summary>
    public bool ShowModule => SelectedModule is not null;

    [RelayCommand]
    private void SelectLanguage(FrameworkLanguageCard language) => SelectedLanguage = language;

    [RelayCommand]
    private void SelectFramework(FrameworkSection section) => Selected = section;

    /// <summary>Opens the reading page of a module (the quiz is one click further).</summary>
    [RelayCommand]
    private void OpenModule(FrameworkModuleItem item)
    {
        if (!item.Unlocked)
            return;
        SelectedModule = item;
    }

    [RelayCommand]
    private void StartQuiz()
    {
        if (Selected is null || SelectedModule is null)
            return;

        var module = SelectedModule.Module;
        _navigation.NavigateTo(AppPage.Theory, new FrameworkTheoryNavParam(
            Selected.Id,
            module.Number,
            $"{Selected.Name} · {module.Title}",
            ModuleCompletionBonus,
            module.Questions));
    }

    /// <summary>Goes back one level: module → module list → framework list → language list.</summary>
    [RelayCommand]
    private void Back()
    {
        if (SelectedModule is not null)
            SelectedModule = null;
        else if (Selected is not null)
            Selected = null;
        else
            SelectedLanguage = null;
    }

    [RelayCommand]
    private void GoHome() => _navigation.NavigateTo(AppPage.Home);
}
