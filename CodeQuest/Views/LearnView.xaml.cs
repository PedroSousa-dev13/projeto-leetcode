using System.Windows;
using System.Windows.Controls;

namespace CodeQuest.Views;

public partial class LearnView : UserControl
{
    public LearnView()
    {
        InitializeComponent();
    }

    private void Top_OnClick(object sender, RoutedEventArgs e) => PageScroll.ScrollToTop();

    /// <summary>Índice da lição: faz scroll até à secção indicada no Tag do botão.</summary>
    private void Toc_OnClick(object sender, RoutedEventArgs e)
    {
        if (sender is FrameworkElement { Tag: string targetName }
            && FindName(targetName) is FrameworkElement target)
        {
            target.BringIntoView();
        }
    }
}
