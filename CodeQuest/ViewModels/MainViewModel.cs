using CodeQuest.Models;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using CodeQuest.Services;

namespace CodeQuest.ViewModels;

public partial class MainViewModel : ObservableObject
{
    private readonly INavigationService _navigation;
    private readonly IProgressStore _progress;

    public MainViewModel(INavigationService navigation, IProgressStore progress)
    {
        _navigation = navigation;
        _progress = progress;
        _navigation.Navigated += (_, _) => Refresh();
        Refresh();
    }

    [ObservableProperty] private int _totalXp;
    [ObservableProperty] private int _playerLevel;
    [ObservableProperty] private int _currentStreak;
    [ObservableProperty] private string _xpProgressText = "";
    [ObservableProperty] private int _xpIntoLevel;
    [ObservableProperty] private int _xpSpan;

    public string StreakText => CurrentStreak <= 0 ? "Streak: not started" : $"Streak: {CurrentStreak} day{(CurrentStreak == 1 ? "" : "s")}";

    [RelayCommand]
    private void GoHome() => _navigation.NavigateTo(AppPage.Home);

    [RelayCommand]
    private void GoExercises() => _navigation.NavigateTo(AppPage.Exercises);

    [RelayCommand]
    private void GoQuizzes() => _navigation.NavigateTo(AppPage.Quizzes);

    internal void Refresh()
    {
        var p = _progress.Get();
        TotalXp = p.TotalXp;
        PlayerLevel = p.PlayerLevel;
        CurrentStreak = p.CurrentStreak;

        int baseXp = UserProgress.XpForNextLevel(p.PlayerLevel - 1);
        int nextXp = UserProgress.XpForNextLevel(p.PlayerLevel);
        XpIntoLevel = Math.Clamp(p.TotalXp - baseXp, 0, nextXp - baseXp);
        XpSpan = nextXp - baseXp;
        XpProgressText = $"{TotalXp} XP — {XpSpan - XpIntoLevel} to level {p.PlayerLevel + 1}";
    }
}
