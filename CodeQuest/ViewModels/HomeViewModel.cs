using CodeQuest.Models;
using System.Collections.ObjectModel;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using CodeQuest.Services;

namespace CodeQuest.ViewModels;

public record LanguageCard(CodingLanguage Language, string Name, string AccentColor, bool Available, string StatusText, int SolvedCount, int TotalProblems, int SolvedTheoryCount, int TotalTheoryCount);

public partial class HomeViewModel : ObservableObject
{
    private readonly INavigationService _navigation;
    private readonly IProgressStore _progress;

    [ObservableProperty] private string _transferStatus = "";

    public HomeViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress, IRuntimeDetector runtime)
    {
        _navigation = navigation;
        _progress = progress;

        var solvedCode = progress.Get().SolvedProblemIds;
        var solvedTheory = progress.Get().SolvedTheoryIds;
        var cards = catalog.GetAll().Select(catalog =>
        {
            var problems = catalog.Levels.SelectMany(l => l.Problems).ToList();
            var theory = catalog.Levels.SelectMany(l => l.TheoryQuestions).ToList();
            var solvedCount = problems.Count(p => solvedCode.Contains(p.Id));
            var solvedTheoryCount = theory.Count(q => solvedTheory.Contains(q.Id));
            var available = runtime.IsAvailable(catalog.Language);
            return new LanguageCard(
                catalog.Language,
                catalog.Language.DisplayName(),
                catalog.Language.AccentColor(),
                available,
                available ? $"{solvedCount}/{problems.Count} code · {solvedTheoryCount}/{theory.Count} theory" : "Runtime missing",
                solvedCount,
                problems.Count,
                solvedTheoryCount,
                theory.Count);
        });

        Languages = new ObservableCollection<LanguageCard>(cards);
    }

    public ObservableCollection<LanguageCard> Languages { get; }

    [RelayCommand]
    private void PlayLanguage(CodingLanguage language) =>
        _navigation.NavigateTo(AppPage.Levels, new LevelsNavParam(language));

    [RelayCommand]
    private void ExportProgress()
    {
        var dialog = new Microsoft.Win32.SaveFileDialog
        {
            Title = "Export progress",
            FileName = $"codequest-progress-{DateTime.Now:yyyyMMdd}.json",
            Filter = "JSON (*.json)|*.json|All files (*.*)|*.*"
        };
        if (dialog.ShowDialog() != true) return;

        try
        {
            System.IO.File.WriteAllText(dialog.FileName, _progress.ExportProgressJson());
            TransferStatus = $"Progress exported to {System.IO.Path.GetFileName(dialog.FileName)}.";
        }
        catch (Exception ex)
        {
            TransferStatus = $"Export failed: {ex.Message}";
        }
    }

    [RelayCommand]
    private void ImportProgress()
    {
        var dialog = new Microsoft.Win32.OpenFileDialog
        {
            Title = "Import progress",
            Filter = "JSON (*.json)|*.json|All files (*.*)|*.*"
        };
        if (dialog.ShowDialog() != true) return;

        try
        {
            var result = _progress.ImportProgressJson(System.IO.File.ReadAllText(dialog.FileName));
            TransferStatus = $"Imported {result.SolvedCount} solves, {result.TheoryCount} theory answers and {result.ModulePassCount} module results.";
            // re-navigate so the HUD and the language cards show the restored progress
            _navigation.NavigateTo(AppPage.Home);
        }
        catch (Exception ex)
        {
            TransferStatus = $"Import failed: {ex.Message}";
        }
    }
}
