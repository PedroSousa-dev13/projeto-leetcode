using CodeQuest.Models;
using System.Collections.ObjectModel;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using CodeQuest.Services;

namespace CodeQuest.ViewModels;

public partial class ProblemViewModel : ObservableObject
{
    private readonly ICodeRunner _codeRunner;
    private readonly IProgressStore _progress;
    private readonly INavigationService _navigation;

    private Problem _problem = new Problem("", "", "", "", 0, [], []);

    public ProblemViewModel(ICodeRunner codeRunner, IProgressStore progress, INavigationService navigation)
    {
        _codeRunner = codeRunner;
        _progress = progress;
        _navigation = navigation;
    }

    [ObservableProperty] private CodingLanguage _language;
    [ObservableProperty] private string _languageTitle = "";
    [ObservableProperty] private bool _alreadySolved;

    public string Title => _problem.Title;
    public string Description => _problem.Description;
    public string XpText => $"{_problem.XpReward} XP";
    public string EditorTabTitle => Language.FileName();
    public IReadOnlyList<string> Hints => _problem.Hints;
    public IReadOnlyList<TestCase> TestCases => _problem.TestCases;

    [ObservableProperty] private string _code = "";

    [ObservableProperty] private bool _isRunning;
    [ObservableProperty] private string _statusMessage = "Write your solution, then press Run.";
    [ObservableProperty] private bool _isSolved;
    [ObservableProperty] private bool _showHints;

    public ObservableCollection<TestCaseResult> Results { get; } = [];

    public void Load(CodingLanguage language, Problem problem)
    {
        Language = language;
        _problem = problem;
        LanguageTitle = $"{language.DisplayName()} — {problem.Title}";
        Code = problem.StarterCode;

        AlreadySolved = _progress.IsSolved(problem.Id);
        IsSolved = false;
        ShowHints = false;
        IsRunning = false;
        Results.Clear();
        StatusMessage = "Write your solution, then press Run.";

        OnPropertyChanged(nameof(Title));
        OnPropertyChanged(nameof(Description));
        OnPropertyChanged(nameof(XpText));
        OnPropertyChanged(nameof(Hints));
        OnPropertyChanged(nameof(TestCases));
    }

    [RelayCommand]
    private async Task RunAsync()
    {
        if (IsRunning)
            return;

        IsRunning = true;
        IsSolved = false;
        Results.Clear();
        StatusMessage = "Running your code...";

        try
        {
            var result = await _codeRunner.RunAsync(Language, Code, _problem.TestCases);
            foreach (var r in result.Results)
                Results.Add(r);

            StatusMessage = result.Status switch
            {
                RunStatus.RuntimeMissing => result.ErrorOutput ?? "This language's runtime is missing.",
                RunStatus.CompileError => "Compile error:\n" + (result.ErrorOutput ?? "(no compiler output)"),
                RunStatus.RuntimeError => "Runtime error:\n" + (result.ErrorOutput ?? "(no error output)"),
                RunStatus.Timeout => "Timeout: your program ran too long.",
                RunStatus.Passed => "All tests passed!",
                RunStatus.Failed => BuildFailedMessage(result),
                _ => "Done."
            };

            if (result.AllPassed)
            {
                var earned = _progress.RecordSolve(_problem.Id, _problem.XpReward, DateOnly.FromDateTime(DateTime.Today));
                if (earned > 0)
                {
                    StatusMessage = $"Solved! +{earned} XP. Nice work!";
                    IsSolved = true;
                }
                else if (AlreadySolved)
                {
                    StatusMessage = "Solved again (XP already earned).";
                }
            }
        }
        catch (Exception ex)
        {
            StatusMessage = $"Unexpected error: {ex.Message}";
        }
        finally
        {
            IsRunning = false;
        }
    }

    private static string BuildFailedMessage(RunResult result)
    {
        int failedIndex = -1;
        for (int i = 0; i < result.Results.Count; i++)
        {
            if (!result.Results[i].Passed)
            {
                failedIndex = i;
                break;
            }
        }

        if (failedIndex < 0)
            return "Tests failed.";

        var first = result.Results[failedIndex];
        return $"Failed on test {failedIndex + 1} of {result.Results.Count}.\n\n" +
               $"Input:\n{first.TestCase.Input}\n\nExpected:\n{first.TestCase.ExpectedOutput}\n\nYour output:\n{first.ActualOutput}";
    }

    [RelayCommand]
    private void ToggleHints() => ShowHints = !ShowHints;

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(AppPage.Exercises);

    [RelayCommand]
    private void GoHome() => _navigation.NavigateTo(AppPage.Home);
}



