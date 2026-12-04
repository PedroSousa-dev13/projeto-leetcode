using System.ComponentModel;
using System.Windows.Controls;
using CodeQuest.Models;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class ProblemView : UserControl
{
    private bool _syncingFromViewModel;

    public ProblemView()
    {
        InitializeComponent();
        DataContextChanged += (_, _) => BindViewModel();
    }

    private void BindViewModel()
    {
        if (DataContext is not ProblemViewModel vm) return;

        // new problem loaded -> push its starter code into the editor
        vm.PropertyChanged += OnViewModelPropertyChanged;
        Editor.EditorLanguage = vm.Language.Slug();
        PushToEditor(vm.Code);

        Editor.CodeChanged += (_, code) =>
        {
            if (_syncingFromViewModel) return;
            if (!string.Equals(vm.Code, code, StringComparison.Ordinal)) vm.Code = code;
        };

        // Ctrl+Enter inside the editor runs the solution
        Editor.RunRequested += async (_, _) =>
        {
            if (vm.RunCommand.CanExecute(null))
                await vm.RunCommand.ExecuteAsync(null);
        };
    }

    private void OnViewModelPropertyChanged(object? sender, PropertyChangedEventArgs e)
    {
        if (e.PropertyName == nameof(ProblemViewModel.Code) && DataContext is ProblemViewModel vm)
            PushToEditor(vm.Code);
    }

    private void PushToEditor(string code)
    {
        _syncingFromViewModel = true;
        Editor.Text = code;
        _syncingFromViewModel = false;
    }
}