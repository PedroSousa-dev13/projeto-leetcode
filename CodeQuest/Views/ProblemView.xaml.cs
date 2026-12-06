using System.ComponentModel;
using System.Windows.Controls;
using CodeQuest.Models;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class ProblemView : UserControl
{
    private bool _syncingFromViewModel;
    private bool _updatingFromEditor;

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
            if (string.Equals(vm.Code, code, StringComparison.Ordinal)) return;
            // remember that this change CAME FROM the editor: echoing it back would
            // reset the caret (the text would then be typed backwards)
            _updatingFromEditor = true;
            try { vm.Code = code; }
            finally { _updatingFromEditor = false; }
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
        if (_updatingFromEditor) return; // the editor is the source: never echo back
        if (e.PropertyName == nameof(ProblemViewModel.Code) && DataContext is ProblemViewModel vm)
            PushToEditor(vm.Code);
    }

    private void Success_OnMouseLeftButtonUp(object sender, System.Windows.Input.MouseButtonEventArgs e)
    {
        if (DataContext is ProblemViewModel vm && vm.NextProblemCommand.CanExecute(null))
            vm.NextProblemCommand.Execute(null);
    }

    private void PushToEditor(string code)
    {
        _syncingFromViewModel = true;
        Editor.Text = code;
        _syncingFromViewModel = false;
    }
}