using System.Collections.ObjectModel;
using System.Diagnostics;
using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

/// <summary>One toolchain row on the Environment tab: found or missing, and where.</summary>
public record ToolchainRow(
    string Name,
    string StatusText,
    bool Available,
    string PathText,
    string InstallUrl,
    string InstallHint);

/// <summary>
/// Settings, with the Environment tab. The app is self-contained, but the judge compiles
/// and runs code with the toolchains installed on this machine, so the only honest answer
/// to "why does C# fail?" is a page that shows what was found and where.
/// </summary>
public partial class SettingsViewModel : ObservableObject
{
    private readonly IRuntimeDetector _detector;
    private readonly INavigationService _navigation;
    private readonly IProgressStore _progress;

    /// <summary>Cores oferecidas para o destaque (com o pincel já pronto para o botão).</summary>
    public record SwatchItem(string Hex, string Name, System.Windows.Media.Brush Preview, System.Windows.Input.ICommand Command);

    public SettingsViewModel(IRuntimeDetector detector, INavigationService navigation, IProgressStore progress)
    {
        _detector = detector;
        _navigation = navigation;
        _progress = progress;

        var appearance = progress.GetAppearance();
        LightTheme = appearance.Light;
        AccentHex = appearance.AccentHex;
        SectionHex = appearance.SectionHex;
        LoadSwatches();
        Load();
    }

    public ObservableCollection<ToolchainRow> Toolchains { get; } = [];

    public ObservableCollection<SwatchItem> AccentSwatches { get; } = [];

    public ObservableCollection<SwatchItem> SectionSwatches { get; } = [];

    [ObservableProperty] private string _summary = "";
    [ObservableProperty] private string _lastChecked = "";

    // Aparencia: tema claro/escuro e cor de destaque
    [ObservableProperty] private bool _lightTheme;
    [ObservableProperty] private string _accentHex = AppearanceSettings.DefaultAccentHex;
    [ObservableProperty] private string _sectionHex = AppearanceSettings.DefaultSectionHex;
    [ObservableProperty] private string _appearanceStatus = "";

    public string DarkThemeLabel => LightTheme ? LocalizationService.T("StatsThemeDark") : LocalizationService.T("StatsThemeDark") + " ✓";

    public string LightThemeLabel => LightTheme ? LocalizationService.T("StatsThemeLight") + " ✓" : LocalizationService.T("StatsThemeLight");

    public string PortugueseLabel => LocalizationService.Language == AppLanguage.Pt ? "Português ✓" : "Português";

    public string EnglishLabel => LocalizationService.Language == AppLanguage.En ? "English ✓" : "English";

    public string CurrentAccentName => SwatchName(AccentHex);

    public string CurrentSectionName => SwatchName(SectionHex);

    /// <summary>Recria as paletas com os nomes da língua ativa (a página não é recriada).</summary>
    private void LoadSwatches()
    {
        AccentSwatches.Clear();
        foreach (var swatch in AppearanceSettings.Swatches)
        {
            AccentSwatches.Add(new SwatchItem(swatch.Hex, SwatchName(swatch.Hex), BrushFor(swatch.Hex), ChooseAccentCommand));
        }

        SectionSwatches.Clear();
        foreach (var swatch in AppearanceSettings.SectionSwatches)
        {
            SectionSwatches.Add(new SwatchItem(swatch.Hex, SwatchName(swatch.Hex), BrushFor(swatch.Hex), ChooseSectionColorCommand));
        }
    }

    /// <summary>Nome traduzido da cor; o hex é o fallback para uma preferência antiga.</summary>
    private static string SwatchName(string hex) => hex.ToUpperInvariant() switch
    {
        "#E3A857" => LocalizationService.T("SwatchBrass"),
        "#7C9EB2" => LocalizationService.T("SwatchBlue"),
        "#8FB339" => LocalizationService.T("SwatchGreen"),
        "#C77DBB" => LocalizationService.T("SwatchPurple"),
        "#D9603B" => LocalizationService.T("SwatchTerracotta"),
        "#3D8B8B" => LocalizationService.T("SwatchTurquoise"),
        "#8AA5B8" => LocalizationService.T("SwatchSteelBlue"),
        "#8FB39A" => LocalizationService.T("SwatchSage"),
        "#B49BC9" => LocalizationService.T("SwatchMauve"),
        "#C9A97C" => LocalizationService.T("SwatchSand"),
        "#C98C86" => LocalizationService.T("SwatchCoral"),
        "#9AA3A8" => LocalizationService.T("SwatchSlate"),
        _ => hex,
    };

