using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Animation;
using System.Windows.Shapes;
using CodeQuest.Localization;
using CodeQuest.Services;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class TheoryView : UserControl
{
    private TheoryViewModel? _vm;
    private TranslateTransform? _slide;
    private int _lastIndex = -1;
    private int _direction = 1;

    public TheoryView()
    {
        InitializeComponent();
        DataContextChanged += (_, _) => BindViewModel();
        UpdateSoundToggle();
    }

    private void SoundToggle_OnClick(object sender, RoutedEventArgs e)
    {
        SoundService.ToggleMute();
        UpdateSoundToggle();
    }

    private void UpdateSoundToggle() =>
        SoundToggle.Content = (SoundService.IsMuted ? "🔇 " : "🔊 ") + LocalizationService.T("TheorySound");

    private void BindViewModel()
    {
        if (_vm is not null)
            _vm.PropertyChanged -= OnViewModelPropertyChanged;
        _vm = DataContext as TheoryViewModel;
        _lastIndex = -1;
        if (_vm is not null)
            _vm.PropertyChanged += OnViewModelPropertyChanged;
    }

    private void OnViewModelPropertyChanged(object? sender, PropertyChangedEventArgs e)
    {
        if (e.PropertyName == nameof(TheoryViewModel.CurrentIndex))
            AnimateQuestion();

        // WasCorrect é definido depois de FeedbackVisible: aqui ambos já estão atualizados
        if (e.PropertyName == nameof(TheoryViewModel.WasCorrect) && _vm is { WasCorrect: true, FeedbackVisible: true })
        {
            SpawnConfetti();
            SoundService.PlayCorrect();
        }
    }

    /// <summary>Slide + fade with direction, 240ms, when the next question replaces the current one.</summary>
    private void AnimateQuestion()
    {
        if (_vm is null)
            return;

        int direction = _vm.CurrentIndex >= _lastIndex ? 1 : -1;
        _lastIndex = _vm.CurrentIndex;
        _direction = direction;

        _slide ??= new TranslateTransform();
        QuestionCard.RenderTransform = _slide;

        var easing = new QuadraticEase { EasingMode = EasingMode.EaseOut };
        _slide.BeginAnimation(TranslateTransform.XProperty,
            new DoubleAnimation(20 * direction, 0, TimeSpan.FromMilliseconds(240)) { EasingFunction = easing });
        QuestionCard.BeginAnimation(OpacityProperty,
            new DoubleAnimation(0, 1, TimeSpan.FromMilliseconds(240)));
    }

    /// <summary>Fade + slide out (160ms) before the question is actually replaced.</summary>
    private void AnimateQuestionOut(Action after)
    {
        _slide ??= new TranslateTransform();
        QuestionCard.RenderTransform = _slide;

        _slide.BeginAnimation(TranslateTransform.XProperty,
            new DoubleAnimation(0, -20 * _direction, TimeSpan.FromMilliseconds(160))
            {
                EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseIn }
            });
        var fade = new DoubleAnimation(1, 0, TimeSpan.FromMilliseconds(160));
        fade.Completed += (_, _) => after();
        QuestionCard.BeginAnimation(OpacityProperty, fade);
    }

    private void Next_OnClick(object sender, RoutedEventArgs e)
    {
        if (DataContext is TheoryViewModel vm && (vm.FeedbackVisible || vm.BlockSummaryVisible))
            AnimateQuestionOut(() => vm.NextCommand.Execute(null));
    }

    private void TheoryView_OnPreviewKeyDown(object sender, KeyEventArgs e)
    {
        if (DataContext is not TheoryViewModel vm)
            return;

        // Enter avança depois de respondido (ou depois do micro-resumo do bloco).
        if (e.Key == Key.Enter && (vm.FeedbackVisible || vm.BlockSummaryVisible))
        {
            AnimateQuestionOut(() => vm.NextCommand.Execute(null));
            e.Handled = true;
            return;
        }

        // 1-4 respondem sem largar o teclado.
        var digit = (int)e.Key - (int)Key.D1;
        if (digit is < 0 or > 3 || vm.FeedbackVisible || vm.BlockSummaryVisible)
            return;

        var choices = vm.Current?.Choices;
        if (choices is null || digit >= choices.Count)
            return;

        vm.SelectChoiceCommand.Execute(choices[digit]);
        e.Handled = true;
    }

    /// <summary>Enter confirma a resposta escolhida com o teclado (setas escolhem).</summary>
    private void AnswerList_OnPreviewKeyDown(object sender, KeyEventArgs e)
    {
        if (e.Key == Key.Enter && DataContext is TheoryViewModel vm && vm.CheckCommand.CanExecute(null))
        {
            vm.CheckCommand.Execute(null);
            e.Handled = true;
        }
    }

    private static readonly Brush[] ConfettiBrushes =
    [
        new SolidColorBrush(Color.FromRgb(0xE3, 0xA8, 0x57)), // latão
        new SolidColorBrush(Color.FromRgb(0xF0, 0xBC, 0x74)), // latão claro
        new SolidColorBrush(Color.FromRgb(0x5A, 0xD1, 0xA0)), // verde de acerto
        new SolidColorBrush(Color.FromRgb(0xE8, 0xE6, 0xE1)), // texto
        new SolidColorBrush(Color.FromRgb(0xC9, 0x7B, 0x3F)), // cobre
    ];

    /// <summary>A short burst of falling particles when the answer is right.</summary>
    private void SpawnConfetti()
    {
        if (!SystemParameters.ClientAreaAnimation ||
            ConfettiLayer.ActualWidth < 10 || ConfettiLayer.ActualHeight < 10)
            return;

        var random = new Random();
        double width = ConfettiLayer.ActualWidth;
        double height = ConfettiLayer.ActualHeight;
        double originX = width / 2;
        double originY = height * 0.32;

        for (int i = 0; i < 30; i++)
        {
            double w = random.Next(4, 9);
            var particle = new Rectangle
            {
                Width = w,
                Height = w * random.Next(1, 3),
                RadiusX = 1,
                RadiusY = 1,
                Fill = ConfettiBrushes[random.Next(ConfettiBrushes.Length)],
                RenderTransformOrigin = new Point(0.5, 0.5),
                Opacity = 0.95,
            };

            var rotate = new RotateTransform();
            var move = new TranslateTransform(originX, originY);
            particle.RenderTransform = new TransformGroup { Children = { rotate, move } };
            ConfettiLayer.Children.Add(particle);

            double dx = (random.NextDouble() - 0.5) * width * 0.85;
            double dy = height * (0.45 + random.NextDouble() * 0.5);
            double seconds = 0.9 + random.NextDouble() * 0.8;

            move.BeginAnimation(TranslateTransform.XProperty,
                new DoubleAnimation(originX, originX + dx, TimeSpan.FromSeconds(seconds)));
            var fall = new DoubleAnimation(originY, originY + dy, TimeSpan.FromSeconds(seconds))
            {
                EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseIn }
            };
            fall.Completed += (_, _) => ConfettiLayer.Children.Remove(particle);
            move.BeginAnimation(TranslateTransform.YProperty, fall);
            rotate.BeginAnimation(RotateTransform.AngleProperty,
                new DoubleAnimation(0, random.Next(-540, 540), TimeSpan.FromSeconds(seconds)));
            particle.BeginAnimation(OpacityProperty,
                new DoubleAnimation(0.95, 0, TimeSpan.FromSeconds(seconds * 0.45))
                {
                    BeginTime = TimeSpan.FromSeconds(seconds * 0.55)
                });
        }
    }
}
