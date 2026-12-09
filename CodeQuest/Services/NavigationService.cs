using System.Windows;
using System.Windows.Controls;
using CodeQuest.Models;
using CodeQuest.ViewModels;
using CodeQuest.Views;
using Microsoft.Extensions.DependencyInjection;

namespace CodeQuest.Services;

public class NavigationService(IServiceProvider services, IProgressStore progressStore) : INavigationService
{
    private sealed record ParkedPage(AppPage Page, object? Parameter);

    private Frame? _frame;
    private object? _lastParameter;
    private readonly Dictionary<NavMode, ParkedPage> _parked = new();

    public event EventHandler? Navigated;
    public event EventHandler? ModeChanged;

    public AppPage CurrentPage { get; private set; } = AppPage.Home;

    public NavSlot ActiveSlot { get; private set; } = NavSlot.Home;

    public NavMode Mode { get; private set; }

    public void Initialize(Frame frame)
    {
        _frame = frame;
        // o modo sobrevive ao arranque: vem da mesma tabela de preferências do tema/idioma
        Mode = progressStore.GetNavMode();
        ModeChanged?.Invoke(this, EventArgs.Empty);
    }

    public void NavigateTo(AppPage page, object? parameter = null)
    {
        if (_frame is null)
            throw new InvalidOperationException("NavigationService.Initialize must be called first.");

        FrameworkElement view = page switch
        {
            AppPage.Home => services.GetRequiredService<HomeView>(),
            AppPage.Learn => services.GetRequiredService<LearnView>(),
            AppPage.Exercises => services.GetRequiredService<ExercisesView>(),
            AppPage.Quizzes => services.GetRequiredService<QuizzesView>(),
            AppPage.FrameworkHome => services.GetRequiredService<FrameworkHomeView>(),
            AppPage.FrameworkLearn => services.GetRequiredService<FrameworksView>(),
            AppPage.FrameworkExercises => services.GetRequiredService<FrameworkExercisesView>(),
            AppPage.FrameworkQuizzes => services.GetRequiredService<FrameworkQuizzesView>(),
            AppPage.Stats => services.GetRequiredService<StatsView>(),
            AppPage.Problem => services.GetRequiredService<ProblemView>(),
            AppPage.Theory => services.GetRequiredService<TheoryView>(),
            AppPage.Settings => services.GetRequiredService<SettingsView>(),
            _ => throw new ArgumentOutOfRangeException(nameof(page))
        };

        object viewModel = page switch
        {
            AppPage.Home => services.GetRequiredService<HomeViewModel>(),
            AppPage.Learn => services.GetRequiredService<LearnViewModel>(),
            AppPage.Exercises => CreateExercisesViewModel(parameter),
            AppPage.Quizzes => services.GetRequiredService<QuizzesViewModel>(),
            AppPage.FrameworkHome => services.GetRequiredService<FrameworkHomeViewModel>(),
            AppPage.FrameworkLearn => services.GetRequiredService<FrameworksViewModel>(),
            AppPage.FrameworkExercises => services.GetRequiredService<FrameworkExercisesViewModel>(),
            AppPage.FrameworkQuizzes => services.GetRequiredService<FrameworkQuizzesViewModel>(),
            AppPage.Stats => services.GetRequiredService<StatsViewModel>(),
            AppPage.Problem => CreateProblemViewModel(parameter),
            AppPage.Theory => CreateTheoryViewModel(parameter),
            AppPage.Settings => services.GetRequiredService<SettingsViewModel>(),
            _ => throw new ArgumentOutOfRangeException(nameof(page))
        };

        view.DataContext = viewModel;
        _frame.Content = view;
        CurrentPage = page;
        _lastParameter = parameter;
        ActiveSlot = SlotFor(page);
        Navigated?.Invoke(this, EventArgs.Empty);
    }

    public void NavigateToSlot(NavSlot slot) => NavigateTo(PageForSlot(slot, Mode));

    public void SetMode(NavMode mode)
    {
        if (mode == Mode)
            return;

        // guarda onde o jogador estava, para poder voltar exatamente ao mesmo sitio
        _parked[Mode] = new ParkedPage(CurrentPage, _lastParameter);
        Mode = mode;
        progressStore.SaveNavMode(mode);
        ModeChanged?.Invoke(this, EventArgs.Empty);

        if (_parked.TryGetValue(mode, out var parked) && IsDetail(parked.Page))
        {
            NavigateTo(parked.Page, parked.Parameter);
            return;
        }

        // a meio de um problema ou de um quiz nao se muda de mundo: abre-se a home do novo
        bool wasDetail = IsDetail(CurrentPage);
        NavigateTo(wasDetail ? PageForSlot(NavSlot.Home, mode) : PageForSlot(ActiveSlot, mode));
    }

    /// <summary>Problem and quiz pages are work surfaces, not list pages.</summary>
    private static bool IsDetail(AppPage page) => page is AppPage.Problem or AppPage.Theory;

    private static NavSlot SlotFor(AppPage page) => page switch
    {
        AppPage.Home or AppPage.FrameworkHome => NavSlot.Home,
        AppPage.Learn or AppPage.FrameworkLearn => NavSlot.Learn,
        AppPage.Exercises or AppPage.FrameworkExercises or AppPage.Problem => NavSlot.Exercises,
        AppPage.Quizzes or AppPage.FrameworkQuizzes or AppPage.Theory => NavSlot.Quizzes,
        AppPage.Settings => NavSlot.Settings,
        _ => NavSlot.Stats
    };

    private static AppPage PageForSlot(NavSlot slot, NavMode mode) => (slot, mode) switch
    {
        (NavSlot.Home, NavMode.Languages) => AppPage.Home,
        (NavSlot.Learn, NavMode.Languages) => AppPage.Learn,
        (NavSlot.Exercises, NavMode.Languages) => AppPage.Exercises,
        (NavSlot.Quizzes, NavMode.Languages) => AppPage.Quizzes,
        (NavSlot.Home, NavMode.Frameworks) => AppPage.FrameworkHome,
        (NavSlot.Learn, NavMode.Frameworks) => AppPage.FrameworkLearn,
        (NavSlot.Exercises, NavMode.Frameworks) => AppPage.FrameworkExercises,
        (NavSlot.Quizzes, NavMode.Frameworks) => AppPage.FrameworkQuizzes,
        (NavSlot.Settings, _) => AppPage.Settings,
        _ => AppPage.Stats
    };

    private ProblemViewModel CreateProblemViewModel(object? parameter)
    {
        var vm = services.GetRequiredService<ProblemViewModel>();
        switch (parameter)
        {
            case ProblemNavParam p:
                vm.Load(p.Language, p.Problem);
                break;
            case SqlProblemNavParam sql:
                vm.LoadSql(sql.Problem);
                break;
        }
        return vm;
    }

    private ExercisesViewModel CreateExercisesViewModel(object? parameter)
    {
        var vm = services.GetRequiredService<ExercisesViewModel>();
        if (parameter is ExercisesNavParam e)
            vm.OpenLanguage(e.Language);
        return vm;
    }

    private TheoryViewModel CreateTheoryViewModel(object? parameter)
    {
        var vm = services.GetRequiredService<TheoryViewModel>();
        switch (parameter)
        {
            case TheoryNavParam p:
                vm.Load(p.Language, p.LevelId, p.LevelTitle, p.CompletionBonus, p.Questions);
                break;
            case FrameworkTheoryNavParam f:
                vm.LoadTrack(f.FrameworkId, f.LevelId, f.Title, f.CompletionBonus, f.Questions, AppPage.FrameworkQuizzes);
                break;
        }
        return vm;
    }
}
