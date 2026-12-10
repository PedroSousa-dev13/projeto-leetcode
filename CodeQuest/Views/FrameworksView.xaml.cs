using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Media;
using System.Windows.Media.Animation;
using System.Windows.Threading;
using CodeQuest.Models;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class FrameworksView : UserControl
{
    private FrameworksViewModel? _vm;
    private DispatcherTimer? _copyTimer;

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
        if (_vm.ShowModule)
            PageScroll.ScrollToTop();
    }

    /// <summary>Progresso de leitura da lição do módulo.</summary>
    private void PageScroll_OnScrollChanged(object sender, ScrollChangedEventArgs e)
    {
        if (ReadingProgress.RenderTransform is not ScaleTransform scale)
            return;

        double max = PageScroll.ScrollableHeight;
        scale.ScaleX = max <= 0 ? 0 : Math.Clamp(PageScroll.VerticalOffset / max, 0, 1);
    }

    private void Top_OnClick(object sender, RoutedEventArgs e) => PageScroll.ScrollToTop();

    /// <summary>Índice do módulo: faz scroll até à secção indicada no Tag do botão.</summary>
    private void Toc_OnClick(object sender, RoutedEventArgs e)
    {
        if (sender is FrameworkElement { Tag: string targetName }
            && FindName(targetName) is FrameworkElement target)
        {
            target.BringIntoView();
        }
    }

    private void CopyCode_OnClick(object sender, RoutedEventArgs e)
    {
        if (sender is not FrameworkElement { DataContext: FrameworkLessonSection section }
            || section.Example is null
            || string.IsNullOrWhiteSpace(section.Example.Code))
            return;

        try
        {
            Clipboard.SetText(section.Example.Code);
        }
        catch
        {
            // o clipboard pode estar ocupado por outra app: falha em silêncio
            return;
        }

        if (sender is Button { Content: TextBlock label })
        {
            label.Text = Localization.LocalizationService.T("FwCopied");

            _copyTimer?.Stop();
            _copyTimer = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(1400) };
            _copyTimer.Tick += (_, _) =>
            {
                label.Text = Localization.LocalizationService.T("FwCopy");
                _copyTimer?.Stop();
            };
            _copyTimer.Start();
        }
    }
}
