using System.ComponentModel;
using System.Runtime.InteropServices;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Interop;
using System.Windows.Media;
using System.Windows.Media.Animation;
using CodeQuest.Localization;
using CodeQuest.Services;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class MainWindow : Window
{
    private readonly INavigationService _navigation;
    private readonly MainViewModel _viewModel;

    public MainWindow(INavigationService navigation, MainViewModel viewModel)
    {
        InitializeComponent();
        _navigation = navigation;
        _viewModel = viewModel;
        DataContext = viewModel;

        // O shell é recriado a cada troca de tema, por isso os handlers saem com a janela
        // (o serviço de navegação é singleton e acumularia subscritores).
        EventHandler onNavigated = (_, _) =>
        {
            UpdateActiveNav(_navigation.ActiveSlot);
            AnimatePageTransition();
        };
        PropertyChangedEventHandler onViewModelChanged = (_, e) =>
        {
            if (e.PropertyName is nameof(MainViewModel.XpIntoLevel) or nameof(MainViewModel.XpSpan))
                AnimateXpBar();
        };

        _navigation.Navigated += onNavigated;
        _viewModel.PropertyChanged += onViewModelChanged;
        Closed += (_, _) =>
        {
            _navigation.Navigated -= onNavigated;
            _viewModel.PropertyChanged -= onViewModelChanged;
        };

        Loaded += (_, _) =>
        {
            _navigation.Initialize(MainFrame);
            // o modo ja foi lido do progresso: abrir a home desse modo, nao sempre a das linguagens
            _navigation.NavigateToSlot(NavSlot.Home);
            AnimateXpBar();
        };
    }

    /// <summary>Chrome do SO a condizer com o tema, cantos Win11 e Mica quando disponivel.</summary>
    protected override void OnSourceInitialized(EventArgs e)
    {
        base.OnSourceInitialized(e);
        var handle = new WindowInteropHelper(this).Handle;
        int dark = ThemeService.Current.Light ? 0 : 1;
        // 20 on Windows 10 2004+, 19 on older builds
        if (DwmSetWindowAttribute(handle, 20, ref dark, sizeof(int)) != 0)
            DwmSetWindowAttribute(handle, 19, ref dark, sizeof(int));

        // canto arredondado (Win11); ignorado em versoes antigas
        int round = 2;
        DwmSetWindowAttribute(handle, 33, ref round, sizeof(int));

        // Mica: DWMWA_SYSTEMBACKDROP_TYPE = 2 (Win11 22H2+); fallback ao efeito antigo
        int mica = 2;
        bool hasMica = DwmSetWindowAttribute(handle, 38, ref mica, sizeof(int)) == 0;
        if (!hasMica)
        {
            int legacyMica = 1;
            hasMica = DwmSetWindowAttribute(handle, 1029, ref legacyMica, sizeof(int)) == 0;
        }

        // No tema claro o DWM insiste numa barra escura mesmo com dark=0; o chrome
        // próprio pinta-a com o fundo do tema para não ficar uma faixa preta.
        if (!hasMica || ThemeService.Current.Light)
            TitleBar.Background = (Brush)FindResource("BgBrush");
    }

    [DllImport("dwmapi.dll")]
    private static extern int DwmSetWindowAttribute(IntPtr hwnd, int attribute, ref int value, int size);

    private void CaptionMinimize_OnClick(object sender, RoutedEventArgs e) => WindowState = WindowState.Minimized;

    private void CaptionMaximize_OnClick(object sender, RoutedEventArgs e) =>
        WindowState = WindowState == WindowState.Maximized ? WindowState.Normal : WindowState.Maximized;

    private void CaptionClose_OnClick(object sender, RoutedEventArgs e) => Close();

    /// <summary>XP bar cresce até à fração do nível em vez de saltar.</summary>
    private void AnimateXpBar()
    {
        if (XpFill.RenderTransform is not ScaleTransform scale)
            return;

        double target = _viewModel.XpSpan <= 0
            ? 0
            : Math.Clamp((double)_viewModel.XpIntoLevel / _viewModel.XpSpan, 0, 1);
        scale.BeginAnimation(ScaleTransform.ScaleXProperty,
            new DoubleAnimation(target, TimeSpan.FromMilliseconds(450))
            {
                EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseOut }
            });
    }

    /// <summary>Short fade + slide whenever a new page is shown.</summary>
    private void AnimatePageTransition()
    {
        var fade = new DoubleAnimation(0, 1, TimeSpan.FromMilliseconds(180));
        var slide = new DoubleAnimation(10, 0, TimeSpan.FromMilliseconds(220))
        {
            EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseOut }
        };

        MainFrame.BeginAnimation(OpacityProperty, fade);
        if (MainFrame.RenderTransform is TranslateTransform transform)
            transform.BeginAnimation(TranslateTransform.YProperty, slide);
    }

    /// <summary>Highlights the sidebar entry that matches the page on screen.</summary>
    private void UpdateActiveNav(NavSlot slot)
    {
        var normal = (Style)FindResource("NavItem");
        var active = (Style)FindResource("NavItemActive");

        NavHome.Style = slot == NavSlot.Home ? active : normal;
        NavLearn.Style = slot == NavSlot.Learn ? active : normal;
        NavExercises.Style = slot == NavSlot.Exercises ? active : normal;
        NavQuizzes.Style = slot == NavSlot.Quizzes ? active : normal;
        NavStats.Style = slot == NavSlot.Stats ? active : normal;
        NavSettings.Style = slot == NavSlot.Settings ? active : normal;

        MoveNavIndicator(slot switch
        {
            NavSlot.Home => NavHome,
            NavSlot.Learn => NavLearn,
            NavSlot.Exercises => NavExercises,
            NavSlot.Quizzes => NavQuizzes,
            NavSlot.Settings => NavSettings,
            _ => NavStats
        });
    }

    /// <summary>Slides the accent bar to the active nav item instead of hard-switching it.</summary>
    private void MoveNavIndicator(Button? target)
    {
        if (target is null)
        {
            NavIndicator.Visibility = Visibility.Collapsed;
            return;
        }

        NavIndicator.Visibility = Visibility.Visible;
        NavIndicator.Height = Math.Max(target.ActualHeight - 8, 20);
        var y = target.TranslatePoint(new Point(0, 0), NavHost).Y + 4;
        if (NavIndicator.RenderTransform is TranslateTransform slide)
        {
            slide.BeginAnimation(TranslateTransform.YProperty,
                new DoubleAnimation(y, TimeSpan.FromMilliseconds(200))
                {
                    EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseOut }
                });
        }
    }

    private void HeaderLogo_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e) =>
        _navigation.NavigateToSlot(NavSlot.Home);

    // ===================== Command palette (Ctrl+K) =====================

    private sealed record PaletteCommand(string Label, NavSlot Slot);

    /// <summary>Os comandos abrem a entrada do modo ativo - nao uma pagina fixa.</summary>
    private static readonly (string Key, NavSlot Slot)[] PaletteEntries =
    [
        ("ShellNavHome", NavSlot.Home),
        ("ShellNavLearn", NavSlot.Learn),
        ("ShellNavExercises", NavSlot.Exercises),
        ("ShellNavQuizzes", NavSlot.Quizzes),
        ("ShellNavStats", NavSlot.Stats),
    ];

    private bool IsPaletteOpen => PaletteOverlay.Visibility == Visibility.Visible;

    private void Window_OnPreviewKeyDown(object sender, KeyEventArgs e)
    {
        // Alt+1..5: navegação sem rato; Alt+M troca Linguagens/Frameworks
        if (Keyboard.Modifiers == ModifierKeys.Alt)
        {
            var key = e.Key == Key.System ? e.SystemKey : e.Key;
            if (key == Key.M)
            {
                _viewModel.ToggleModeCommand.Execute(null);
                e.Handled = true;
                return;
            }

            NavSlot? slot = key switch
            {
                Key.D1 or Key.NumPad1 => NavSlot.Home,
                Key.D2 or Key.NumPad2 => NavSlot.Learn,
                Key.D3 or Key.NumPad3 => NavSlot.Exercises,
                Key.D4 or Key.NumPad4 => NavSlot.Quizzes,
                Key.D5 or Key.NumPad5 => NavSlot.Stats,
                _ => null
            };

            if (slot is not null)
            {
                _navigation.NavigateToSlot(slot.Value);
                e.Handled = true;
                return;
            }
        }

        if (e.Key == Key.K && Keyboard.Modifiers == ModifierKeys.Control)
        {
            TogglePalette();
            e.Handled = true;
            return;
        }

        if (!IsPaletteOpen)
            return;

        switch (e.Key)
        {
            case Key.Escape:
                ClosePalette();
                e.Handled = true;
                break;
            case Key.Enter:
                RunSelectedPaletteCommand();
                e.Handled = true;
                break;
            case Key.Down:
                MovePaletteSelection(1);
                e.Handled = true;
                break;
            case Key.Up:
                MovePaletteSelection(-1);
                e.Handled = true;
                break;
        }
    }

    private void TogglePalette()
    {
        if (IsPaletteOpen)
        {
            ClosePalette();
            return;
        }

        PaletteOverlay.Visibility = Visibility.Visible;
        PaletteInput.Text = "";
        RefreshPalette("");
        PaletteInput.Focus();
    }

    private void ClosePalette() => PaletteOverlay.Visibility = Visibility.Collapsed;

    private void RefreshPalette(string query)
    {
        if (PaletteList is null)
            return;

        var items = PaletteEntries
            .Select(e => new PaletteCommand(LocalizationService.T(e.Key), e.Slot))
            .Where(c => c.Label.Contains(query.Trim(), StringComparison.OrdinalIgnoreCase))
            .ToList();
        PaletteList.ItemsSource = items;
        PaletteList.SelectedIndex = items.Count > 0 ? 0 : -1;
    }

    private void MovePaletteSelection(int delta)
    {
        if (PaletteList.Items.Count == 0)
            return;
        PaletteList.SelectedIndex = Math.Clamp(PaletteList.SelectedIndex + delta, 0, PaletteList.Items.Count - 1);
        PaletteList.ScrollIntoView(PaletteList.SelectedItem);
    }

    private void RunSelectedPaletteCommand()
    {
        if (PaletteList.SelectedItem is not PaletteCommand command)
            return;
        ClosePalette();
        _navigation.NavigateToSlot(command.Slot);
    }

    private void PaletteInput_OnTextChanged(object sender, TextChangedEventArgs e) => RefreshPalette(PaletteInput.Text);

    private void PaletteList_OnMouseDoubleClick(object sender, MouseButtonEventArgs e) => RunSelectedPaletteCommand();

    private void PaletteOverlay_OnMouseDown(object sender, MouseButtonEventArgs e) => ClosePalette();

    private void PaletteCard_OnMouseDown(object sender, MouseButtonEventArgs e) => e.Handled = true;

    private void PaletteChip_OnClick(object sender, RoutedEventArgs e) => TogglePalette();
}
