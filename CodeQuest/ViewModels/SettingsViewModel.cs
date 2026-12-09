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

    public SettingsViewModel(IRuntimeDetector detector, INavigationService navigation)
    {
        _detector = detector;
        _navigation = navigation;
        Load();
    }

    public ObservableCollection<ToolchainRow> Toolchains { get; } = [];

    [ObservableProperty] private string _summary = "";
    [ObservableProperty] private string _lastChecked = "";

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
        _ => ""
    };

    private static string InstallHintFor(CodingLanguage language) => language switch
    {
        CodingLanguage.Python => "winget install Python.Python.3.12",
        CodingLanguage.Java => "winget install EclipseAdoptium.Temurin.21.JDK",
        CodingLanguage.CSharp => "winget install Microsoft.DotNet.SDK.8",
        CodingLanguage.Cpp => "winget install BrechtSanders.WinLibs.POSIX.UCRT",
        CodingLanguage.Rust => "winget install Rustlang.Rustup",
        _ => ""
    };
}
