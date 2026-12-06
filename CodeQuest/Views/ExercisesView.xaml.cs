using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Animation;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class ExercisesView : UserControl
{
    private ExercisesViewModel? _vm;

    public ExercisesView()
    {
        InitializeComponent();
        DataContextChanged += (_, _) => BindViewModel();
    }

    private void BindViewModel()
    {
        if (_vm is not null)
            _vm.PropertyChanged -= OnViewModelPropertyChanged;
        _vm = DataContext as ExercisesViewModel;
        if (_vm is not null)
            _vm.PropertyChanged += OnViewModelPropertyChanged;
    }

    /// <summary>Entrada animada da lista quando o detalhe de uma linguagem abre.</summary>
    private void OnViewModelPropertyChanged(object? sender, PropertyChangedEventArgs e)
    {
        if (e.PropertyName != nameof(ExercisesViewModel.ShowDetail) || _vm?.ShowDetail != true ||
            !SystemParameters.ClientAreaAnimation)
            return;

        DetailCard.BeginAnimation(OpacityProperty,
            new DoubleAnimation(0, 1, TimeSpan.FromMilliseconds(220)));
        if (DetailCard.RenderTransform is not TranslateTransform slide)
        {
            slide = new TranslateTransform();
            DetailCard.RenderTransform = slide;
        }

        slide.BeginAnimation(TranslateTransform.YProperty,
            new DoubleAnimation(12, 0, TimeSpan.FromMilliseconds(240))
            {
                EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseOut }
            });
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