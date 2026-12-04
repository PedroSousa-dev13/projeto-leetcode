using System.Windows.Controls;
using CodeQuest.Models;

namespace CodeQuest.Services;

public enum AppPage
{
    Home,
    Levels,
    Problem,
    Theory
}

public record LevelsNavParam(CodingLanguage Language);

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

    /// <summary>Raised after every navigation so the shell can refresh its header.</summary>
    event EventHandler? Navigated;
}
