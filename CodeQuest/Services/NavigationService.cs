using System.Windows;
using System.Windows.Controls;
using CodeQuest.Models;
using CodeQuest.ViewModels;
using CodeQuest.Views;
using Microsoft.Extensions.DependencyInjection;

namespace CodeQuest.Services;

public class NavigationService(IServiceProvider services) : INavigationService
{
    private Frame? _frame;

    public event EventHandler? Navigated;

    public AppPage CurrentPage { get; private set; } = AppPage.Home;

    public void Initialize(Frame frame) => _frame = frame;

    public void NavigateTo(AppPage page, object? parameter = null)
    {
        if (_frame is null)
            throw new InvalidOperationException("NavigationService.Initialize must be called first.");

        FrameworkElement view = page switch
        {
            AppPage.Home => services.GetRequiredService<HomeView>(),
            AppPage.Learn => services.GetRequiredService<LearnView>(),
            AppPage.Exercises => services.GetRequiredService<ExercisesView>(),
            AppPage.Stats => services.GetRequiredService<StatsView>(),
            AppPage.Quizzes => services.GetRequiredService<QuizzesView>(),
            AppPage.Problem => services.GetRequiredService<ProblemView>(),
            AppPage.Theory => services.GetRequiredService<TheoryView>(),
            _ => throw new ArgumentOutOfRangeException(nameof(page))
        };

        object viewModel = page switch
        {
            AppPage.Home => services.GetRequiredService<HomeViewModel>(),
            AppPage.Learn => services.GetRequiredService<LearnViewModel>(),
            AppPage.Exercises => services.GetRequiredService<ExercisesViewModel>(),
            AppPage.Stats => services.GetRequiredService<StatsViewModel>(),
            AppPage.Quizzes => services.GetRequiredService<QuizzesViewModel>(),
            AppPage.Problem => CreateProblemViewModel(parameter),
            AppPage.Theory => CreateTheoryViewModel(parameter),
            _ => throw new ArgumentOutOfRangeException(nameof(page))
        };

        view.DataContext = viewModel;
        _frame.Content = view;
        CurrentPage = page;
        Navigated?.Invoke(this, EventArgs.Empty);
    }

    private ProblemViewModel CreateProblemViewModel(object? parameter)
    {
        var vm = services.GetRequiredService<ProblemViewModel>();
        if (parameter is ProblemNavParam p)
            vm.Load(p.Language, p.Problem);
        return vm;
    }

    private TheoryViewModel CreateTheoryViewModel(object? parameter)
    {
        var vm = services.GetRequiredService<TheoryViewModel>();
        if (parameter is TheoryNavParam p)
            vm.Load(p.Language, p.LevelId, p.LevelTitle, p.CompletionBonus, p.Questions);
        return vm;
    }
}
