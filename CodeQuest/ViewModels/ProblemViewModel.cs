using CodeQuest.Localization;
using CodeQuest.Models;
using System.Collections.ObjectModel;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using CodeQuest.Services;

namespace CodeQuest.ViewModels;

public partial class ProblemViewModel : ObservableObject
{
    private readonly ICodeRunner _codeRunner;
    private readonly ISqlRunner _sqlRunner;
    private readonly ITestCaseResolver _caseResolver;
    private bool _sqlMode;
    private readonly IProgressStore _progress;
    private readonly INavigationService _navigation;
    private readonly ILevelCatalog _catalog;

    private Problem _problem = new Problem("", "", "", "", 0, [], []);
    private Problem? _nextProblem;

    public ProblemViewModel(
        ICodeRunner codeRunner,
        ISqlRunner sqlRunner,
        ITestCaseResolver caseResolver,
        IProgressStore progress,
        INavigationService navigation,
        ILevelCatalog catalog)
    {
        _codeRunner = codeRunner;
        _sqlRunner = sqlRunner;
        _caseResolver = caseResolver;
        _progress = progress;
        _navigation = navigation;
        _catalog = catalog;
    }

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(EditorIconPath))]
    private CodingLanguage _language;
    [ObservableProperty] private string _languageTitle = "";
    [ObservableProperty] private bool _alreadySolved;

    public string Title => _problem.Title;
    public string Description => _problem.Description;
    public string XpText => $"{_problem.XpReward} XP";
    public string EditorTabTitle => _sqlMode ? "query.sql" : Language.FileName();

    /// <summary>Thumbnail shown in the editor tab; SQL exercises use the PostgreSQL track.</summary>
    public string EditorIconPath => _sqlMode
        ? TechnologyIconCatalog.ForFramework("postgresql")
        : TechnologyIconCatalog.ForLanguage(Language);

    /// <summary>Monaco language for this problem - SQL exercises are not tied to a CodingLanguage.</summary>
    public string EditorLanguageName => _sqlMode ? "sql" : Language.Slug();
    public IReadOnlyList<string> Hints => _problem.Hints;

    /// <summary>Only the cases the player may inspect: a hidden case never reveals its expectation.</summary>
    public IReadOnlyList<TestCase> TestCases => _problem.VisibleTestCases;

    public bool HasHiddenCases => _problem.HiddenCaseCount > 0;

    public string HiddenCaseNote => _problem.HiddenCaseCount == 0
        ? ""
        : $"+ {_problem.HiddenCaseCount} caso(s) oculto(s): a saída esperada é verificada mas não é mostrada.";

    /// <summary>True on a debugging task: the starter code runs but is wrong, and must be repaired.</summary>
    public bool IsFixTask => _problem.Kind == ProblemKind.Fix;

    public string KindBadgeText => IsFixTask ? LocalizationService.T("ProblemDebugBadge") : "";

    public string TaskIntro => LocalizationService.T(IsFixTask ? "ProblemIntroFix" : "ProblemIntroWrite");

    [ObservableProperty] private string _code = "";

    [ObservableProperty] private bool _isRunning;
    [ObservableProperty] private string _statusMessage = LocalizationService.T("ProblemIntroWrite");
    [ObservableProperty] private bool _isSolved;
    [ObservableProperty] private bool _showHints;

    // Success popup shown after all tests pass.
    [ObservableProperty] private bool _successVisible;
    [ObservableProperty] private string _successXpText = "";
    [ObservableProperty] private string _nextHintText = "";

    public ObservableCollection<TestCaseResult> Results { get; } = [];

    public void Load(CodingLanguage language, Problem problem)
    {
        _sqlMode = false;
        Language = language;
        _problem = problem;
        _nextProblem = null;
        LanguageTitle = $"{language.DisplayName()} — {problem.Title}";
        Code = problem.StarterCode;

        AlreadySolved = _progress.IsSolved(problem.Id);
        IsSolved = false;
        ShowHints = false;
        IsRunning = false;
        SuccessVisible = false;
        SuccessXpText = "";
        NextHintText = "";
        Results.Clear();
        StatusMessage = TaskIntro;

        OnPropertyChanged(nameof(Title));
        OnPropertyChanged(nameof(Description));
        OnPropertyChanged(nameof(XpText));
        OnPropertyChanged(nameof(Hints));
        OnPropertyChanged(nameof(TestCases));
        OnPropertyChanged(nameof(HasHiddenCases));
        OnPropertyChanged(nameof(HiddenCaseNote));
        OnPropertyChanged(nameof(IsFixTask));
        OnPropertyChanged(nameof(KindBadgeText));
        OnPropertyChanged(nameof(TaskIntro));
        OnPropertyChanged(nameof(EditorTabTitle));
        OnPropertyChanged(nameof(EditorLanguageName));
        OnPropertyChanged(nameof(EditorIconPath));
    }

    /// <summary>Opens a SQL exercise: the editor uses SQL and the judge is SQLite in-process.</summary>
    public void LoadSql(Problem problem)
    {
        _sqlMode = true;
        _problem = problem;
        _nextProblem = null;
        LanguageTitle = $"SQL — {problem.Title}";
        Code = problem.StarterCode;

        AlreadySolved = _progress.IsSolved(problem.Id);
        IsSolved = false;
        ShowHints = false;
        IsRunning = false;
        SuccessVisible = false;
        SuccessXpText = "";
        NextHintText = "";
        Results.Clear();
        StatusMessage = LocalizationService.T("ProblemIntroSql");

        OnPropertyChanged(nameof(Title));
        OnPropertyChanged(nameof(Description));
        OnPropertyChanged(nameof(XpText));
        OnPropertyChanged(nameof(Hints));
        OnPropertyChanged(nameof(TestCases));
        OnPropertyChanged(nameof(HasHiddenCases));
        OnPropertyChanged(nameof(HiddenCaseNote));
        OnPropertyChanged(nameof(IsFixTask));
        OnPropertyChanged(nameof(KindBadgeText));
        OnPropertyChanged(nameof(TaskIntro));
        OnPropertyChanged(nameof(EditorTabTitle));
        OnPropertyChanged(nameof(EditorLanguageName));
        OnPropertyChanged(nameof(EditorIconPath));
    }

    [RelayCommand]
    private async Task RunAsync()
    {
        if (IsRunning)
            return;

        IsRunning = true;
        IsSolved = false;
        SuccessVisible = false;
        Results.Clear();
        StatusMessage = LocalizationService.T("ProblemStatusRunning");

        try
        {
            // Hidden cases carry no expectation in the JSON: derive it from the reference solution
            // once per (language, problem) before judging, so the player's output has something
            // correct to be compared against.
            var cases = _sqlMode
                ? _problem.TestCases
                : await _caseResolver.ResolveAsync(Language, _problem);

            var result = _sqlMode
            ? await _sqlRunner.RunAsync(Code, cases)
            : await _codeRunner.RunAsync(Language, Code, cases);
            foreach (var r in result.Results)
                Results.Add(r);

            StatusMessage = result.Status switch
            {
                RunStatus.RuntimeMissing => result.ErrorOutput ?? LocalizationService.T("RuntimeMissingGeneric"),
                RunStatus.CompileError => LocalizationService.T("ProblemStatusCompileError") + "\n"
                    + (result.ErrorOutput ?? LocalizationService.T("ProblemStatusNoCompilerOutput")),
                // O stderr de uma execução falhada já aparece no cartão do teste
                // (linha "got"/"Error"). Repetir aqui no cabeçalho dava dois outputs.
                RunStatus.RuntimeError => result.Results.Count > 0
                    ? LocalizationService.T("ProblemStatusRuntimeError")
                    : LocalizationService.T("ProblemStatusRuntimeErrorDetail") + "\n"
                      + (result.ErrorOutput ?? LocalizationService.T("ProblemStatusNoErrorOutput")),
                RunStatus.Timeout => LocalizationService.T("ProblemStatusTimeout"),
                RunStatus.Passed => LocalizationService.T("ProblemStatusPassed"),
                RunStatus.Failed => BuildFailedMessage(result),
                _ => LocalizationService.T("ProblemStatusDone")
            };

            if (result.AllPassed)
            {
                var earned = _progress.RecordSolve(_problem.Id, _problem.XpReward, DateOnly.FromDateTime(DateTime.Today));
                if (earned > 0)
                {
                    StatusMessage = LocalizationService.Format("ProblemStatusSolvedXp", earned);
                    IsSolved = true;
                }
                else if (AlreadySolved)
                {
                    StatusMessage = LocalizationService.T("ProblemStatusSolvedAgain");
                }

                PrepareSuccessPopup(earned);
            }
        }
        catch (Exception ex)
        {
            StatusMessage = LocalizationService.Format("ProblemStatusUnexpected", ex.Message);
        }
        finally
        {
            IsRunning = false;
        }
    }

    /// <summary>Fills the success popup and decides what "continue" opens next.</summary>
    private void PrepareSuccessPopup(int earned)
    {
        SuccessXpText = earned > 0
            ? LocalizationService.Format("ProblemSuccessXp", earned)
            : LocalizationService.T("ProblemCelebrationAgain");

        var levels = ProgressOverview.BuildLevels(_catalog.Get(Language), _progress.Get());
        var flat = levels.SelectMany(l => l.Problems).ToList();
        var index = flat.FindIndex(p => p.Problem.Id == _problem.Id);
        _nextProblem = index >= 0 && index + 1 < flat.Count && flat[index + 1].Unlocked
            ? flat[index + 1].Problem
            : null;

        NextHintText = _nextProblem is not null
            ? LocalizationService.Format("ProblemCelebrationNext", _nextProblem.Title)
            : LocalizationService.T("ProblemCelebrationBack");
        SuccessVisible = true;
    }

    [RelayCommand]
    private void NextProblem()
    {
        if (_nextProblem is not null)
            _navigation.NavigateTo(AppPage.Problem, new ProblemNavParam(Language, _nextProblem));
        else
            _navigation.NavigateTo(AppPage.Exercises);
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
            return LocalizationService.T("ProblemTestsFailed");

        var first = result.Results[failedIndex];
        var inputLabel = LocalizationService.T("ProblemInputLabel");
        var outputLabel = LocalizationService.T("ProblemYourOutputLabel");

        // A hidden case must never print its expectation: that is the whole point of hiding it.
        if (first.TestCase.Hidden)
        {
            return LocalizationService.Format("ProblemFailedAt", failedIndex + 1, result.Results.Count)
                   + "\n\n" + inputLabel + "\n" + first.TestCase.Input
                   + "\n\n" + outputLabel + "\n" + first.ActualOutput
                   + "\n\n" + LocalizationService.T("ProblemHiddenNoExpectation");
        }

        return LocalizationService.Format("ProblemFailedAtPlain", failedIndex + 1, result.Results.Count)
               + "\n\n" + inputLabel + "\n" + first.TestCase.Input
               + "\n\n" + LocalizationService.T("ProblemExpectedLabel") + "\n" + first.TestCase.ExpectedOutput
               + "\n\n" + outputLabel + "\n" + first.ActualOutput;
    }

    [RelayCommand]
    private void ToggleHints() => ShowHints = !ShowHints;

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(AppPage.Exercises);

    [RelayCommand]
    private void GoHome() => _navigation.NavigateTo(AppPage.Home);
}
