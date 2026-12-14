using System.IO;
using System.Linq;
using System.Text.RegularExpressions;
using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Aparência: tema claro/escuro e cor de destque personalizada. As cores
/// derivadas são matemática pura (testada aqui) e a preferência Persistida na
/// base de dados, viajando com o backup.
/// </summary>
public class AppearanceTests : IDisposable
{
    private readonly string _dataDir;
    private readonly string? _previous;

    public AppearanceTests()
    {
        _dataDir = Path.Combine(Path.GetTempPath(), "codequest-tests", Guid.NewGuid().ToString("N"));
        _previous = Environment.GetEnvironmentVariable("CODEQUEST_DATA_DIR");
        Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", _dataDir);
    }

    public void Dispose()
    {
        Environment.SetEnvironmentVariable("CODEQUEST_DATA_DIR", _previous);
        try { Directory.Delete(_dataDir, recursive: true); } catch { /* best effort */ }
    }

    [Fact]
    public void Defaults_are_dark_theme_with_the_brass_accent()
    {
        var settings = AppearanceSettings.Default;
        Assert.False(settings.Light);
        Assert.Equal("#E3A857", settings.AccentHex);
    }

    [Theory]
    [InlineData("nope")]
    [InlineData("#GGGGGG")]
    [InlineData("E3A857")]
    [InlineData("")]
    public void Invalid_accent_hex_falls_back_to_brass(string hex)
    {
        Assert.Equal("#E3A857", AppearanceSettings.Sanitize(new AppearanceSettings(false, hex)).AccentHex);
    }

    [Fact]
    public void Every_swatch_is_a_valid_hex_and_the_list_is_not_empty()
    {
        Assert.NotEmpty(AppearanceSettings.Swatches);
        Assert.All(AppearanceSettings.Swatches, s => Assert.True(AppearanceSettings.IsValidHex(s.Hex)));
        Assert.NotEmpty(AppearanceSettings.SectionSwatches);
        Assert.All(AppearanceSettings.SectionSwatches, s => Assert.True(AppearanceSettings.IsValidHex(s.Hex)));
    }

    [Fact]
    public void Invalid_section_hex_falls_back_to_the_default_secondary()
    {
        Assert.Equal(
            AppearanceSettings.DefaultSectionHex,
            AppearanceSettings.Sanitize(new AppearanceSettings(false, "#E3A857") { SectionHex = "azul" }).SectionHex);
    }

    [Fact]
    public void Derived_colors_are_valid_hex()
    {
        foreach (var swatch in AppearanceSettings.Swatches.Concat(AppearanceSettings.SectionSwatches))
        {
            var dark = new AppearanceSettings(false, swatch.Hex) { SectionHex = swatch.Hex };
            var light = new AppearanceSettings(true, swatch.Hex) { SectionHex = swatch.Hex };
            Assert.True(AppearanceSettings.IsValidHex(dark.HoverHex), $"{swatch.Name} dark hover");
            Assert.True(AppearanceSettings.IsValidHex(dark.SoftHex), $"{swatch.Name} dark soft");
            Assert.True(AppearanceSettings.IsValidHex(dark.SectionSoftHex), $"{swatch.Name} dark section soft");
            Assert.True(AppearanceSettings.IsValidHex(dark.SecondaryInkHex), $"{swatch.Name} dark section ink");
            Assert.True(AppearanceSettings.IsValidHex(light.SecondaryInkHex), $"{swatch.Name} light section ink");
            Assert.True(AppearanceSettings.IsValidHex(light.HoverHex), $"{swatch.Name} light hover");
            Assert.True(AppearanceSettings.IsValidHex(light.SoftHex), $"{swatch.Name} light soft");
            Assert.True(AppearanceSettings.IsValidHex(light.SectionSoftHex), $"{swatch.Name} light section soft");
        }
    }

