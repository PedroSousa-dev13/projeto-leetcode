using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Animation;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class QuizzesView : UserControl
{
    private QuizzesViewModel? _vm;

    public QuizzesView()
    {
        InitializeComponent();
        DataContextChanged += (_, _) => BindViewModel();
    }

    private void BindViewModel()
    {
        if (_vm is not null)
            _vm.PropertyChanged -= OnViewModelPropertyChanged;
        _vm = DataContext as QuizzesViewModel;
        if (_vm is not null)
            _vm.PropertyChanged += OnViewModelPropertyChanged;
    }

    /// <summary>Cartão de linguagem clicado (mesmo comportamento da página Exercícios).</summary>
    private void Language_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e)
    {
        if (sender is FrameworkElement { DataContext: QuizSection section }
            && DataContext is QuizzesViewModel vm
            && vm.SelectLanguageCommand.CanExecute(section))
        {
            vm.SelectLanguageCommand.Execute(section);
        }
    }

    /// <summary>Entrada animada da lista quando os módulos de uma linguagem abrem.</summary>
    private void OnViewModelPropertyChanged(object? sender, PropertyChangedEventArgs e)
    {
        if (e.PropertyName != nameof(QuizzesViewModel.ShowDetail) || _vm?.ShowDetail != true ||
            !SystemParameters.ClientAreaAnimation)
            return;

        DetailPanel.BeginAnimation(OpacityProperty,
            new DoubleAnimation(0, 1, TimeSpan.FromMilliseconds(220)));
        if (DetailPanel.RenderTransform is not TranslateTransform slide)
        {
            slide = new TranslateTransform();
            DetailPanel.RenderTransform = slide;
        }

        slide.BeginAnimation(TranslateTransform.YProperty,
            new DoubleAnimation(12, 0, TimeSpan.FromMilliseconds(240))
            {
                EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseOut }
            });
    }
}
