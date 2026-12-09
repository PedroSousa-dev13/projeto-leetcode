using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Media;
using System.Windows.Media.Animation;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class FrameworksView : UserControl
{
    private FrameworksViewModel? _vm;

    public FrameworksView()
    {
        InitializeComponent();
        DataContextChanged += (_, _) => BindViewModel();
    }

    private void BindViewModel()
    {
        if (_vm is not null)
            _vm.PropertyChanged -= OnViewModelPropertyChanged;
        _vm = DataContext as FrameworksViewModel;
        if (_vm is not null)
            _vm.PropertyChanged += OnViewModelPropertyChanged;
    }

    /// <summary>Cartão de framework clicado (mesmo comportamento do cartão de linguagem dos Quizzes).</summary>
    private void Framework_OnClick(object sender, RoutedEventArgs e)
    {
        if (sender is FrameworkElement { DataContext: FrameworkSection section }
            && DataContext is FrameworksViewModel vm
            && vm.SelectFrameworkCommand.CanExecute(section))
        {
            vm.SelectFrameworkCommand.Execute(section);
        }
    }

    /// <summary>Entrada animada sempre que a lista de módulos ou a leitura de um módulo abre.</summary>
    private void OnViewModelPropertyChanged(object? sender, PropertyChangedEventArgs e)
    {
        if (e.PropertyName is not (nameof(FrameworksViewModel.ShowDetail) or nameof(FrameworksViewModel.ShowModule)))
            return;

        if (!SystemParameters.ClientAreaAnimation || _vm is null)
            return;

        if (e.PropertyName == nameof(FrameworksViewModel.ShowDetail) && !_vm.ShowDetail)
            return;
        if (e.PropertyName == nameof(FrameworksViewModel.ShowModule) && !_vm.ShowModule)
            return;

        BeginAnimation(OpacityProperty, new DoubleAnimation(0, 1, TimeSpan.FromMilliseconds(200)));
    }
}
