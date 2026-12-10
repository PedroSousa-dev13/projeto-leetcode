using System.Windows;
using System.Windows.Controls;

namespace CodeQuest.Controls;

/// <summary>
/// Estado do índice das páginas Aprender: marca o botão da secção que está à frente,
/// ao clicar e ao fazer scroll (a última secção cujo topo passou a linha do viewport,
/// ou a última quando se chega ao fim da página).
/// </summary>
public static class SectionToc
{
    private const double Line = 60;

    /// <summary>Os botões do índice, pela ordem em que aparecem (ignora o rótulo).</summary>
    public static IReadOnlyList<Button> Buttons(Panel bar) =>
        bar.Children.OfType<Button>().ToList();

    public static int ActiveIndex(IReadOnlyList<Button> buttons, ScrollViewer scroll, FrameworkElement owner)
    {
        if (buttons.Count == 0)
            return -1;

        if (scroll.ScrollableHeight > 0 && scroll.VerticalOffset >= scroll.ScrollableHeight - 2)
            return buttons.Count - 1;

        var active = 0;
        for (var i = 0; i < buttons.Count; i++)
        {
            if (buttons[i].Tag is not string name
                || owner.FindName(name) is not FrameworkElement target
                || target.Visibility != Visibility.Visible)
                continue;

            double y;
            try
            {
                y = target.TranslatePoint(new Point(0, 0), scroll).Y;
            }
            catch (InvalidOperationException)
            {
                continue; // ainda fora da árvore visual
            }

            if (y <= Line)
                active = i;
        }

        return active;
    }

    public static void Apply(IReadOnlyList<Button> buttons, FrameworkElement owner, int active)
    {
        var normal = (Style)owner.FindResource("TocButton");
        var current = (Style)owner.FindResource("TocButtonActive");

        for (var i = 0; i < buttons.Count; i++)
            buttons[i].Style = i == active ? current : normal;
    }
}
