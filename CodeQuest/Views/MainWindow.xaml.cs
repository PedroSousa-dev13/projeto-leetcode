using System.Windows;
using System.Windows.Input;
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

        Loaded += (_, _) =>
        {
            _navigation.Initialize(MainFrame);
            _navigation.NavigateTo(AppPage.Home);
        };
    }

    private void HeaderLogo_OnMouseLeftButtonUp(object sender, MouseButtonEventArgs e) =>
        _navigation.NavigateTo(AppPage.Home);
}