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
        _progress.ProgressChanged += (_, _) => Refresh();
        Refresh();
    }

    [ObservableProperty] private int _totalXp;
    [ObservableProperty] private int _playerLevel;
    [ObservableProperty] private int _currentStreak;
    [ObservableProperty] private string _xpProgressText = "";
    [ObservableProperty] private int _xpIntoLevel;
    [ObservableProperty] private int _xpSpan;

    /// <summary>Shows the level-up celebration; hides itself after a moment.</summary>
    [ObservableProperty] private bool _levelUpVisible;
    [ObservableProperty] private int _levelUpLevel;

    [RelayCommand]
    private void GoHome() => _navigation.NavigateTo(AppPage.Home);

    [RelayCommand]
    private void GoLearn() => _navigation.NavigateTo(AppPage.Learn);

    [RelayCommand]
    private void GoStats() => _navigation.NavigateTo(AppPage.Stats);

    [RelayCommand]
    private void GoExercises() => _navigation.NavigateTo(AppPage.Exercises);

    [RelayCommand]
    private void GoQuizzes() => _navigation.NavigateTo(AppPage.Quizzes);

    internal void Refresh()
    {
        var p = _progress.Get();

        // Subiu de nível? (a primeira leitura, 0 -> 1, não conta como subida)
        if (PlayerLevel > 0 && p.PlayerLevel > PlayerLevel)
        {
            LevelUpLevel = p.PlayerLevel;
            LevelUpVisible = true;
            _ = HideLevelUpAsync();
        }

        TotalXp = p.TotalXp;
        PlayerLevel = p.PlayerLevel;
        CurrentStreak = p.CurrentStreak;

        int baseXp = UserProgress.XpForNextLevel(p.PlayerLevel - 1);
        int nextXp = UserProgress.XpForNextLevel(p.PlayerLevel);
        XpIntoLevel = Math.Clamp(p.TotalXp - baseXp, 0, nextXp - baseXp);
        XpSpan = nextXp - baseXp;
        XpProgressText = $"{TotalXp} XP · faltam {XpSpan - XpIntoLevel} para o nível {p.PlayerLevel + 1}";
    }

    private async Task HideLevelUpAsync()
    {
        await Task.Delay(2800);
        LevelUpVisible = false;
    }
}
