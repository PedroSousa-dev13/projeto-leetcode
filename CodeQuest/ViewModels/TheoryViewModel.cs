using System.Collections.ObjectModel;
using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public partial class TheoryViewModel : ObservableObject
{
    /// <summary>
    /// Quantos blocos uma sessão tem. O "10" do quiz de 30 deixa de ser um corte de
    /// conteúdo e passa a ser a unidade de ritmo: Aquecimento / Aplicação / Fecho.
    /// </summary>
    public const int BlockCount = 3;

    private readonly IProgressStore _progress;
    private readonly INavigationService _navigation;

    /// <summary>Um passo da ordem de jogo: pergunta e bloco a que pertence.</summary>
    private sealed record Step(TheoryQuestion Question, int Block);

    private readonly List<Step> _steps = [];

    // Estado por bloco (o ritmo vive aqui, não no modelo de conteúdo).
    private readonly int[] _blockCorrect = new int[BlockCount];
    private readonly int[] _blockAnswered = new int[BlockCount];
    private readonly bool[] _blockPlayedFromStart = new bool[BlockCount];
    private DateTimeOffset _blockStarted = DateTimeOffset.Now;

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
    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(FeedbackHeadline))]
    private bool _wasCorrect;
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
    [ObservableProperty] private string _backLabel = LocalizationService.T("TheoryBackQuizzes");

    // Combo: respostas certas seguidas dao XP extra; um erro reinicia a sequencia.
    // Desde o ritmo por blocos, a sequencia reinicia no inicio de cada bloco.
    [ObservableProperty] private int _comboStreak;
    [ObservableProperty] private int _comboXp;
    [ObservableProperty] private string _comboText = "";

    /// <summary>Micro-resumo que fecha cada bloco (acertos, revisões e tempo).</summary>
    [ObservableProperty]
    [NotifyPropertyChangedFor(nameof(NextLabel))]
    private bool _blockSummaryVisible;

    [ObservableProperty] private string _blockSummaryText = "";

    private readonly HashSet<string> _alreadySolved = [];
    private int _completionBonus;

    /// <summary>
    /// Progress key of the current module: a language slug for the Quizzes tab, a
    /// framework id for the Frameworks tab. The store treats both as opaque strings.
    /// </summary>
    private string _trackKey = "";

    /// <summary>Where "back" returns to - Quizzes or Frameworks.</summary>
    private AppPage _backPage = AppPage.Quizzes;

    /// <summary>Correct answers needed to pass (80%).</summary>
    public int NeededCorrect => (int)Math.Ceiling(Questions.Count * UserProgress.TheoryPassThreshold);

    public string PassRuleText => LocalizationService.Format(
        "TheoryPassRule", NeededCorrect, Questions.Count, UserProgress.TheoryPassThreshold.ToString("P0"));

    private Step? CurrentStep =>
        CurrentIndex >= 0 && CurrentIndex < _steps.Count ? _steps[CurrentIndex] : null;

    public TheoryQuestion? Current => CurrentStep?.Question;

    public string? CorrectChoice => Current is not null && Current.Choices.Count > Current.CorrectIndex
        ? Current.Choices[Current.CorrectIndex]
        : null;

    /// <summary>Quantas perguntas deste bloco, para o contador "Bloco 2 · 4/10".</summary>
    private int BlockSizeOf(int block) => _steps.Count(s => s.Block == block);

    private int BlocksInPlay => Math.Clamp(Questions.Count, 1, BlockCount);

    /// <summary>Segmentos preenchidos: perguntas já respondidas na primeira passagem.</summary>
    public int SegmentProgress => _steps.Take(Math.Max(0, CurrentIndex)).Count();

    public string ProgressText
    {
        get
        {
            var step = CurrentStep;
            if (step is null)
                return Questions.Count == 0 ? LocalizationService.T("TheoryNoQuestions") : "";

            var position = _steps.Take(CurrentIndex).Count(s => s.Block == step.Block);
            return LocalizationService.Format(
                "QuizBlockProgress", step.Block + 1, position + 1, BlockSizeOf(step.Block));
        }
    }

    /// <summary>
    /// Linha de enquadramento que abre cada bloco (muda o registo). Vazia no resto da sessão.
    /// </summary>
    public string ContextLine
    {
        get
        {
            var step = CurrentStep;
            if (step is null)
                return "";

            var firstOfBlock = _steps.FirstOrDefault(s => s.Block == step.Block);
            return ReferenceEquals(firstOfBlock, step)
                ? LocalizationService.T($"QuizBlockIntro{step.Block + 1}")
                : "";
        }
    }

    /// <summary>Nome do bloco atual (Aquecimento / Aplicação / Fecho).</summary>
    public string BlockTitle
    {
        get
        {
            var step = CurrentStep;
            return step is null ? "" : LocalizationService.T($"QuizBlock{step.Block + 1}");
        }
    }

    /// <summary>
    /// Tom do feedback: o registo de formulário ("Certo!") troca por um que explica
    /// que o erro é comum, para o erro não ser só um veredicto.
    /// </summary>
    public string FeedbackHeadline => LocalizationService.T(WasCorrect ? "QuizCorrectTone" : "QuizWrongTone");

    public bool IsLastQuestion => _steps.Count > 0 && CurrentIndex == _steps.Count - 1;

    public string ResultText => LocalizationService.Format(
        "TheoryResult", CorrectCount, Questions.Count,
        (CorrectCount * 100.0 / Math.Max(1, Questions.Count)).ToString("F0") + "%");

    public string SessionXpText => SessionXp > 0
        ? LocalizationService.Format("TheorySessionXp", SessionXp)
        : LocalizationService.T("TheoryNoNewXp");

    /// <summary>Linha do resumo para o XP ganho por sequências (0 = escondida).</summary>
    public string ComboSummaryText => ComboXp > 0
        ? LocalizationService.Format("TheoryComboSummary", ComboXp, ComboRules.Milestone)
        : "";

    public string CompletionText => CompletionXp > 0
        ? LocalizationService.Format("TheoryCompletion", CompletionXp)
        : LocalizationService.T("TheoryCompletionAgain");

    public string NextLabel => LocalizationService.T(IsLastQuestion ? "TheoryFinish" : "TheoryNext");

    public string ResultEmoji => ModulePassed ? "🏆" : "💪";

    public string ResultHeadline => LocalizationService.T(ModulePassed ? "TheoryResultPassed" : "TheoryResultFailed");

    public string BestText => BestCorrect > 0
        ? LocalizationService.Format("TheoryBest", BestCorrect, Questions.Count)
        : "";

    partial void OnCurrentIndexChanged(int value)
    {
        RefreshCurrent();
        OnPropertyChanged(nameof(NextLabel));
    }

    public void Load(CodingLanguage language, int levelId, string levelTitle, int completionBonus, IReadOnlyList<TheoryQuestion> questions)
    {
        Language = language;
        LevelId = levelId;
        Title = LocalizationService.Format("TheoryTitleSuffix", levelTitle);
        _trackKey = language.Slug();
        _backPage = AppPage.Quizzes;
        BackLabel = LocalizationService.T("TheoryBackQuizzes");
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
        BackLabel = LocalizationService.T(backPage is AppPage.FrameworkQuizzes or AppPage.FrameworkLearn
            ? "TheoryBackFrameworks"
            : "TheoryBackQuizzes");
        Start(completionBonus, questions);
    }

    private void Start(int completionBonus, IReadOnlyList<TheoryQuestion> questions)
    {
        _completionBonus = completionBonus;
        _alreadySolved.Clear();
        _alreadySolved.UnionWith(_progress.Get().SolvedTheoryIds);

        // Ordem de jogo: famílias intercaladas, para a mesma ideia não aparecer duas
        // vezes seguidas. A semente é fixa para a retoma cair na mesma pergunta.
        var ordered = QuizOrdering.Interleave(questions, q => QuizOrdering.FamilyOf(q.Prompt), seed: 0);
        Questions = new ObservableCollection<TheoryQuestion>(ordered);

        BuildSteps();
        ResetBlocks();

        CorrectCount = 0;
        SessionXp = 0;
        ComboStreak = 0;
        ComboXp = 0;
        ComboText = "";
        Finished = false;
        ModulePassed = false;
        CompletionXp = 0;
        BestCorrect = 0;
        BlockSummaryVisible = false;
        BlockSummaryText = "";
        CurrentIndex = 0;
        _blockPlayedFromStart[0] = true;
        _blockStarted = DateTimeOffset.Now;
        ResetQuestion();

        // resume an unfinished attempt at this module (saved by a previous session)
        var saved = _progress.GetLastQuizSession(_trackKey);
        if (saved is null || saved.Finished || saved.LevelId != LevelId
            || Questions.Count == 0 || (saved.CurrentIndex <= 0 && saved.CorrectCount <= 0))
        {
            return;
        }

        // CurrentIndex é guardado como "perguntas respondidas", por isso retoma na
        // próxima pergunta por responder.
        CurrentIndex = Math.Clamp(saved.CurrentIndex, 0, Questions.Count - 1);
        CorrectCount = saved.CorrectCount;
        SessionXp = saved.SessionXp;

        // Um bloco só fecha com micro-resumo se foi jogado desde a primeira pergunta;
        // retomar a meio não pode inventar "3 de 4" para um bloco que já ia a meio.
        var block = _steps[CurrentIndex].Block;
        var firstOfBlock = _steps.FindIndex(s => s.Block == block);
        _blockPlayedFromStart[block] = CurrentIndex == firstOfBlock;
        _blockStarted = DateTimeOffset.Now;
    }

    private int BlockSize => BlocksInPlay == 0 ? 0 : (int)Math.Ceiling((double)Questions.Count / BlocksInPlay);

    /// <summary>As perguntas intercaladas por família e cortadas em blocos, cada uma uma só vez.</summary>
    private void BuildSteps()
    {
        _steps.Clear();
        var blocks = BlocksInPlay;
        var size = BlockSize;

        for (var block = 0; block < blocks; block++)
        {
            var start = block * size;
            var end = Math.Min(Questions.Count, start + size);
            for (var i = start; i < end; i++)
                _steps.Add(new Step(ShuffleChoices(Questions[i]), block));
        }
    }

    private void ResetBlocks()
    {
        for (var i = 0; i < BlockCount; i++)
        {
            _blockCorrect[i] = 0;
            _blockAnswered[i] = 0;
            _blockPlayedFromStart[i] = false;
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
        _progress.SaveQuizSession(new QuizSession(
            _trackKey, LevelId, SegmentProgress, CorrectCount, SessionXp, finished, passed, DateTimeOffset.Now));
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
        OnPropertyChanged(nameof(ContextLine));
        OnPropertyChanged(nameof(BlockTitle));
        OnPropertyChanged(nameof(SegmentProgress));
        OnPropertyChanged(nameof(NextLabel));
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

        var step = CurrentStep!;
        FeedbackVisible = true;
        WasCorrect = chosen == Current.CorrectIndex;
        Explanation = Current.Explanation;

        _blockAnswered[step.Block]++;

        if (WasCorrect)
        {
            CorrectCount++;
            _blockCorrect[step.Block]++;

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

    private bool CanCheck() => !FeedbackVisible && SelectedChoice is not null && !Finished && !BlockSummaryVisible;

    partial void OnFeedbackVisibleChanged(bool value) => CheckCommand.NotifyCanExecuteChanged();

    partial void OnSelectedChoiceChanged(string? value) => CheckCommand.NotifyCanExecuteChanged();

    partial void OnBlockSummaryVisibleChanged(bool value) => CheckCommand.NotifyCanExecuteChanged();

    [RelayCommand]
    private void Next()
    {
        if (!FeedbackVisible && !BlockSummaryVisible)
            return;

        // O micro-resumo do bloco está à frente: seguir para o bloco seguinte (ou fechar).
        if (BlockSummaryVisible)
        {
            BlockSummaryVisible = false;
            if (CurrentIndex < _steps.Count - 1)
                Advance();
            else
                Finish();
            return;
        }

        var step = CurrentStep!;

        // Fim do bloco: micro-resumo e segue (não há segunda oportunidade).
        if (IsLastOfBlock(step.Block))
        {
            ShowBlockSummary(step.Block);
            return;
        }

        Advance();
    }

    private bool IsLastOfBlock(int block) =>
        !_steps.Skip(CurrentIndex + 1).Any(s => s.Block == block);

    private void Advance()
    {
        if (CurrentIndex >= _steps.Count - 1)
        {
            Finish();
            return;
        }

        CurrentIndex++;
        var step = _steps[CurrentIndex];

        // O combo é por bloco: reinicia quando começa um bloco novo.
        if (_steps.Take(CurrentIndex).All(s => s.Block != step.Block))
        {
            ComboStreak = 0;
            _blockPlayedFromStart[step.Block] = true;
            _blockStarted = DateTimeOffset.Now;
        }

        ResetQuestion();
        SaveSession();
    }

    /// <summary>Fecha o bloco com acertos e tempo — só se o bloco foi jogado de início.</summary>
    private void ShowBlockSummary(int block)
    {
        if (!_blockPlayedFromStart[block])
        {
            if (CurrentIndex < _steps.Count - 1)
                Advance();
            else
                Finish();
            return;
        }

        var seconds = (int)Math.Max(0, (DateTimeOffset.Now - _blockStarted).TotalSeconds);
        BlockSummaryText = LocalizationService.Format(
            "QuizBlockSummary", block + 1, _blockCorrect[block], _blockAnswered[block], seconds);

        FeedbackVisible = false; // esconde o painel de feedback para o resumo ficar visível
        BlockSummaryVisible = true;
        OnPropertyChanged(nameof(NextLabel));
    }

    private void Finish()
    {
        BlockSummaryVisible = false;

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
        if (FeedbackVisible || BlockSummaryVisible)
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
