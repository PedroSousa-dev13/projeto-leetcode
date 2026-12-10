using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record LearnModuleItem(
    int LevelId,
    string Number,
    string Title,
    string Description,
    string Tagline,
    bool Unlocked,
    bool Completed)
{
    public string StatusText => Completed
        ? LocalizationService.T("ModuleStatusComplete")
        : Unlocked ? LocalizationService.T("ModuleStatusInProgress") : LocalizationService.T("ModuleStatusLocked");
}

public record LearnLanguageCard(
    CodingLanguage Language,
    string Name,
    string AccentColor,
    string Icon,
    string ModulesText,
    string ProgressText,
    int CompletedModules,
    int TotalModules,
    IReadOnlyList<LearnModuleItem> Modules);

public record LearnSection(string Title, string Text, string Code, string Output)
{
    public bool HasCode => !string.IsNullOrWhiteSpace(Code);
}

public record LearnUseCase(string Title, string Text);

public record LearnMistake(string Mistake, string Why, string Fix);

public record LearnChallenge(string Title, string Statement, string Hint, string Expected);

public record LearnLesson(
    int LevelId,
    string Title,
    string Tagline,
    string Intro,
    string WhyItMatters,
    IReadOnlyList<LearnUseCase> UseCases,
    IReadOnlyList<LearnSection> Sections,
    IReadOnlyList<LearnMistake> Mistakes,
    LearnChallenge? Challenge,
    IReadOnlyList<string> KeyPoints)
{
    public bool HasChallenge => Challenge is not null;
}

/// <summary>The "Aprender" window: the written theory of every module, per language.</summary>
public partial class LearnViewModel : ObservableObject
{
    private readonly INavigationService _navigation;
    private readonly ILessonCatalog _lessons;

    public LearnViewModel(INavigationService navigation, ILevelCatalog levels, ILessonCatalog lessons, IProgressStore progress)
    {
        _navigation = navigation;
        _lessons = lessons;
        var snapshot = progress.Get();

        Cards = levels.GetAll().Select(content =>
        {
            var levelProgress = ProgressOverview.BuildLevels(content, snapshot);
            var modules = levelProgress.Select(l => new LearnModuleItem(
                l.Id,
                LocalizationService.Format("LearnModuleNumber", l.Id.ToString("00")),
                l.Title,
                l.Description,
                _lessons.Get(l.Id)?.Tagline ?? l.Description,
                l.Unlocked,
                l.IsComplete)).ToList();

            return new LearnLanguageCard(
                content.Language,
                content.Language.DisplayName(),
                content.Language.AccentColor(),
                LanguageTab.IconFor(content.Language),
                LocalizationService.Format("LearnModulesCount", modules.Count),
                LocalizationService.Format("LearnModulesComplete", modules.Count(m => m.Completed), modules.Count),
                modules.Count(m => m.Completed),
                modules.Count,
                modules);
        }).ToList();
    }

    /// <summary>One entry per language, shown as cards on the first screen.</summary>
    public IReadOnlyList<LearnLanguageCard> Cards { get; }

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ShowLanguages))]
    [NotifyPropertyChangedFor(nameof(ShowModules))]
    private LearnLanguageCard? _selectedLanguage;

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ShowModules))]
    [NotifyPropertyChangedFor(nameof(ShowLesson))]
    private LearnLesson? _lesson;

    public bool ShowLanguages => SelectedLanguage is null;
    public bool ShowModules => SelectedLanguage is not null && Lesson is null;
    public bool ShowLesson => Lesson is not null;

    [RelayCommand]
    private void SelectLanguage(LearnLanguageCard card)
    {
        SelectedLanguage = card;
        Lesson = null;
    }

    [RelayCommand]
    private void BackToLanguages()
    {
        SelectedLanguage = null;
        Lesson = null;
    }

    [RelayCommand]
    private void OpenModule(LearnModuleItem item)
    {
        if (SelectedLanguage is null)
            return;

        var lesson = _lessons.Get(item.LevelId);
        if (lesson is null)
            return;

        var sections = lesson.Sections.Select(s =>
        {
            s.Examples.TryGetValue(SelectedLanguage.Language, out var example);
            return new LearnSection(s.Title, s.Text, example?.Code ?? "", example?.Output ?? "");
        }).ToList();

        Lesson = new LearnLesson(
            lesson.LevelId,
            lesson.Title,
            lesson.Tagline,
            lesson.Intro,
            lesson.WhyItMatters,
            lesson.UseCases.Select(u => new LearnUseCase(u.Title, u.Text)).ToList(),
            sections,
            lesson.CommonMistakes.Select(m => new LearnMistake(m.Mistake, m.Why, m.Fix)).ToList(),
            lesson.Challenge is null
                ? null
                : new LearnChallenge(lesson.Challenge.Title, lesson.Challenge.Statement,
                    lesson.Challenge.Hint, lesson.Challenge.Expected),
            lesson.KeyPoints);
    }

    [RelayCommand]
    private void BackToModules() => Lesson = null;

    [RelayCommand]
    private void OpenQuizzes() => _navigation.NavigateTo(AppPage.Quizzes);

    /// <summary>
    /// Leva a lição ao sítio onde se pratica o nível. Antes disto, o desafio da lição
    /// era texto morto: enunciado e saída esperada, sem forma de o correr.
    /// </summary>
    [RelayCommand]
    private void Practise()
    {
        if (SelectedLanguage is null)
            return;

        _navigation.NavigateTo(AppPage.Exercises, new ExercisesNavParam(SelectedLanguage.Language));
    }
}