    /// <summary>"Atual: Latão" — o formato vive na tabela, o valor vem daqui.</summary>
    public string AccentText => LocalizationService.Format("StatsAccentCurrent", CurrentAccentName);

    /// <summary>"Atual: Azul-aço" para a cor do índice das páginas Aprender.</summary>
    public string SectionText => LocalizationService.Format("StatsAccentCurrent", CurrentSectionName);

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
        AppearanceStatus = LocalizationService.T("StatsAccentApplied");
    }

    [RelayCommand]
    private void ChooseSectionColor(string hex)
    {
        var settings = ThemeService.Current with { SectionHex = hex };
        _progress.SaveAppearance(settings);
        ThemeService.ApplyAndRepaint(settings);
        SectionHex = hex;
        OnPropertyChanged(nameof(CurrentSectionName));
        OnPropertyChanged(nameof(SectionText));
        AppearanceStatus = LocalizationService.T("StatsSectionApplied");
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
        LoadSwatches();
        OnPropertyChanged(nameof(PortugueseLabel));
        OnPropertyChanged(nameof(EnglishLabel));
        OnPropertyChanged(nameof(DarkThemeLabel));
        OnPropertyChanged(nameof(LightThemeLabel));
        OnPropertyChanged(nameof(CurrentAccentName));
        OnPropertyChanged(nameof(CurrentSectionName));
        OnPropertyChanged(nameof(AccentText));
        OnPropertyChanged(nameof(SectionText));
        AppearanceStatus = LocalizationService.T("StatsLanguageApplied");
    }

    private void ApplyTheme(bool light)
    {
        var settings = ThemeService.Current with { Light = light };
        _progress.SaveAppearance(settings);
        ThemeService.ApplyAndRepaint(settings);
        LightTheme = light;
        OnPropertyChanged(nameof(DarkThemeLabel));
        OnPropertyChanged(nameof(LightThemeLabel));
        AppearanceStatus = light
            ? LocalizationService.T("StatsThemeLightApplied")
            : LocalizationService.T("StatsThemeDarkApplied");
    }

    public void Load()
    {
        Toolchains.Clear();

        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            var path = _detector.GetExecutablePath(language);
            var found = !string.IsNullOrWhiteSpace(path);

            Toolchains.Add(new ToolchainRow(
                language.DisplayName(),
                LocalizationService.T(found ? "SettingsFound" : "SettingsMissing"),
                found,
                found ? path : _detector.GetMissingRuntimeMessage(language),
                InstallUrlFor(language),
                InstallHintFor(language)));
        }

        var available = Toolchains.Count(t => t.Available);
        Summary = LocalizationService.Format("SettingsSummary", available, Toolchains.Count);
        LastChecked = LocalizationService.Format("SettingsLastChecked", DateTime.Now.ToString("HH:mm:ss"));
    }

    [RelayCommand]
    private void Refresh()
    {
        _detector.Refresh();
        Load();
    }

    /// <summary>Opens the official page. Never runs an installer: that needs admin and consent.</summary>
    [RelayCommand]
    private void OpenInstallPage(string? url)
    {
        if (string.IsNullOrWhiteSpace(url))
            return;

        try
        {
            Process.Start(new ProcessStartInfo(url) { UseShellExecute = true });
        }
        catch
        {
            // A machine without a default browser is not a reason to crash the app.
        }
    }

    [RelayCommand]
    private void Back() => _navigation.NavigateTo(AppPage.Home);

    private static string InstallUrlFor(CodingLanguage language) => language switch
    {
        CodingLanguage.Python => "https://www.python.org/downloads/",
        CodingLanguage.Java => "https://adoptium.net/",
        CodingLanguage.CSharp => "https://dotnet.microsoft.com/download",
        CodingLanguage.Cpp => "https://winlibs.com/",
        CodingLanguage.Rust => "https://rustup.rs/",
        CodingLanguage.Php => "https://windows.php.net/download/",
        _ => ""
    };

    private static string InstallHintFor(CodingLanguage language) => language switch
    {
        CodingLanguage.Python => "winget install Python.Python.3.12",
        CodingLanguage.Java => "winget install EclipseAdoptium.Temurin.21.JDK",
        CodingLanguage.CSharp => "winget install Microsoft.DotNet.SDK.8",
        CodingLanguage.Cpp => "winget install BrechtSanders.WinLibs.POSIX.UCRT",
        CodingLanguage.Rust => "winget install Rustlang.Rustup",
        CodingLanguage.Php => "winget install PHP.PHP",
        _ => ""
    };
}
