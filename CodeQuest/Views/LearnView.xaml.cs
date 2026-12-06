using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Media;
using System.Windows.Media.Animation;
using System.Windows.Threading;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class LearnView : UserControl
{
    private LearnViewModel? _vm;
    private DispatcherTimer? _copyTimer;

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
            AnimateLesson();
    }

    /// <summary>Fade-in escalonado das secções quando a lição abre.</summary>
    private void AnimateLesson()
    {
        if (!SystemParameters.ClientAreaAnimation)
            return;

        FrameworkElement[] blocks = [WhyBlock, UseCaseBlock, ExamplesBlock, MistakesBlock, ChallengeBlock, KeyPointsBlock];
        for (int i = 0; i < blocks.Length; i++)
        {
            blocks[i].BeginAnimation(OpacityProperty,
                new DoubleAnimation(0, 1, TimeSpan.FromMilliseconds(240))
                {
                    BeginTime = TimeSpan.FromMilliseconds(i * 60),
                    EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseOut }
                });
        }
    }

    /// <summary>Barra de progresso de leitura: fração do scroll já percorrida.</summary>
    private void PageScroll_OnScrollChanged(object sender, ScrollChangedEventArgs e)
    {
        if (ReadingProgress.RenderTransform is not ScaleTransform scale)
            return;

        double max = PageScroll.ScrollableHeight;
        scale.ScaleX = max <= 0 ? 0 : Math.Clamp(PageScroll.VerticalOffset / max, 0, 1);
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
