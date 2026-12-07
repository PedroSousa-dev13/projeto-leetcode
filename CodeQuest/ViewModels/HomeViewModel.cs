using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

/// <summary>The most recent quiz attempt, shown at the top of the Home page.</summary>
public record LastQuizCard(
    string LanguageName,
    string AccentColor,
    string Icon,
    string Title,
    string Detail,
    string ActionLabel,
    TheoryNavParam Parameter);

/// <summary>What to do next, derived from progress.</summary>
public record NextStepCard(
    string Icon,
    string Title,
    string Detail,
    string ActionLabel,
    TheoryNavParam? Theory,
    ProblemNavParam? Problem);

/// <summary>Resumo de uma linguagem na Home, tingido pela cor dela.</summary>
public record HomeLanguageCard(
    string Name,
    string AccentColor,
    string Icon,
    int SolvedCount,
    int TotalProblems)
{
    public string ProgressText => $"{SolvedCount}/{TotalProblems}";
}

public partial class HomeViewModel : ObservableObject
{
    private readonly INavigationService _navigation;

    [ObservableProperty] private LastQuizCard? _lastQuiz;
    [ObservableProperty] private bool _hasLastQuiz;
    [ObservableProperty] private string _streakText = "";
    [ObservableProperty] private NextStepCard? _nextStep;
    [ObservableProperty] private Achievement? _featuredAchievement;
    [ObservableProperty] private bool _activeToday;

    public IReadOnlyList<HomeLanguageCard> Languages { get; }

    /// <summary>Nível e XP do cabeçalho (ver <see cref="PlayerXp"/>).</summary>
    public PlayerXp Player { get; }

    public int CurrentStreak { get; }

    public bool HasNextStep => NextStep is not null;
    public bool HasFeaturedAchievement => FeaturedAchievement is not null;

    public HomeViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress)
    {
        _navigation = navigation;

        var snapshot = progress.Get();
        var allCatalogs = catalog.GetAll();

        Player = PlayerXp.From(snapshot);
        CurrentStreak = snapshot.CurrentStreak;
        ActiveToday = snapshot.LastActivityDate == DateOnly.FromDateTime(DateTime.Today);

        Languages = allCatalogs.Select(content =>
        {
            var problems = content.Levels.SelectMany(l => l.Problems).ToList();
            var solved = problems.Count(p => snapshot.SolvedProblemIds.Contains(p.Id));
            return new HomeLanguageCard(
                content.Language.DisplayName(),
                content.Language.AccentColor(),
                LanguageTab.IconFor(content.Language),
                solved,
                problems.Count);
        }).ToList();

        StreakText = snapshot.CurrentStreak <= 0
            ? "Sem streak ainda - resolve algo hoje"
            : $"{snapshot.CurrentStreak} dia{(snapshot.CurrentStreak == 1 ? "" : "s")} seguido{(snapshot.CurrentStreak == 1 ? "" : "s")}";

        // a conquista mais próxima de ser desbloqueada (ou a última, se já foram todas)
        var achievements = AchievementCatalog.Evaluate(snapshot, allCatalogs);
        FeaturedAchievement =
            achievements.Where(a => !a.Earned)
                .OrderByDescending(a => a.Target == 0 ? 0 : (double)a.Progress / a.Target)
                .FirstOrDefault()
            ?? achievements.LastOrDefault();

        NextStep = FindNextStep(allCatalogs, snapshot);

        // the most recent quiz attempt: resume it or summarise it
        var last = progress.GetLastQuizSession();
        if (last is null)
            return;

        var content = allCatalogs.FirstOrDefault(c => c.Language == last.Language);
        var level = content?.Levels.FirstOrDefault(l => l.Id == last.LevelId);
        if (content is null || level is null)
            return;

        var total = level.TheoryQuestions.Count;
        var detail = last.Finished
            ? $"{last.CorrectCount}/{total} certas · {(last.Passed ? "módulo passado" : "ainda não passado")}"
            : $"Pergunta {Math.Min(last.CurrentIndex + 1, total)} de {total} · {last.CorrectCount} certas até agora";
        LastQuiz = new LastQuizCard(
            content.Language.DisplayName(),
            content.Language.AccentColor(),
            LanguageTab.IconFor(content.Language),
            $"Nível {level.Id} · {level.Title}",
            detail,
            last.Finished ? "Tentar de novo →" : "Continuar →",
            new TheoryNavParam(content.Language, level.Id, $"Nível {level.Id}: {level.Title}",
                level.XpReward, level.TheoryQuestions));
        HasLastQuiz = true;
    }

    /// <summary>First unlocked level with something left to do: an unsolved problem, then its quiz.</summary>
    private static NextStepCard? FindNextStep(IReadOnlyList<LanguageCatalog> catalogs, UserProgress snapshot)
    {
        foreach (var content in catalogs)
        {
            foreach (var level in ProgressOverview.BuildLevels(content, snapshot))
            {
                if (!level.Unlocked)
                    continue;

                var problem = level.Problems.FirstOrDefault(p => !p.Solved);
                if (problem is not null)
                {
                    return new NextStepCard(
                        "▚",
                        $"{content.Language.DisplayName()} · Nível {level.Id} · {level.Title}",
                        $"Resolve: {problem.Problem.Title}",
                        "Abrir exercício →",
                        null,
                        new ProblemNavParam(content.Language, problem.Problem));
                }

                if (!level.ModulePassed)
                {
                    return new NextStepCard(
                        "🧠",
                        $"{content.Language.DisplayName()} · Nível {level.Id} · {level.Title}",
                        "Falta passar o quiz do módulo (80%).",
                        "Abrir quiz →",
                        new TheoryNavParam(content.Language, level.Id, $"Nível {level.Id}: {level.Title}",
                            level.XpReward, level.TheoryQuestions),
                        null);
                }
            }
        }

        return null;
    }

    [RelayCommand]
    private void ResumeQuiz()
    {
        if (LastQuiz is not null)
            _navigation.NavigateTo(AppPage.Theory, LastQuiz.Parameter);
    }

    [RelayCommand]
    private void OpenNextStep()
    {
        if (NextStep is null)
            return;
        if (NextStep.Theory is not null)
            _navigation.NavigateTo(AppPage.Theory, NextStep.Theory);
        else if (NextStep.Problem is not null)
            _navigation.NavigateTo(AppPage.Problem, NextStep.Problem);
    }

    [RelayCommand]
    private void OpenQuizzes() => _navigation.NavigateTo(AppPage.Quizzes);

    [RelayCommand]
    private void OpenLanguage(HomeLanguageCard card) => _navigation.NavigateTo(AppPage.Exercises);
}
