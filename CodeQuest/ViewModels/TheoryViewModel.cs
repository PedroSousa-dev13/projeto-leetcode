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
    [ObservableProperty] private string _title = "";
    [ObservableProperty] private ObservableCollection<TheoryQuestion> _questions = [];

    [ObservableProperty] private int _currentIndex;
    [ObservableProperty] private string? _selectedChoice;
    [ObservableProperty] private bool _feedbackVisible;
    [ObservableProperty] private bool _wasCorrect;
    [ObservableProperty] private string _explanation = "";
    [ObservableProperty] private int _correctCount;
    [ObservableProperty] private int _sessionXp;
    [ObservableProperty] private bool _finished;

    private readonly HashSet<string> _alreadySolved = [];

    public TheoryQuestion? Current =>
        CurrentIndex >= 0 && CurrentIndex < Questions.Count ? Questions[CurrentIndex] : null;

    public string? CorrectChoice => Current is not null && Current.Choices.Count > Current.CorrectIndex
        ? Current.Choices[Current.CorrectIndex]
        : null;

    public string ProgressText => Questions.Count == 0
        ? "No questions in this module yet."
        : $"Question {CurrentIndex + 1} of {Questions.Count}";

    public bool IsLastQuestion => Questions.Count > 0 && CurrentIndex == Questions.Count - 1;

    public string ResultText => $"{CorrectCount} of {Questions.Count} correct";

    public string SessionXpText => SessionXp > 0 ? $"+{SessionXp} XP" : "No new XP (already answered before)";

    public string NextLabel => IsLastQuestion ? "Finish →" : "Next →";

    partial void OnCurrentIndexChanged(int value)
    {
        RefreshCurrent();
        OnPropertyChanged(nameof(NextLabel));
    }

    public void Load(CodingLanguage language, string levelTitle, IReadOnlyList<TheoryQuestion> questions)
    {
        Language = language;
        Title = $"{levelTitle} — Theory";
        Questions = new ObservableCollection<TheoryQuestion>(questions);
        _alreadySolved.Clear();
        _alreadySolved.UnionWith(_progress.Get().SolvedTheoryIds);

        CorrectCount = 0;
        SessionXp = 0;
        Finished = false;
        CurrentIndex = 0;
        ResetQuestion();
    }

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
        }
        else
        {
            Finished = true;
        }
    }

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(AppPage.Levels, new LevelsNavParam(Language));
}