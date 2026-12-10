using System.Globalization;
using System.Text.RegularExpressions;

namespace CodeQuest.Models;

/// <summary>Uma cor oferecida no escolhedor de destaque.</summary>
public sealed record Swatch(string Hex, string Name);

/// <summary>
/// Preferências de aparência do jogador: tema claro/escuro e cor de destaque
/// (o "latão" que a app usa hoje). As cores derivadas (hover, soft, texto sobre
/// o acento) são calculadas a partir da escolhida, para qualquer cor funcionar
/// nos dois temas.
/// </summary>
public sealed partial record AppearanceSettings(bool Light, string AccentHex)
{
    /// <summary>O latão original da app.</summary>
    public const string DefaultAccentHex = "#E3A857";

    /// <summary>Cor secundária por omissão (azul-aço) do índice das páginas Aprender.</summary>
    public const string DefaultSectionHex = "#8AA5B8";

    /// <summary>Idioma da interface: "pt" (por omissão) ou "en".</summary>
    public string Language { get; init; } = "pt";

    /// <summary>
    /// Cor secundária: fundo do botão da secção que está a ser lida (Porquê, Onde se
    /// usa, …). É independente do acento, com paleta própria nas Definições.
    /// </summary>
    public string SectionHex { get; init; } = DefaultSectionHex;

    public AppLanguage AppLanguage => AppLanguageExtensions.FromSetting(Language);

    public static AppearanceSettings Default => new(false, DefaultAccentHex);

    public static IReadOnlyList<Swatch> Swatches { get; } = new[]
    {
        new Swatch("#E3A857", "Latão"),
        new Swatch("#7C9EB2", "Azul"),
        new Swatch("#8FB339", "Verde"),
        new Swatch("#C77DBB", "Roxo"),
        new Swatch("#D9603B", "Terracota"),
        new Swatch("#3D8B8B", "Turquesa"),
    };

    /// <summary>Paleta secundária: tons de estado, distintos do acento.</summary>
    public static IReadOnlyList<Swatch> SectionSwatches { get; } = new[]
    {
        new Swatch("#8AA5B8", "Azul-aço"),
        new Swatch("#8FB39A", "Sálvia"),
        new Swatch("#B49BC9", "Malva"),
        new Swatch("#C9A97C", "Areia"),
        new Swatch("#C98C86", "Coral"),
        new Swatch("#9AA3A8", "Ardósia"),
    };

    [GeneratedRegex(@"^#[0-9A-Fa-f]{6}$")]
    private static partial Regex HexRegex();

    public static bool IsValidHex(string? hex) => hex is not null && HexRegex().IsMatch(hex);

    /// <summary>Normaliza uma preferência vinda da base de dados (cor inválida cai no latão).</summary>
    public static AppearanceSettings Sanitize(AppearanceSettings settings) =>
        new(settings.Light, IsValidHex(settings.AccentHex) ? settings.AccentHex : DefaultAccentHex)
        {
            Language = settings.AppLanguage.ToSetting(),
            SectionHex = IsValidHex(settings.SectionHex) ? settings.SectionHex : DefaultSectionHex,
        };

    /// <summary>Cor do estado "hover": mais clara no escuro, mais escura no claro.</summary>
    public string HoverHex => Blend(AccentHex, Light ? "#000000" : "#FFFFFF", 0.12);

    /// <summary>Fundo suave do acento (cartões de desafio, badges).</summary>
    public string SoftHex => Blend(AccentHex, Light ? "#F4F1EA" : "#0E0F11", Light ? 0.82 : 0.80);

    /// <summary>
    /// Fundo suave da secção ativa. Mais denso que o <see cref="SoftHex"/>: a cor
    /// secundária é dessaturada e a 80 % desaparecia no fundo escuro.
    /// </summary>
    public string SectionSoftHex => Blend(SectionHex, Light ? "#F4F1EA" : "#0E0F11", Light ? 0.72 : 0.60);

    /// <summary>
    /// Cor secundária para texto e bordão (botões de navegação da barra de ação). No
    /// tema claro a cor pura não tem contraste sobre o papel, por isso escurece-se.
    /// </summary>
    public string SecondaryInkHex => Light ? Blend(SectionHex, "#0E0F11", 0.35) : SectionHex;

    /// <summary>Texto sobre o acento: escuro sobre cores claras, branco sobre escuras.</summary>
    public string OnAccentHex => Luminance(AccentHex) > 0.45 ? "#14110B" : "#FFFFFF";

    private static (int R, int G, int B) Rgb(string hex) => (
        Convert.ToInt32(hex.Substring(1, 2), 16),
        Convert.ToInt32(hex.Substring(3, 2), 16),
        Convert.ToInt32(hex.Substring(5, 2), 16));

    private static string Blend(string hex, string target, double amount)
    {
        var (r1, g1, b1) = Rgb(hex);
        var (r2, g2, b2) = Rgb(target);
        byte Mix(int a, int b) => (byte)Math.Clamp((int)Math.Round(a + (b - a) * amount), 0, 255);
        return string.Create(CultureInfo.InvariantCulture, $"#{Mix(r1, r2):X2}{Mix(g1, g2):X2}{Mix(b1, b2):X2}");
    }

    private static double Luminance(string hex)
    {
        var (r, g, b) = Rgb(hex);
        double Linear(int channel)
        {
            var c = channel / 255.0;
            return c <= 0.03928 ? c / 12.92 : Math.Pow((c + 0.055) / 1.055, 2.4);
        }
        return 0.2126 * Linear(r) + 0.7152 * Linear(g) + 0.0722 * Linear(b);
    }
}