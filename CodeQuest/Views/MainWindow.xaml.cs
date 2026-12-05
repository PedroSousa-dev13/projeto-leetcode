using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Animation;
using CodeQuest.Services;
using CodeQuest.ViewModels;

namespace CodeQuest.Views;

public partial class MainWindow : Window
{
    private readonly INavigationService _navigation;

    public MainWindow(INavigationService navigation, MainViewModel viewModel)
    {
        InitializeComponent();
        _navigation = navigation;
        DataContext = viewModel;

        _navigation.Navigated += (_, _) =>
        {
            UpdateActiveNav(_navigation.CurrentPage);
            AnimatePageTransition();
        };

        Loaded += (_, _) =>
        {
            _navigation.Initialize(MainFrame);
            _navigation.NavigateTo(AppPage.Home);
        };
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
    private void UpdateActiveNav(AppPage page)
    {
        var normal = (Style)FindResource("NavItem");
        var active = (Style)FindResource("NavItemActive");

        NavHome.Style = page == AppPage.Home ? active : normal;
        NavExercises.Style = page is AppPage.Exercises or AppPage.Problem ? active : normal;
        NavQuizzes.Style = page is AppPage.Quizzes or AppPage.Theory ? active : normal;
    }

    private void HeaderLogo_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e) =>
        _navigation.NavigateTo(AppPage.Home);
}
