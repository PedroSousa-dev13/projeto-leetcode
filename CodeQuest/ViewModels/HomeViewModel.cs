using CodeQuest.Models;
using System.Collections.ObjectModel;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using CodeQuest.Services;

namespace CodeQuest.ViewModels;

public record LanguageCard(CodingLanguage Language, string Name, string AccentColor, bool Available, string StatusText, int SolvedCount, int TotalProblems, int SolvedTheoryCount, int TotalTheoryCount);

/// <summary>The most recent quiz attempt, shown at the top of the Home page.</summary>
public record LastQuizCard(
    string LanguageName,
    string AccentColor,
    string Icon,
    string Title,
    string Detail,
    string ActionLabel,
    TheoryNavParam Parameter);

public partial class HomeViewModel : ObservableObject
{
    private readonly INavigationService _navigation;
    private readonly IProgressStore _progress;

    [ObservableProperty] private string _transferStatus = "";
    [ObservableProperty] private ProgressStatistics _statistics = new(0, 1, 0, 0, 0, 0, 0, 0, 0);
    [ObservableProperty] private LastQuizCard? _lastQuiz;
    [ObservableProperty] private bool _hasLastQuiz;

    public ObservableCollection<Achievement> Achievements { get; } = [];

    public string LockIconPath { get; } = AchievementCatalog.Icon("lock");

    public string AchievementsText => $"{Achievements.Count(a => a.Earned)}/{Achievements.Count} badges earned";

    public HomeViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress, IRuntimeDetector runtime)
    {
        _navigation = navigation;
        _progress = progress;

        var snapshot = progress.Get();
        var allCatalogs = catalog.GetAll();

        Statistics = AchievementCatalog.Summarize(snapshot, allCatalogs);
        Achievements = new ObservableCollection<Achievement>(AchievementCatalog.Evaluate(snapshot, allCatalogs));

        // the most recent quiz attempt: resume it or summarise it
        var last = progress.GetLastQuizSession();
        if (last is not null)
        {
            var content = allCatalogs.FirstOrDefault(c => c.Language == last.Language);
            var level = content?.Levels.FirstOrDefault(l => l.Id == last.LevelId);
            if (content is not null && level is not null)
            {
                var total = level.TheoryQuestions.Count;
                var detail = last.Finished
                    ? $"{last.CorrectCount}/{total} correct · {(last.Passed ? "module passed" : "not passed yet")}"
                    : $"Question {Math.Min(last.CurrentIndex + 1, total)} of {total} · {last.CorrectCount} correct so far";
                LastQuiz = new LastQuizCard(
                    content.Language.DisplayName(),
                    content.Language.AccentColor(),
                    LanguageTab.IconFor(content.Language),
                    $"Level {level.Id} · {level.Title}",
                    detail,
                    last.Finished ? "Try again →" : "Continue →",
                    new TheoryNavParam(content.Language, level.Id, $"Level {level.Id}: {level.Title}",
                        level.XpReward, level.TheoryQuestions));
                HasLastQuiz = true;
            }
        }

        var solvedCode = snapshot.SolvedProblemIds;
        var solvedTheory = snapshot.SolvedTheoryIds;
        var cards = allCatalogs.Select(catalog =>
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
    private void ResumeQuiz()
    {
        if (LastQuiz is not null)
            _navigation.NavigateTo(AppPage.Theory, LastQuiz.Parameter);
    }

    [RelayCommand]
    private void OpenExercises() => _navigation.NavigateTo(AppPage.Exercises);

    [RelayCommand]
    private void OpenQuizzes() => _navigation.NavigateTo(AppPage.Quizzes);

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
