using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class HomeView : UserControl
{
    public HomeView()
    {
        InitializeComponent();
    }

    private void Card_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e)
    {
        if (sender is not FrameworkElement { Tag: HomeViewModel vm, DataContext: LanguageCard card })
            return;

        vm.PlayLanguageCommand.Execute(card.Language);
    }
}
