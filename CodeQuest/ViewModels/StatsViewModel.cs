using System.Collections.ObjectModel;
using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

using static LocalizationService;

public record FrameworkStatCard(
    string Name,
    string Icon,
    string AccentColor,
    string Language,
    string StatusText,
    int PassedModules,
    int TotalModules,
    int SolvedExercises,
    int TotalExercises);

public record LanguageCard(
    CodingLanguage Language,
    string Name,
    string AccentColor,
    bool Available,
    string StatusText,
    int SolvedCount,
    int TotalProblems,
    int SolvedTheoryCount,
    int TotalTheoryCount)
{
    public string Icon => TechnologyIconCatalog.ForLanguage(Language);
}

/// <summary>The "Estatísticas" window: player summary, progress, badges, languages and backup.</summary>
public partial class StatsViewModel : ObservableObject
{
    private readonly INavigationService _navigation;
    private readonly IProgressStore _progress;

    [ObservableProperty] private string _transferStatus = "";
    [ObservableProperty] private ProgressStatistics _statistics = new(0, 1, 0, 0, 0, 0, 0, 0, 0);
    [ObservableProperty] private int _playerLevel;
    [ObservableProperty] private int _totalXp;
    [ObservableProperty] private int _currentStreak;

    // Aparencia: tema claro/escuro e cor de destaque
    [ObservableProperty] private bool _lightTheme;
    [ObservableProperty] private string _accentHex = AppearanceSettings.DefaultAccentHex;
    [ObservableProperty] private string _appearanceStatus = "";

    public ObservableCollection<Achievement> Achievements { get; } = [];
    public ObservableCollection<LanguageCard> Languages { get; } = [];

    /// <summary>Progresso por framework - a página é comum aos dois modos e agrega tudo.</summary>
    public ObservableCollection<FrameworkStatCard> Frameworks { get; } = [];

    /// <summary>Cores oferecidas para o destaque (com o pincel já pronto para o botão).</summary>
    public record SwatchItem(string Hex, string Name, System.Windows.Media.Brush Preview);

    public ObservableCollection<SwatchItem> AccentSwatches { get; } = [];

    public string LockIconPath { get; } = AchievementCatalog.Icon("lock");

    public string AchievementsText => $"{Achievements.Count(a => a.Earned)}/{Achievements.Count} badges earned";

    /// <summary>Nível e XP do hero (ver <see cref="PlayerXp"/>).</summary>
    public PlayerXp Player { get; }

    public StatsViewModel(
        INavigationService navigation,
        ILevelCatalog catalog,
        IFrameworkCatalog frameworks,
        IFrameworkExerciseCatalog frameworkExercises,
        IProgressStore progress,
        IRuntimeDetector runtime)
    {
        _navigation = navigation;
        _progress = progress;

        var snapshot = progress.Get();
        var allCatalogs = catalog.GetAll();

        Player = PlayerXp.From(snapshot);
        PlayerLevel = snapshot.PlayerLevel;
        TotalXp = snapshot.TotalXp;
        CurrentStreak = snapshot.CurrentStreak;
        // a pagina e comum aos dois modos: os totais tem de contar linguagens e frameworks
        var frameworkTracks = frameworkExercises.GetAll();
        Statistics = AchievementCatalog.Summarize(
            snapshot,
            allCatalogs,
            frameworkTracks.Sum(t => t.Problems.Count),
            frameworks.GetAll().Sum(f => f.AllQuestions.Count()),
            frameworks.GetAll().Sum(f => f.Modules.Count));

        // aparência guardada
        var appearance = progress.GetAppearance();
        LightTheme = appearance.Light;
        AccentHex = appearance.AccentHex;
        foreach (var swatch in AppearanceSettings.Swatches)
        {
            AccentSwatches.Add(new SwatchItem(swatch.Hex, swatch.Name, BrushFor(swatch.Hex)));
        }
        foreach (var achievement in AchievementCatalog.Evaluate(snapshot, allCatalogs))
            Achievements.Add(achievement);
        var solvedCode = snapshot.SolvedProblemIds;
        var solvedTheory = snapshot.SolvedTheoryIds;
        foreach (var languageCatalog in allCatalogs)
        {
            var problems = languageCatalog.Levels.SelectMany(l => l.Problems).ToList();
            var theory = languageCatalog.Levels.SelectMany(l => l.TheoryQuestions).ToList();
            var solvedCount = problems.Count(p => solvedCode.Contains(p.Id));
            var solvedTheoryCount = theory.Count(q => solvedTheory.Contains(q.Id));
            var available = runtime.IsAvailable(languageCatalog.Language);
            Languages.Add(new LanguageCard(
                languageCatalog.Language,
                languageCatalog.Language.DisplayName(),
                languageCatalog.Language.AccentColor(),
                available,
                available ? $"{solvedCount}/{problems.Count} código · {solvedTheoryCount}/{theory.Count} teoria" : "Runtime em falta",
                solvedCount,
                problems.Count,
                solvedTheoryCount,
                theory.Count));
        }

        // frameworks: modulos passados, questoes respondidas e exercicios resolvidos
        foreach (var framework in frameworks.GetAll())
        {
            var track = frameworkExercises.Find(framework.Id);
            int totalExercises = track?.Problems.Count ?? 0;
            int solvedExercises = track?.Problems.Count(p => snapshot.SolvedProblemIds.Contains(p.Id)) ?? 0;
            int passedModules = framework.Modules.Count(m => progress.IsModulePassed(framework.Id, m.Number));
            int questions = framework.AllQuestions.Count();
            int answered = framework.AllQuestions.Count(q => snapshot.SolvedTheoryIds.Contains(q.Id));

            Frameworks.Add(new FrameworkStatCard(
                framework.Name,
                framework.Icon,
                framework.AccentColor,
                framework.Language,
                $"{passedModules}/{framework.Modules.Count} módulos · {answered}/{questions} questões" +
                (totalExercises == 0 ? "" : $" · {solvedExercises}/{totalExercises} exercícios"),
                passedModules,
                framework.Modules.Count,
                solvedExercises,
                totalExercises));
        }
    }

