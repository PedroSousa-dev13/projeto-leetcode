using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class ExercisesView : UserControl
{
    public ExercisesView()
    {
        InitializeComponent();
    }

    private void Language_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e)
    {
        if (sender is FrameworkElement { DataContext: ExerciseSection section }
            && DataContext is ExercisesViewModel vm
            && vm.SelectLanguageCommand.CanExecute(section))
        {
            vm.SelectLanguageCommand.Execute(section);
        }
    }

    private void Problem_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e)
    {
        if (sender is FrameworkElement { DataContext: ExerciseItem item, Tag: ExercisesViewModel vm }
            && vm.OpenProblemCommand.CanExecute(item))
        {
            vm.OpenProblemCommand.Execute(item);
        }
    }
}