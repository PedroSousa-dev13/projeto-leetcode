using System.Windows;
using System.Windows.Media;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Aplica o tema (claro/escuro) e a cor de destaque escolhidos.
///
/// Os dicionários de tema estão fundidos em App.xaml; trocar de tema é substituir
/// o bloco escuro (Styles + Coding + Theory) pelo <c>Light.xaml</c>, na mesma
/// posição da lista. A cor de destaque é escrita nas chaves de acento do
/// dicionário raiz da aplicação, que tem precedência sobre os fundidos - por isso
/// uma cor qualquer funciona sem mexer nos ficheiros de tema.
///
/// As vistas são recriadas a cada navegação, por isso a mudança aparece de
/// imediato nas páginas visitadas a seguir (o chrome da janela muda no arranque).
/// </summary>
public static class ThemeService
{
    private static readonly string[] DarkSources = { "Styles.xaml", "Coding.xaml", "Theory.xaml" };
    private static readonly string[] ThemeSources = { "Styles.xaml", "Coding.xaml", "Theory.xaml", "Light.xaml" };

    /// <summary>Aparência em vigor (o chrome nativo lê-a para escolher titlebar clara/escura).</summary>
    public static AppearanceSettings Current { get; private set; } = AppearanceSettings.Default;

    public static void Apply(AppearanceSettings settings)
    {
        Current = settings;
        // O idioma viaja nas mesmas preferências: aplicá-lo aqui garante que arranca
        // antes de a primeira vista ser construída (e sobrevive a trocas de tema).
        Localization.LocalizationService.Set(settings.AppLanguage);

        var app = Application.Current;
        if (app is null)
        {
            return;
        }

        var merged = app.Resources.MergedDictionaries;

        // Posição original do bloco de tema, para o repor no mesmo lugar
        // (os ícones e os conversores ficam onde estavam).
        var slot = -1;
        for (var i = 0; i < merged.Count; i++)
        {
            if (ThemeSources.Contains(FileName(merged[i].Source)))
            {
                slot = i;
                break;
            }
        }

        if (slot < 0)
        {
            slot = 0;
        }

        for (var i = merged.Count - 1; i >= 0; i--)
        {
            if (ThemeSources.Contains(FileName(merged[i].Source)))
            {
                merged.RemoveAt(i);
            }
        }

        var insertAt = Math.Min(slot, merged.Count);
        if (settings.Light)
        {
            merged.Insert(insertAt, Load("Themes/Light.xaml"));
        }
        else
        {
            foreach (var source in DarkSources)
            {
                merged.Insert(insertAt++, Load($"Themes/{source}"));
            }
        }

        var accent = ColorFromHex(settings.AccentHex);
        SetBrush(app, "AccentBrush", accent);
        SetBrush(app, "GoldBrush", accent);
        SetBrush(app, "CdAccent", accent);
        SetBrush(app, "CdGold", accent);
        SetBrush(app, "ThGold", accent);
        SetBrush(app, "AccentHoverBrush", ColorFromHex(settings.HoverHex));
        SetBrush(app, "ThGoldHover", ColorFromHex(settings.HoverHex));
        SetBrush(app, "AccentSoftBrush", ColorFromHex(settings.SoftHex));
        SetBrush(app, "SecondarySoftBrush", ColorFromHex(settings.SectionSoftHex));
        SetBrush(app, "SecondaryInkBrush", ColorFromHex(settings.SecondaryInkHex));
        SetBrush(app, "OnAccentBrush", ColorFromHex(settings.OnAccentHex));
    }

    /// <summary>
    /// Aplica o tema em execução e manda recriar o shell, para que o chrome e a página
    /// atual fiquem com os pincéis novos (os já resolvidos por <c>StaticResource</c> não
    /// mudam sozinhos). Só depois da janela existir - no arranque usa-se <see cref="Apply"/>.
    /// </summary>
    public static void ApplyAndRepaint(AppearanceSettings settings)
    {
        Apply(settings);

        if (Application.Current is App app)
        {
            app.Dispatcher.BeginInvoke(
                new Action(app.ReloadShell),
                System.Windows.Threading.DispatcherPriority.Background);
        }
    }

    private static ResourceDictionary Load(string source) =>
        new() { Source = new Uri(source, UriKind.Relative) };    private static void SetBrush(Application app, string key, Color color) =>
        app.Resources[key] = new SolidColorBrush(color);

    private static Color ColorFromHex(string hex) =>
        Color.FromRgb(
            System.Convert.ToByte(hex.Substring(1, 2), 16),
            System.Convert.ToByte(hex.Substring(3, 2), 16),
            System.Convert.ToByte(hex.Substring(5, 2), 16));

    private static string FileName(Uri? source)
    {
        var path = source?.OriginalString ?? "";
        var slash = path.LastIndexOf('/');
        return slash >= 0 ? path[(slash + 1)..] : path;
    }
}
