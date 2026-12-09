using System.ComponentModel;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Media;
using System.Windows.Media.Animation;
using System.Windows.Shapes;
using System.Windows.Threading;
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
        Editor.EditorLanguage = vm.EditorLanguageName;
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

        // celebração sem popup: partículas no painel da consola
        if (e.PropertyName == nameof(ProblemViewModel.SuccessVisible) && DataContext is ProblemViewModel successVm && successVm.SuccessVisible)
            Dispatcher.BeginInvoke(new Action(SpawnConsoleConfetti), DispatcherPriority.Loaded);
    }

    /// <summary>Short particle burst confined to the console panel (never over the WebView2).</summary>
    private void SpawnConsoleConfetti()
    {
        if (!SystemParameters.ClientAreaAnimation ||
            ConsoleConfetti.ActualWidth < 10 || ConsoleConfetti.ActualHeight < 10)
            return;

        Brush[] brushes =
        [
            (Brush)FindResource("AccentBrush"),
            (Brush)FindResource("PassBrush"),
            (Brush)FindResource("TextBrush"),
        ];

        var random = new Random();
        double width = ConsoleConfetti.ActualWidth;
        double height = ConsoleConfetti.ActualHeight;

        for (int i = 0; i < 22; i++)
        {
            double size = random.Next(3, 7);
            var particle = new Rectangle
            {
                Width = size,
                Height = size * random.Next(1, 3),
                RadiusX = 1,
                RadiusY = 1,
                Fill = brushes[random.Next(brushes.Length)],
                RenderTransformOrigin = new Point(0.5, 0.5),
            };

            var rotate = new RotateTransform();
            var move = new TranslateTransform(random.NextDouble() * width, -4);
            particle.RenderTransform = new TransformGroup { Children = { rotate, move } };
            ConsoleConfetti.Children.Add(particle);

            double dx = (random.NextDouble() - 0.5) * 90;
            double seconds = 0.9 + random.NextDouble() * 0.6;

            move.BeginAnimation(TranslateTransform.XProperty,
                new DoubleAnimation(move.X, move.X + dx, TimeSpan.FromSeconds(seconds)));
            var fall = new DoubleAnimation(-4, height + 8, TimeSpan.FromSeconds(seconds))
            {
                EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseIn }
            };
            fall.Completed += (_, _) => ConsoleConfetti.Children.Remove(particle);
            move.BeginAnimation(TranslateTransform.YProperty, fall);
            rotate.BeginAnimation(RotateTransform.AngleProperty,
                new DoubleAnimation(0, random.Next(-360, 360), TimeSpan.FromSeconds(seconds)));
            particle.BeginAnimation(OpacityProperty,
                new DoubleAnimation(1, 0, TimeSpan.FromSeconds(seconds * 0.4))
                {
                    BeginTime = TimeSpan.FromSeconds(seconds * 0.6)
                });
        }
    }

    private void PushToEditor(string code)
    {
        _syncingFromViewModel = true;
        Editor.Text = code;
        _syncingFromViewModel = false;
    }
}
