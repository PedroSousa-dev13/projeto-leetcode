using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Animation;
using System.Windows.Threading;
using CodeQuest.Controls;
using CodeQuest.Localization;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class LearnView : UserControl
{
    private LearnViewModel? _vm;
    private DispatcherTimer? _copyTimer;
    private readonly List<FrameworkElement> _blocks = [];
    private readonly HashSet<FrameworkElement> _animated = [];
    private IReadOnlyList<Button>? _tocButtons;
    private int _activeSection = -1;

    public LearnView()
    {
        InitializeComponent();
        DataContextChanged += (_, _) => BindViewModel();
    }

    private void BindViewModel()
    {
        if (_vm is not null)
            _vm.PropertyChanged -= OnViewModelPropertyChanged;
        _vm = DataContext as LearnViewModel;
        if (_vm is not null)
            _vm.PropertyChanged += OnViewModelPropertyChanged;
    }

    private void OnViewModelPropertyChanged(object? sender, PropertyChangedEventArgs e)
    {
        if (e.PropertyName == nameof(LearnViewModel.ShowLesson) && _vm?.ShowLesson == true)
            PrepareLessonAnimation();
    }

    /// <summary>Cartão de linguagem clicado (mesmo comportamento da página Exercícios).</summary>
    private void Language_OnClick(object sender, RoutedEventArgs e)
    {
        if (sender is FrameworkElement { DataContext: LearnLanguageCard card }
            && DataContext is LearnViewModel vm
            && vm.SelectLanguageCommand.CanExecute(card))
        {
            vm.SelectLanguageCommand.Execute(card);
        }
    }

    /// <summary>Prepara o fade-in escalonado: cada secção aparece quando entra no viewport.</summary>
    private void PrepareLessonAnimation()
    {
        Dispatcher.BeginInvoke(new Action(() =>
        {
            _blocks.Clear();
            _blocks.AddRange([WhyBlock, UseCaseBlock, ExamplesBlock, MistakesBlock, ChallengeBlock, KeyPointsBlock]);
            _animated.Clear();
            _activeSection = -1;

            if (SystemParameters.ClientAreaAnimation)
            {
                foreach (var block in _blocks.Where(b => b.Visibility == Visibility.Visible))
                    block.Opacity = 0;
            }

            AnimateVisibleBlocks();
            UpdateToc();
        }), DispatcherPriority.Loaded);
    }

    private void AnimateVisibleBlocks()
    {
        if (_blocks.Count == 0)
            return;

        foreach (var block in _blocks)
        {
            if (_animated.Contains(block) || block.Visibility != Visibility.Visible)
                continue;

            double y;
            try
            {
                y = block.TranslatePoint(new Point(0, 0), PageScroll).Y;
            }
            catch (InvalidOperationException)
            {
                continue; // ainda fora da árvore visual
            }

            if (y > PageScroll.ActualHeight - 60)
                continue;

            _animated.Add(block);
            block.BeginAnimation(OpacityProperty,
                new DoubleAnimation(0, 1, TimeSpan.FromMilliseconds(240))
                {
                    EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseOut }
                });
        }
    }

    /// <summary>Progresso de leitura + fade das secções que entram no viewport.</summary>
    private void PageScroll_OnScrollChanged(object sender, ScrollChangedEventArgs e)
    {
        if (ReadingProgress.RenderTransform is ScaleTransform scale)
        {
            double max = PageScroll.ScrollableHeight;
            scale.ScaleX = max <= 0 ? 0 : Math.Clamp(PageScroll.VerticalOffset / max, 0, 1);
        }

        AnimateVisibleBlocks();
        UpdateToc();
    }

    private void CopyCode_OnClick(object sender, RoutedEventArgs e)
    {
        if (sender is not FrameworkElement { DataContext: LearnSection section }
            || string.IsNullOrWhiteSpace(section.Code))
            return;

        try
        {
            Clipboard.SetText(section.Code);
        }
        catch
        {
            // o clipboard pode estar ocupado por outra app: falha em silêncio
            return;
        }

        if (sender is Button button && button.Content is TextBlock)
        {
            var label = (TextBlock)button.Content;
            label.Text = LocalizationService.T("FwCopied");

            _copyTimer?.Stop();
            _copyTimer = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(1400) };
            _copyTimer.Tick += (_, _) =>
            {
                label.Text = LocalizationService.T("FwCopy");
                _copyTimer?.Stop();
            };
            _copyTimer.Start();
        }
    }

    private void Top_OnClick(object sender, RoutedEventArgs e) => PageScroll.ScrollToTop();

    /// <summary>Índice da lição: leva a secção indicada no Tag ao topo do viewport.</summary>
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
        if (_vm?.ShowLesson != true)
            return;

        _tocButtons ??= SectionToc.Buttons(TocBar);
        var index = SectionToc.ActiveIndex(_tocButtons, PageScroll, this);
        if (index == _activeSection)
            return;

        _activeSection = index;
        SectionToc.Apply(_tocButtons, this, index);
    }
}
