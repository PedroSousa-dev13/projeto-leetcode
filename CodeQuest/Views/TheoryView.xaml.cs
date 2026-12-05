using System.Windows.Controls;
using System.Windows.Input;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class TheoryView : UserControl
{
    public TheoryView()
    {
        InitializeComponent();
    }

    /// <summary>Clicking the feedback popup moves on to the next question.</summary>
    private void Feedback_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e)
    {
        if (DataContext is TheoryViewModel vm && vm.NextCommand.CanExecute(null))
        {
            vm.NextCommand.Execute(null);
            e.Handled = true;
        }
    }
}
