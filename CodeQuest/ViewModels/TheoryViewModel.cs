using System.Collections.ObjectModel;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public partial class TheoryViewModel : ObservableObject
{
    private readonly IProgressStore _progress;
    private readonly INavigationService _navigation;

    public TheoryViewModel(IProgressStore progress, INavigationService navigation)
    {
        _progress = progress;
        _navigation = navigation;
    }

    [ObservableProperty] private CodingLanguage _language;
    [ObservableProperty] private int _levelId;
    [ObservableProperty] private string _title = "";
    [ObservableProperty] private ObservableCollection<TheoryQuestion> _questions = [];

    [ObservableProperty] private int _currentIndex;
    [ObservableProperty] private string? _selectedChoice;
    [ObservableProperty] private bool _feedbackVisible;
    [ObservableProperty] private bool _wasCorrect;
    [ObservableProperty] private string _explanation = "";
    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ProgressText))]
    private int _correctCount;
    [ObservableProperty] private int _sessionXp;
    [ObservableProperty] private bool _finished;

    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(ResultEmoji))]
    [NotifyPropertyChangedFor(nameof(ResultHeadline))]
    private bool _modulePassed;

    [ObservableProperty] private int _completionXp;
    [ObservableProperty] private int _bestCorrect;

    /// <summary>Label of the "back" button: quizzes and frameworks open the same engine.</summary>
    [ObservableProperty] private string _backLabel = "← Voltar aos quizzes";

    // Combo: respostas certas seguidas dao XP extra; um erro reinicia a sequencia.
    [ObservableProperty] private int _comboStreak;
    [ObservableProperty] private int _comboXp;
    [ObservableProperty] private string _comboText = "";

    private readonly HashSet<string> _alreadySolved = [];
    private int _completionBonus;

    /// <summary>
    /// Progress key of the current module: a language slug for the Quizzes tab, a
    /// framework id for the Frameworks tab. The store treats both as opaque strings.
    /// </summary>
    private string _trackKey = "";

    /// <summary>Where "back" returns to - Quizzes or Frameworks.</summary>
    private AppPage _backPage = AppPage.Quizzes;

    /// <summary>
    /// Only language quizzes are resumable: a QuizSession carries a CodingLanguage,
    /// and a framework is not one. Framework attempts are simply not saved mid-way.
    /// </summary>
    private bool _resumable = true;

    /// <summary>Correct answers needed to pass (80%).</summary>
    public int NeededCorrect => (int)Math.Ceiling(Questions.Count * UserProgress.TheoryPassThreshold);

    public string PassRuleText => $"Responde certo a pelo menos {NeededCorrect} de {Questions.Count} perguntas ({UserProgress.TheoryPassThreshold:P0}) para passares este módulo.";

    public TheoryQuestion? Current =>
        CurrentIndex >= 0 && CurrentIndex < Questions.Count ? Questions[CurrentIndex] : null;

    public string? CorrectChoice => Current is not null && Current.Choices.Count > Current.CorrectIndex
        ? Current.Choices[Current.CorrectIndex]
        : null;

    public string ProgressText => Questions.Count == 0
        ? "Ainda não há perguntas neste módulo."
        : $"{CurrentIndex + 1}/{Questions.Count}";

    public bool IsLastQuestion => Questions.Count > 0 && CurrentIndex == Questions.Count - 1;

    public string ResultText => $"Acertaste {CorrectCount} de {Questions.Count} perguntas ({CorrectCount * 100.0 / Math.Max(1, Questions.Count):F0}%)";

    public string SessionXpText => SessionXp > 0 ? $"+{SessionXp} XP por respostas certas" : "Sem XP novo (já respondidas antes)";

    /// <summary>Linha do resumo para o XP ganho por sequências (0 = escondida).</summary>
    public string ComboSummaryText => ComboXp > 0 ? $"+{ComboXp} XP em sequências de {ComboRules.Milestone} certas seguidas" : "";

    public string CompletionText => CompletionXp > 0
        ? $"Módulo passado! +{CompletionXp} XP de bónus. O nível seguinte ficou desbloqueado."
        : "Módulo já passado antes, por isso sem XP de bónus desta vez.";

    public string NextLabel => IsLastQuestion ? "Terminar →" : "Seguinte →";

    public string ResultEmoji => ModulePassed ? "🏆" : "💪";

    public string ResultHeadline => ModulePassed ? "Módulo passado!" : "Ainda não — tenta outra vez";

    public string BestText => BestCorrect > 0 ? $"O teu melhor resultado aqui é {BestCorrect}/{Questions.Count}." : "";

    partial void OnCurrentIndexChanged(int value)
    {
        RefreshCurrent();
        OnPropertyChanged(nameof(NextLabel));
    }

    public void Load(CodingLanguage language, int levelId, string levelTitle, int completionBonus, IReadOnlyList<TheoryQuestion> questions)
    {
        Language = language;
        LevelId = levelId;
        Title = $"{levelTitle} — Theory";
        _trackKey = language.Slug();
        _backPage = AppPage.Quizzes;
        _resumable = true;
        BackLabel = "← Voltar aos quizzes";
        Start(completionBonus, questions);
    }

    /// <summary>
    /// Starts a quiz that is not tied to a runnable language: a framework module.
    /// The key is the framework id, so progress and XP work exactly like a language module.
    /// </summary>
    public void LoadTrack(
        string trackKey,
        int levelId,
        string title,
        int completionBonus,
        IReadOnlyList<TheoryQuestion> questions,
        AppPage backPage)
    {
        LevelId = levelId;
        Title = title;
        _trackKey = trackKey;
        _backPage = backPage;
        _resumable = false;
        BackLabel = backPage is AppPage.FrameworkQuizzes or AppPage.FrameworkLearn
            ? "← Voltar aos frameworks"
            : "← Voltar aos quizzes";
        Start(completionBonus, questions);
    }

    private void Start(int completionBonus, IReadOnlyList<TheoryQuestion> questions)
    {
        // Embaralha as opções de cada pergunta: a resposta certa não fica sempre na mesma posição.
        Questions = new ObservableCollection<TheoryQuestion>(questions.Select(ShuffleChoices));
        _completionBonus = completionBonus;
        _alreadySolved.Clear();
        _alreadySolved.UnionWith(_progress.Get().SolvedTheoryIds);

        CorrectCount = 0;
        SessionXp = 0;
        ComboStreak = 0;
        ComboXp = 0;
        ComboText = "";
        Finished = false;
        ModulePassed = false;
        CompletionXp = 0;
        BestCorrect = 0;
        CurrentIndex = 0;
        ResetQuestion();

        // resume an unfinished attempt at this module (saved by a previous session)
        if (!_resumable)
            return;

        var saved = _progress.GetLastQuizSession();
        if (saved is not null && !saved.Finished && saved.Language == Language && saved.LevelId == LevelId
            && Questions.Count > 0 && (saved.CurrentIndex > 0 || saved.CorrectCount > 0))
        {
            CurrentIndex = Math.Clamp(saved.CurrentIndex, 0, Questions.Count - 1);
            CorrectCount = saved.CorrectCount;
            SessionXp = saved.SessionXp;
        }
    }

    /// <summary>Reorders a question's choices (keeping the correct one tracked) so every attempt feels different.</summary>
    private static TheoryQuestion ShuffleChoices(TheoryQuestion question)
    {
        if (question.Choices.Count <= 1)
            return question;

        var order = Enumerable.Range(0, question.Choices.Count)
            .OrderBy(_ => Random.Shared.Next())
            .ToList();
        var choices = order.Select(i => question.Choices[i]).ToList();
        var correct = order.IndexOf(question.CorrectIndex);
        return question with { Choices = choices, CorrectIndex = correct };
    }

    /// <summary>Persists the attempt so it can be resumed (and summarised on the Home page).</summary>
    private void SaveSession(bool finished = false, bool passed = false)
    {
        if (!_resumable)
            return;

        _progress.SaveQuizSession(new QuizSession(
            Language, LevelId, CurrentIndex, CorrectCount, SessionXp, finished, passed, DateTimeOffset.Now));
    }

    private void ResetQuestion()
    {
        SelectedChoice = null;
        FeedbackVisible = false;
        WasCorrect = false;
        Explanation = "";
        ComboText = "";
        RefreshCurrent();
    }

    private void RefreshCurrent()
    {
        OnPropertyChanged(nameof(Current));
        OnPropertyChanged(nameof(CorrectChoice));
        OnPropertyChanged(nameof(ProgressText));
        OnPropertyChanged(nameof(IsLastQuestion));
    }

    [RelayCommand(CanExecute = nameof(CanCheck))]
    private void Check()
    {
        if (FeedbackVisible || Current is null || SelectedChoice is null)
            return;

        int chosen = -1;
        for (int i = 0; i < Current.Choices.Count; i++)
        {
            if (Current.Choices[i] == SelectedChoice)
            {
                chosen = i;
                break;
            }
        }

        FeedbackVisible = true;
        WasCorrect = chosen == Current.CorrectIndex;
        Explanation = Current.Explanation;

        if (WasCorrect)
        {
            CorrectCount++;
            if (!_alreadySolved.Contains(Current.Id))
            {
                SessionXp += _progress.RecordTheorySolve(
                    Current.Id, Current.XpReward, DateOnly.FromDateTime(DateTime.Today));
            }

            // a cada respostas certas seguidas, um bonus (uma vez por pergunta+marco)
            ComboStreak++;
            var comboKey = ComboRules.MilestoneKey(Current.Id, ComboStreak);
            if (comboKey is not null)
            {
                var bonus = _progress.RecordTheorySolve(
                    comboKey, ComboRules.BonusXp, DateOnly.FromDateTime(DateTime.Today));
                ComboXp += bonus;
                SessionXp += bonus;
                ComboText = ComboRules.MilestoneText(ComboStreak);
            }
        }
        else
        {
            ComboStreak = 0;
        }

        SaveSession();
    }

    private bool CanCheck() => !FeedbackVisible && SelectedChoice is not null && !Finished;

    partial void OnFeedbackVisibleChanged(bool value) => CheckCommand.NotifyCanExecuteChanged();

    partial void OnSelectedChoiceChanged(string? value) => CheckCommand.NotifyCanExecuteChanged();

    [RelayCommand]
    private void Next()
    {
        if (!FeedbackVisible)
            return;

        if (CurrentIndex < Questions.Count - 1)
        {
            CurrentIndex++;
            ResetQuestion();
            SaveSession();
            return;
        }

        // Quiz finished: record the session and apply the 80% pass rule.
        var outcome = _progress.RecordTheorySession(
            _trackKey, LevelId, CorrectCount, Questions.Count, _completionBonus,
            DateOnly.FromDateTime(DateTime.Today));

        ModulePassed = outcome.Passed;
        CompletionXp = outcome.CompletionXp;
        BestCorrect = outcome.BestCorrect;
        FeedbackVisible = false; // hides the popup so the summary is visible
        Finished = true;
        SaveSession(finished: true, passed: outcome.Passed);

        OnPropertyChanged(nameof(ResultText));
        OnPropertyChanged(nameof(SessionXpText));
        OnPropertyChanged(nameof(ComboSummaryText));
        OnPropertyChanged(nameof(CompletionText));
        OnPropertyChanged(nameof(BestText));
    }

    [RelayCommand]
    private void SelectChoice(string choice)
    {
        if (FeedbackVisible)
            return;

        // Escolher a resposta é a própria verificação: não há botão "Verificar".
        SelectedChoice = choice;
        Check();
    }

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(_backPage);

    [RelayCommand]
    private void GoHome() => _navigation.NavigateTo(AppPage.Home);
}