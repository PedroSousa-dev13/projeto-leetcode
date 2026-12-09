using System.Windows.Controls;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// The two worlds the sidebar can show. Both have the same five entries; only the
/// pages behind them change.
/// </summary>
public enum NavMode
{
    Languages,
    Frameworks
}

/// <summary>The sidebar entry a page belongs to - the same five in both modes.</summary>
public enum NavSlot
{
    Home,
    Learn,
    Exercises,
    Quizzes,
    Stats,
    Settings
}

public enum AppPage
{
    // linguagens
    Home,
    Learn,
    Exercises,
    Quizzes,
    // frameworks
    FrameworkHome,
    FrameworkLearn,
    FrameworkExercises,
    FrameworkQuizzes,
    // comuns
    Stats,
    Problem,
    Theory,
    Settings
}

public record ProblemNavParam(CodingLanguage Language, Problem Problem);

/// <summary>A SQL exercise: judged by ISqlRunner and edited as SQL, not as a compiled language.</summary>
public record SqlProblemNavParam(Problem Problem);

/// <summary>Opens the Exercises tab already on a language (used by "praticar" in a lesson).</summary>
public record ExercisesNavParam(CodingLanguage Language);

public record TheoryNavParam(
    CodingLanguage Language,
    int LevelId,
    string LevelTitle,
    int CompletionBonus,
    IReadOnlyList<TheoryQuestion> Questions);

/// <summary>
/// A quiz opened from the frameworks pages. Frameworks are keyed by their own id
/// instead of a <see cref="CodingLanguage"/>; the progress store keys them by the
/// same string.
/// </summary>
public record FrameworkTheoryNavParam(
    string FrameworkId,
    int LevelId,
    string Title,
    int CompletionBonus,
    IReadOnlyList<TheoryQuestion> Questions);

public interface INavigationService
{
    void Initialize(Frame frame);
    void NavigateTo(AppPage page, object? parameter = null);

    /// <summary>The page shown last.</summary>
    AppPage CurrentPage { get; }

    /// <summary>The sidebar entry that should look active (a problem is still "Exercícios").</summary>
    NavSlot ActiveSlot { get; }

    /// <summary>Which of the two worlds the sidebar is showing.</summary>
    NavMode Mode { get; }

    /// <summary>Raised when the mode changes, so the sidebar can re-filter its list.</summary>
    event EventHandler? ModeChanged;

    /// <summary>
    /// Switches the sidebar between languages and frameworks and lands on the right page:
    /// a list page keeps its slot, a detail page (problem or quiz in progress) is parked and
    /// the new mode opens on its home - toggling back restores exactly where the player was.
    /// </summary>
    void SetMode(NavMode mode);

    /// <summary>Navigates to the entry of the current mode (the sidebar buttons use this).</summary>
    void NavigateToSlot(NavSlot slot);

    /// <summary>Raised after every navigation so the shell can refresh its header.</summary>
    event EventHandler? Navigated;
}
