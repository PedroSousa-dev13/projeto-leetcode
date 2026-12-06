using System.Collections.ObjectModel;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record LanguageCard(
    CodingLanguage Language,
    string Name,
    string AccentColor,
    bool Available,
    string StatusText,
    int SolvedCount,
    int TotalProblems,
    int SolvedTheoryCount,
    int TotalTheoryCount);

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

    public string LockIconPath { get; } = AchievementCatalog.Icon("lock");

    public string AchievementsText => $"{Achievements.Count(a => a.Earned)}/{Achievements.Count} badges earned";

    public StatsViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress, IRuntimeDetector runtime)
    {
        _navigation = navigation;
        _progress = progress;

        var snapshot = progress.Get();
        var allCatalogs = catalog.GetAll();

        PlayerLevel = snapshot.PlayerLevel;
        TotalXp = snapshot.TotalXp;
        CurrentStreak = snapshot.CurrentStreak;
        Statistics = AchievementCatalog.Summarize(snapshot, allCatalogs);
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
                available ? $"{solvedCount}/{problems.Count} código · {solvedTheoryCount}/{theory.Count} teoria" : "Runtime em falta",
                solvedCount,
                problems.Count,
                solvedTheoryCount,
                theory.Count));
        }
    }

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(AppPage.Home);

    [RelayCommand]
    private void ExportProgress()
    {
        var dialog = new Microsoft.Win32.SaveFileDialog
        {
            Title = "Exportar progresso",
            FileName = $"codequest-progress-{DateTime.Now:yyyyMMdd}.json",
            Filter = "JSON (*.json)|*.json|Todos os ficheiros (*.*)|*.*"
        };
        if (dialog.ShowDialog() != true) return;

        try
        {
            System.IO.File.WriteAllText(dialog.FileName, _progress.ExportProgressJson());
            TransferStatus = $"Progresso exportado para {System.IO.Path.GetFileName(dialog.FileName)}.";
        }
        catch (Exception ex)
        {
            TransferStatus = $"Falha ao exportar: {ex.Message}";
        }
    }

    [RelayCommand]
    private void ImportProgress()
    {
        var dialog = new Microsoft.Win32.OpenFileDialog
        {
            Title = "Importar progresso",
            Filter = "JSON (*.json)|*.json|Todos os ficheiros (*.*)|*.*"
        };
        if (dialog.ShowDialog() != true) return;

        try
        {
            var result = _progress.ImportProgressJson(System.IO.File.ReadAllText(dialog.FileName));
            TransferStatus = $"Importados {result.SolvedCount} problemas resolvidos, {result.TheoryCount} respostas de teoria e {result.ModulePassCount} resultados de módulos.";
            // re-navigate so the HUD and the cards show the restored progress
            _navigation.NavigateTo(AppPage.Stats);
        }
        catch (Exception ex)
        {
            TransferStatus = $"Falha ao importar: {ex.Message}";
        }
    }
}
