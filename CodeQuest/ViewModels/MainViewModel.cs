using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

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
        _navigation.ModeChanged += (_, _) => RefreshMode();
        _progress.ProgressChanged += (_, _) => Refresh();
        Refresh();
        RefreshMode();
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

    /// <summary>The switch under the logo: which world the sidebar lists.</summary>
    [ObservableProperty] private NavMode _mode;

    /// <summary>True when the switch is ON (frameworks).</summary>
    public bool FrameworksOn => Mode == NavMode.Frameworks;

    partial void OnModeChanged(NavMode value) => OnPropertyChanged(nameof(FrameworksOn));

    [RelayCommand]
    private void SetLanguages() => _navigation.SetMode(NavMode.Languages);

    [RelayCommand]
    private void SetFrameworks() => _navigation.SetMode(NavMode.Frameworks);

    /// <summary>Toggles the switch: the same control reports both states.</summary>
    [RelayCommand]
    private void ToggleMode() =>
        _navigation.SetMode(Mode == NavMode.Languages ? NavMode.Frameworks : NavMode.Languages);

    // Os cinco botoes da sidebar: cada um abre a pagina do modo ativo.
    [RelayCommand]
    private void GoHome() => _navigation.NavigateToSlot(NavSlot.Home);

    [RelayCommand]
    private void GoLearn() => _navigation.NavigateToSlot(NavSlot.Learn);

    [RelayCommand]
    private void GoExercises() => _navigation.NavigateToSlot(NavSlot.Exercises);

    [RelayCommand]
    private void GoQuizzes() => _navigation.NavigateToSlot(NavSlot.Quizzes);

    [RelayCommand]
    private void GoStats() => _navigation.NavigateToSlot(NavSlot.Stats);

    [RelayCommand]
    private void GoSettings() => _navigation.NavigateToSlot(NavSlot.Settings);

    private void RefreshMode() => Mode = _navigation.Mode;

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
        XpProgressText = LocalizationService.Format(
            "XpProgress", TotalXp, XpSpan - XpIntoLevel, p.PlayerLevel + 1);
    }

    private async Task HideLevelUpAsync()
    {
        await Task.Delay(2800);
        LevelUpVisible = false;
    }
}
