using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class LevelsView : UserControl
{
    public LevelsView()
    {
        InitializeComponent();
    }

    private void Problem_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e)
    {
        if (sender is FrameworkElement { DataContext: ProblemProgress progress } && DataContext is LevelsViewModel vm)
            vm.OpenProblemCommand.Execute(progress);
    }
}
