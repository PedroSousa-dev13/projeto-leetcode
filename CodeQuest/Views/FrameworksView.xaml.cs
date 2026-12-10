using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Media;
using System.Windows.Media.Animation;
using System.Windows.Threading;
using CodeQuest.Controls;
using CodeQuest.Models;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class FrameworksView : UserControl
{
    private FrameworksViewModel? _vm;
    private DispatcherTimer? _copyTimer;
    private IReadOnlyList<Button>? _tocButtons;
    private int _activeSection = -1;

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

        if (_vm is null)
            return;

        if (e.PropertyName == nameof(FrameworksViewModel.ShowDetail) && !_vm.ShowDetail)
            return;
        if (e.PropertyName == nameof(FrameworksViewModel.ShowModule) && !_vm.ShowModule)
            return;

        if (_vm.ShowModule)
        {
            PageScroll.ScrollToTop();
            _activeSection = -1;
            // os alvos do índice só têm posição depois do layout do módulo novo
            Dispatcher.BeginInvoke(new Action(UpdateToc), DispatcherPriority.Loaded);
        }

        if (!SystemParameters.ClientAreaAnimation)
            return;

        BeginAnimation(OpacityProperty, new DoubleAnimation(0, 1, TimeSpan.FromMilliseconds(200)));
    }

    /// <summary>Progresso de leitura da lição do módulo.</summary>
    private void PageScroll_OnScrollChanged(object sender, ScrollChangedEventArgs e)
    {
        if (ReadingProgress.RenderTransform is ScaleTransform scale)
        {
            double max = PageScroll.ScrollableHeight;
            scale.ScaleX = max <= 0 ? 0 : Math.Clamp(PageScroll.VerticalOffset / max, 0, 1);
        }

        UpdateToc();
    }

    private void Top_OnClick(object sender, RoutedEventArgs e) => PageScroll.ScrollToTop();

    /// <summary>Índice do módulo: leva a secção indicada no Tag ao topo do viewport.</summary>
    private void Toc_OnClick(object sender, RoutedEventArgs e)
    {
        if (sender is FrameworkElement { Tag: string targetName }
            && FindName(targetName) is FrameworkElement { Visibility: Visibility.Visible } target)
        {
            // 32 = padding do PageScroll; +24 deixa o rótulo da secção (eyebrow) à vista
            var y = target.TranslatePoint(new Point(0, 0), PageScroll).Y + PageScroll.VerticalOffset;
            PageScroll.ScrollToVerticalOffset(Math.Max(y - 56, 0));
        }
    }

    /// <summary>Marca no índice a secção que está à frente (clique ou scroll).</summary>
    private void UpdateToc()
    {
        if (_vm?.ShowModule != true)
            return;

        _tocButtons ??= SectionToc.Buttons(TocBar);
        var index = SectionToc.ActiveIndex(_tocButtons, PageScroll, this);
        if (index == _activeSection)
            return;

        _activeSection = index;
        SectionToc.Apply(_tocButtons, this, index);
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
