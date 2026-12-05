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

    private readonly HashSet<string> _alreadySolved = [];
    private int _completionBonus;

    /// <summary>Correct answers needed to pass (80%).</summary>
    public int NeededCorrect => (int)Math.Ceiling(Questions.Count * UserProgress.TheoryPassThreshold);

    public string PassRuleText => $"Answer at least {NeededCorrect} of {Questions.Count} correctly ({UserProgress.TheoryPassThreshold:P0}) to pass this module.";

    public TheoryQuestion? Current =>
        CurrentIndex >= 0 && CurrentIndex < Questions.Count ? Questions[CurrentIndex] : null;

    public string? CorrectChoice => Current is not null && Current.Choices.Count > Current.CorrectIndex
        ? Current.Choices[Current.CorrectIndex]
        : null;

    public string ProgressText => Questions.Count == 0
        ? "No questions in this module yet."
        : $"Question {CurrentIndex + 1} of {Questions.Count} · {CorrectCount} correct so far";

    public bool IsLastQuestion => Questions.Count > 0 && CurrentIndex == Questions.Count - 1;

    public string ResultText => $"You answered {CorrectCount} of {Questions.Count} correctly ({CorrectCount * 100.0 / Math.Max(1, Questions.Count):F0}%)";

    public string SessionXpText => SessionXp > 0 ? $"+{SessionXp} XP from correct answers" : "No new XP (already answered before)";

    public string CompletionText => CompletionXp > 0
        ? $"Module passed! +{CompletionXp} XP bonus. The next level is now unlocked."
        : "Module already passed before, so no bonus XP this time.";

    public string NextLabel => IsLastQuestion ? "Finish →" : "Next →";

    public string ResultEmoji => ModulePassed ? "🏆" : "💪";

    public string ResultHeadline => ModulePassed ? "Module passed!" : "Not yet — give it another go";

    public string BestText => BestCorrect > 0 ? $"Your best score here is {BestCorrect}/{Questions.Count}." : "";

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
        Questions = new ObservableCollection<TheoryQuestion>(questions);
        _completionBonus = completionBonus;
        _alreadySolved.Clear();
        _alreadySolved.UnionWith(_progress.Get().SolvedTheoryIds);

        CorrectCount = 0;
        SessionXp = 0;
        Finished = false;
        ModulePassed = false;
        CompletionXp = 0;
        BestCorrect = 0;
        CurrentIndex = 0;
        ResetQuestion();

        // resume an unfinished attempt at this module (saved by a previous session)
        var saved = _progress.GetLastQuizSession();
        if (saved is not null && !saved.Finished && saved.Language == language && saved.LevelId == levelId
            && Questions.Count > 0 && (saved.CurrentIndex > 0 || saved.CorrectCount > 0))
        {
            CurrentIndex = Math.Clamp(saved.CurrentIndex, 0, Questions.Count - 1);
            CorrectCount = saved.CorrectCount;
            SessionXp = saved.SessionXp;
        }
    }

    /// <summary>Persists the attempt so it can be resumed (and summarised on the Home page).</summary>
    private void SaveSession(bool finished = false, bool passed = false) =>
        _progress.SaveQuizSession(new QuizSession(
            Language, LevelId, CurrentIndex, CorrectCount, SessionXp, finished, passed, DateTimeOffset.Now));

    private void ResetQuestion()
    {
        SelectedChoice = null;
        FeedbackVisible = false;
        WasCorrect = false;
        Explanation = "";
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
            Language.Slug(), LevelId, CorrectCount, Questions.Count, _completionBonus,
            DateOnly.FromDateTime(DateTime.Today));

        ModulePassed = outcome.Passed;
        CompletionXp = outcome.CompletionXp;
        BestCorrect = outcome.BestCorrect;
        FeedbackVisible = false; // hides the popup so the summary is visible
        Finished = true;
        SaveSession(finished: true, passed: outcome.Passed);

        OnPropertyChanged(nameof(ResultText));
        OnPropertyChanged(nameof(SessionXpText));
        OnPropertyChanged(nameof(CompletionText));
        OnPropertyChanged(nameof(BestText));
    }

    [RelayCommand]
    private void SelectChoice(string choice)
    {
        if (!FeedbackVisible)
            SelectedChoice = choice;
    }

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(AppPage.Quizzes);

    [RelayCommand]
    private void GoHome() => _navigation.NavigateTo(AppPage.Home);
}