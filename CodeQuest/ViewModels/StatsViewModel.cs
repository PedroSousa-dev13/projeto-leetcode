using System.Collections.ObjectModel;
using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record FrameworkStatCard(
    string Name,
    string Icon,
    string AccentColor,
    string Language,
    string StatusText,
    int PassedModules,
    int TotalModules,
    int SolvedExercises,
    int TotalExercises);

public record LanguageCard(
    CodingLanguage Language,
    string Name,
    string AccentColor,
    bool Available,
    string StatusText,
    int SolvedCount,
    int TotalProblems,
    int SolvedTheoryCount,
    int TotalTheoryCount)
{
    public string Icon => TechnologyIconCatalog.ForLanguage(Language);
}

/// <summary>The "Estatísticas" window: player summary, progress, badges, languages and backup.</summary>
public partial class StatsViewModel : ObservableObject
{
    private readonly INavigationService _navigation;
    private readonly IProgressStore _progress;

    [ObservableProperty] private string _transferStatus = "";
    [ObservableProperty] private ProgressStatistics _statistics = new(0, 1, 0, 0, 0, 0, 0, 0, 0);
    [ObservableProperty] private int _playerLevel;
    [ObservableProperty] private int _totalXp;
    [ObservableProperty] private int _currentStreak;

    public ObservableCollection<Achievement> Achievements { get; } = [];
    public ObservableCollection<LanguageCard> Languages { get; } = [];

    /// <summary>Progresso por framework - a página é comum aos dois modos e agrega tudo.</summary>
    public ObservableCollection<FrameworkStatCard> Frameworks { get; } = [];

    public string LockIconPath { get; } = AchievementCatalog.Icon("lock");

    public string AchievementsText =>
        LocalizationService.Format("StatsBadgesEarned", Achievements.Count(a => a.Earned), Achievements.Count);

    /// <summary>Nível e XP do hero (ver <see cref="PlayerXp"/>).</summary>
    public PlayerXp Player { get; }

    public StatsViewModel(
        INavigationService navigation,
        ILevelCatalog catalog,
        IFrameworkCatalog frameworks,
        IFrameworkExerciseCatalog frameworkExercises,
        IProgressStore progress,
        IRuntimeDetector runtime)
    {
        _navigation = navigation;
        _progress = progress;

        var snapshot = progress.Get();
        var allCatalogs = catalog.GetAll();

        Player = PlayerXp.From(snapshot);
        PlayerLevel = snapshot.PlayerLevel;
        TotalXp = snapshot.TotalXp;
        CurrentStreak = snapshot.CurrentStreak;
        // a pagina e comum aos dois modos: os totais tem de contar linguagens e frameworks
        var frameworkTracks = frameworkExercises.GetAll();
        Statistics = AchievementCatalog.Summarize(
            snapshot,
            allCatalogs,
            frameworkTracks.Sum(t => t.Problems.Count),
            frameworks.GetAll().Sum(f => f.AllQuestions.Count()),
            frameworks.GetAll().Sum(f => f.Modules.Count));

        foreach (var achievement in AchievementCatalog.Evaluate(snapshot, allCatalogs))
            Achievements.Add(achievement);
        var solvedCode = snapshot.SolvedProblemIds;
        var solvedTheory = snapshot.SolvedTheoryIds;
        foreach (var languageCatalog in allCatalogs)
        {
            var problems = languageCatalog.Levels.SelectMany(l => l.Problems).ToList();
            var theory = languageCatalog.Levels.SelectMany(l => l.TheoryQuestions).ToList();
            var solvedCount = problems.Count(p => solvedCode.Contains(p.Id));
            var solvedTheoryCount = theory.Count(q => solvedTheory.Contains(q.Id));
            var available = runtime.IsAvailable(languageCatalog.Language);
            Languages.Add(new LanguageCard(
                languageCatalog.Language,
                languageCatalog.Language.DisplayName(),
                languageCatalog.Language.AccentColor(),
                available,
                available
                    ? LocalizationService.Format("StatsCodeProgress", solvedCount, problems.Count, solvedTheoryCount, theory.Count)
                    : LocalizationService.T("StatsRuntimeMissing"),
                solvedCount,
                problems.Count,
                solvedTheoryCount,
                theory.Count));
        }

        // frameworks: modulos passados, questoes respondidas e exercicios resolvidos
        foreach (var framework in frameworks.GetAll())
        {
            var track = frameworkExercises.Find(framework.Id);
            int totalExercises = track?.Problems.Count ?? 0;
            int solvedExercises = track?.Problems.Count(p => snapshot.SolvedProblemIds.Contains(p.Id)) ?? 0;
            int passedModules = framework.Modules.Count(m => progress.IsModulePassed(framework.Id, m.Number));
            int questions = framework.AllQuestions.Count();
            int answered = framework.AllQuestions.Count(q => snapshot.SolvedTheoryIds.Contains(q.Id));

            Frameworks.Add(new FrameworkStatCard(
                framework.Name,
                framework.Icon,
                framework.AccentColor,
                framework.Language,
                LocalizationService.Format("StatsFrameworkModules", passedModules, framework.Modules.Count, answered, questions) +
                (totalExercises == 0 ? "" : " · " + LocalizationService.Format("StatsFrameworkExercises", solvedExercises, totalExercises)),
                passedModules,
                framework.Modules.Count,
                solvedExercises,
                totalExercises));
        }
    }

    [RelayCommand]
    private void Back() => _navigation.NavigateToSlot(NavSlot.Home);

    [RelayCommand]
    private void ExportProgress()
    {
        var dialog = new Microsoft.Win32.SaveFileDialog
        {
            Title = LocalizationService.T("StatsExportTitle"),
            FileName = $"codequest-progress-{DateTime.Now:yyyyMMdd}.json",
            Filter = LocalizationService.T("StatsJsonFilter")
        };
        if (dialog.ShowDialog() != true) return;

        try
        {
            System.IO.File.WriteAllText(dialog.FileName, _progress.ExportProgressJson());
            TransferStatus = LocalizationService.Format(
                "StatsExported", System.IO.Path.GetFileName(dialog.FileName));
        }
        catch (Exception ex)
        {
            TransferStatus = LocalizationService.Format("StatsExportFailed", ex.Message);
        }
    }

    [RelayCommand]
    private void ImportProgress()
    {
        var dialog = new Microsoft.Win32.OpenFileDialog
        {
            Title = LocalizationService.T("StatsImportTitle"),
            Filter = LocalizationService.T("StatsJsonFilter")
        };
        if (dialog.ShowDialog() != true) return;

        try
        {
            var result = _progress.ImportProgressJson(System.IO.File.ReadAllText(dialog.FileName));
            TransferStatus = LocalizationService.Format(
                "StatsImported", result.SolvedCount, result.TheoryCount, result.ModulePassCount);
            // re-navigate so the HUD and the cards show the restored progress
            _navigation.NavigateTo(AppPage.Stats);
        }
        catch (Exception ex)
        {
            TransferStatus = LocalizationService.Format("StatsImportFailed", ex.Message);
        }
    }
}
