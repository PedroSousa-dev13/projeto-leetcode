using System.Windows.Controls;
using CodeQuest.Models;

namespace CodeQuest.Services;

public enum AppPage
{
    Home,
    Learn,
    Exercises,
    Stats,
    Quizzes,
    Problem,
    Theory
}

public record ProblemNavParam(CodingLanguage Language, Problem Problem);

public record TheoryNavParam(
    CodingLanguage Language,
    int LevelId,
    string LevelTitle,
    int CompletionBonus,
    IReadOnlyList<TheoryQuestion> Questions);

public interface INavigationService
{
    void Initialize(Frame frame);
    void NavigateTo(AppPage page, object? parameter = null);

    /// <summary>The page shown last (used by the shell to highlight the active section).</summary>
    AppPage CurrentPage { get; }

    /// <summary>Raised after every navigation so the shell can refresh its header.</summary>
    event EventHandler? Navigated;
}
