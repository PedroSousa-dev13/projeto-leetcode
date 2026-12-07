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
    private readonly ILevelCatalog _catalog;

    private Problem _problem = new Problem("", "", "", "", 0, [], []);
    private Problem? _nextProblem;

    public ProblemViewModel(ICodeRunner codeRunner, IProgressStore progress, INavigationService navigation, ILevelCatalog catalog)
    {
        _codeRunner = codeRunner;
        _progress = progress;
        _navigation = navigation;
        _catalog = catalog;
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
    [ObservableProperty] private string _statusMessage = "Escreve a tua solução e prime Run.";
    [ObservableProperty] private bool _isSolved;
    [ObservableProperty] private bool _showHints;

    // Success popup shown after all tests pass.
    [ObservableProperty] private bool _successVisible;
    [ObservableProperty] private string _successXpText = "";
    [ObservableProperty] private string _nextHintText = "";

    public ObservableCollection<TestCaseResult> Results { get; } = [];

    public void Load(CodingLanguage language, Problem problem)
    {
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
        StatusMessage = "Escreve a tua solução e prime Run.";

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
        SuccessVisible = false;
        Results.Clear();
        StatusMessage = "A correr o teu código...";

        try
        {
            var result = await _codeRunner.RunAsync(Language, Code, _problem.TestCases);
            foreach (var r in result.Results)
                Results.Add(r);

            StatusMessage = result.Status switch
            {
                RunStatus.RuntimeMissing => result.ErrorOutput ?? "O runtime desta linguagem não está instalado.",
                RunStatus.CompileError => "Erro de compilação:\n" + (result.ErrorOutput ?? "(sem saída do compilador)"),
                // O stderr de uma execução falhada já aparece no cartão do teste
                // (linha "got"/"Error"). Repetir aqui no cabeçalho dava dois outputs.
                RunStatus.RuntimeError => result.Results.Count > 0
                    ? "Erro de execução — vê o output abaixo."
                    : "Erro de execução:\n" + (result.ErrorOutput ?? "(sem saída de erro)"),
                RunStatus.Timeout => "Tempo esgotado: o teu programa demorou demasiado.",
                RunStatus.Passed => "Todos os testes passaram!",
                RunStatus.Failed => BuildFailedMessage(result),
                _ => "Concluído."
            };

            if (result.AllPassed)
            {
                var earned = _progress.RecordSolve(_problem.Id, _problem.XpReward, DateOnly.FromDateTime(DateTime.Today));
                if (earned > 0)
                {
                    StatusMessage = $"Resolvido! +{earned} XP. Bom trabalho!";
                    IsSolved = true;
                }
                else if (AlreadySolved)
                {
                    StatusMessage = "Resolvido outra vez (XP já ganho).";
                }

                PrepareSuccessPopup(earned);
            }
        }
        catch (Exception ex)
        {
            StatusMessage = $"Erro inesperado: {ex.Message}";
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
            ? $"+{earned} XP ganho."
            : "Já tinhas resolvido este problema, por isso não houve XP novo.";

        var levels = ProgressOverview.BuildLevels(_catalog.Get(Language), _progress.Get());
        var flat = levels.SelectMany(l => l.Problems).ToList();
        var index = flat.FindIndex(p => p.Problem.Id == _problem.Id);
        _nextProblem = index >= 0 && index + 1 < flat.Count && flat[index + 1].Unlocked
            ? flat[index + 1].Problem
            : null;

        NextHintText = _nextProblem is not null
            ? $"Clica para abrir: {_nextProblem.Title} →"
            : "Clica para voltar aos exercícios →";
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
            return "Os testes falharam.";

        var first = result.Results[failedIndex];
        return $"Falhou no teste {failedIndex + 1} de {result.Results.Count}.\n\n" +
               $"Entrada:\n{first.TestCase.Input}\n\nEsperado:\n{first.TestCase.ExpectedOutput}\n\nA tua saída:\n{first.ActualOutput}";
    }

    [RelayCommand]
    private void ToggleHints() => ShowHints = !ShowHints;

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(AppPage.Exercises);

    [RelayCommand]
    private void GoHome() => _navigation.NavigateTo(AppPage.Home);
}