    [RelayCommand]
    private void Back() => _navigation.NavigateToSlot(NavSlot.Home);

    public string DarkThemeLabel => LightTheme ? T("StatsThemeDark") : T("StatsThemeDark") + " ✓";

    public string LightThemeLabel => LightTheme ? T("StatsThemeLight") + " ✓" : T("StatsThemeLight");

    public string PortugueseLabel => LocalizationService.Language == AppLanguage.Pt ? "Português ✓" : "Português";

    public string EnglishLabel => LocalizationService.Language == AppLanguage.En ? "English ✓" : "English";

    public string CurrentAccentName =>
        AppearanceSettings.Swatches.FirstOrDefault(s => string.Equals(s.Hex, AccentHex, StringComparison.OrdinalIgnoreCase))?.Name
        ?? AccentHex;

    /// <summary>"Atual: Latão" — o formato vive na tabela, o valor vem daqui.</summary>
    public string AccentText => LocalizationService.Format("StatsAccentCurrent", CurrentAccentName);

    private static System.Windows.Media.Brush BrushFor(string hex) =>
        new System.Windows.Media.SolidColorBrush(
            System.Windows.Media.Color.FromRgb(
                System.Convert.ToByte(hex.Substring(1, 2), 16),
                System.Convert.ToByte(hex.Substring(3, 2), 16),
                System.Convert.ToByte(hex.Substring(5, 2), 16)));

    [RelayCommand]
    private void SetDarkTheme() => ApplyTheme(false);

    [RelayCommand]
    private void SetLightTheme() => ApplyTheme(true);

    [RelayCommand]
    private void ChooseAccent(string hex)
    {
        // 'with' preserva o idioma: construir AppearanceSettings de raiz repunha-o em pt
        var settings = ThemeService.Current with { AccentHex = hex };
        _progress.SaveAppearance(settings);
        ThemeService.ApplyAndRepaint(settings);
        AccentHex = hex;
        OnPropertyChanged(nameof(CurrentAccentName));
        OnPropertyChanged(nameof(AccentText));
        AppearanceStatus = T("StatsAccentApplied");
    }

    [RelayCommand]
    private void SetPortuguese() => ApplyLanguage(AppLanguage.Pt);

    [RelayCommand]
    private void SetEnglish() => ApplyLanguage(AppLanguage.En);

    private void ApplyLanguage(AppLanguage language)
    {
        if (LocalizationService.Language == language)
        {
            return;
        }

        var settings = ThemeService.Current with { Language = language.ToSetting() };
        _progress.SaveAppearance(settings);
        LocalizationService.Set(language);
        OnPropertyChanged(nameof(PortugueseLabel));
        OnPropertyChanged(nameof(EnglishLabel));
        OnPropertyChanged(nameof(DarkThemeLabel));
        OnPropertyChanged(nameof(LightThemeLabel));
        OnPropertyChanged(nameof(AccentText));
        AppearanceStatus = T("StatsLanguageApplied");
    }

    private void ApplyTheme(bool light)
    {
        var settings = ThemeService.Current with { Light = light };
        _progress.SaveAppearance(settings);
        ThemeService.ApplyAndRepaint(settings);
        LightTheme = light;
        OnPropertyChanged(nameof(DarkThemeLabel));
        OnPropertyChanged(nameof(LightThemeLabel));
        AppearanceStatus = light ? T("StatsThemeLightApplied") : T("StatsThemeDarkApplied");
    }

    [RelayCommand]
    private void ExportProgress()
    {
        var dialog = new Microsoft.Win32.SaveFileDialog
        {
            Title = "Exportar progresso",
            FileName = $"codequest-progress-{DateTime.Now:yyyyMMdd}.json",
            Filter = "JSON (*.json)|*.json|Todos os ficheiros (*.*)|*.*"
        };
        if (dialog.ShowDialog() != true) return;

        try
        {
            System.IO.File.WriteAllText(dialog.FileName, _progress.ExportProgressJson());
            TransferStatus = $"Progresso exportado para {System.IO.Path.GetFileName(dialog.FileName)}.";
        }
        catch (Exception ex)
        {
            TransferStatus = $"Falha ao exportar: {ex.Message}";
        }
    }

    [RelayCommand]
    private void ImportProgress()
    {
        var dialog = new Microsoft.Win32.OpenFileDialog
        {
            Title = "Importar progresso",
            Filter = "JSON (*.json)|*.json|Todos os ficheiros (*.*)|*.*"
        };
        if (dialog.ShowDialog() != true) return;

        try
        {
            var result = _progress.ImportProgressJson(System.IO.File.ReadAllText(dialog.FileName));
            TransferStatus = $"Importados {result.SolvedCount} problemas resolvidos, {result.TheoryCount} respostas de teoria e {result.ModulePassCount} resultados de módulos.";
            // re-navigate so the HUD and the cards show the restored progress
            _navigation.NavigateTo(AppPage.Stats);
        }
        catch (Exception ex)
        {
            TransferStatus = $"Falha ao importar: {ex.Message}";
        }
    }
}