    [Fact]
    public void On_accent_text_flips_with_the_accent_luminance()
    {
        // o latão é claro -> texto escuro por cima (como hoje)
        Assert.Equal("#14110B", new AppearanceSettings(false, "#E3A857").OnAccentHex);
        // um azul escuro -> texto branco por cima
        Assert.Equal("#FFFFFF", new AppearanceSettings(false, "#123A6B").OnAccentHex);
    }

    [Fact]
    public void Hover_is_lighter_than_the_accent_in_dark_theme_and_darker_in_light()
    {
        var dark = new AppearanceSettings(false, "#E3A857");
        var light = new AppearanceSettings(true, "#E3A857");
        Assert.True(Lum(dark.HoverHex) > Lum(dark.AccentHex), "hover mais claro no escuro");
        Assert.True(Lum(light.HoverHex) < Lum(light.AccentHex), "hover mais escuro no claro");
    }

    [Fact]
    public void Appearance_round_trips_through_the_store()
    {
        var store = new SqliteProgressStore();
        Assert.Equal(AppearanceSettings.Default, store.GetAppearance());

        var chosen = new AppearanceSettings(true, "#7C9EB2") { SectionHex = "#8FB39A" };
        store.SaveAppearance(chosen);
        var back = store.GetAppearance();
        Assert.True(back.Light);
        Assert.Equal("#7C9EB2", back.AccentHex);
        Assert.Equal("#8FB39A", back.SectionHex);

        // uma cor inválida guardada à força volta a cair no latão
        store.SaveAppearance(new AppearanceSettings(false, "laranja") { SectionHex = "azul" });
        Assert.Equal("#E3A857", store.GetAppearance().AccentHex);
        Assert.Equal(AppearanceSettings.DefaultSectionHex, store.GetAppearance().SectionHex);
    }

    [Fact]
    public void Appearance_travels_with_the_progress_backup()
    {
        var source = new SqliteProgressStore();
        source.SaveAppearance(new AppearanceSettings(true, "#D9603B"));
        var json = source.ExportProgressJson();

        var target = new SqliteProgressStore();
        target.ImportProgressJson(json);
        var restored = target.GetAppearance();
        Assert.True(restored.Light);
        Assert.Equal("#D9603B", restored.AccentHex);
    }

    /// <summary>
    /// O tema claro substitui Styles+Coding+Theory por Light.xaml. Uma chave que
    /// só exista no escuro rebenta a vista (foi o crash de Aprender: SecondaryButton).
    /// </summary>
    [Fact]
    public void Light_theme_defines_every_key_the_dark_dictionaries_define()
    {
        var themes = ThemesDirectory();
        var dark = Keys(themes, "Styles.xaml")
            .Concat(Keys(themes, "Coding.xaml"))
            .Concat(Keys(themes, "Theory.xaml"));
        var light = Keys(themes, "Light.xaml").ToHashSet();
        var missing = dark.Where(k => !light.Contains(k)).Distinct().OrderBy(k => k).ToArray();
        Assert.True(missing.Length == 0, "faltam no tema claro: " + string.Join(", ", missing));
    }

    private static string ThemesDirectory()
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null)
        {
            var candidate = Path.Combine(dir.FullName, "CodeQuest", "Themes");
            if (File.Exists(Path.Combine(candidate, "Light.xaml")))
                return candidate;
            dir = dir.Parent;
        }

        throw new DirectoryNotFoundException("CodeQuest/Themes");
    }

    private static IEnumerable<string> Keys(string themes, string file) =>
        Regex.Matches(File.ReadAllText(Path.Combine(themes, file)), "x:Key=\"([^\"]+)\"")
            .Select(m => m.Groups[1].Value);

    private static double Lum(string hex)
    {
        int Ch(int i) => System.Convert.ToInt32(hex.Substring(i, 2), 16);
        double Lin(int channel)
        {
            var c = channel / 255.0;
            return c <= 0.03928 ? c / 12.92 : System.Math.Pow((c + 0.055) / 1.055, 2.4);
        }
        return 0.2126 * Lin(Ch(1)) + 0.7152 * Lin(Ch(3)) + 0.0722 * Lin(Ch(5));
    }
}