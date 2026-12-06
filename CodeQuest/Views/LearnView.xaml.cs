using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Animation;
using System.Windows.Threading;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class LearnView : UserControl
{
    private LearnViewModel? _vm;
    private DispatcherTimer? _copyTimer;
    private readonly List<FrameworkElement> _blocks = [];
    private readonly HashSet<FrameworkElement> _animated = [];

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
    private void Language_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e)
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

            if (SystemParameters.ClientAreaAnimation)
            {
                foreach (var block in _blocks.Where(b => b.Visibility == Visibility.Visible))
                    block.Opacity = 0;
            }

            AnimateVisibleBlocks();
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
            label.Text = "copiado!";

            _copyTimer?.Stop();
            _copyTimer = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(1400) };
            _copyTimer.Tick += (_, _) =>
            {
                label.Text = "copiar";
                _copyTimer?.Stop();
            };
            _copyTimer.Start();
        }
    }

    private void Top_OnClick(object sender, RoutedEventArgs e) => PageScroll.ScrollToTop();

    /// <summary>Índice da lição: faz scroll até à secção indicada no Tag do botão.</summary>
    private void Toc_OnClick(object sender, RoutedEventArgs e)
    {
        if (sender is FrameworkElement { Tag: string targetName }
            && FindName(targetName) is FrameworkElement target)
        {
            target.BringIntoView();
        }
    }
}
