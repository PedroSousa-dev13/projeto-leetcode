using System.Collections.ObjectModel;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record ExerciseItem(CodingLanguage Language, Problem Problem, bool Solved, bool Unlocked);

public record ExerciseLevelGroup(int Id, string Title, string StatusText, IReadOnlyList<ExerciseItem> Problems);

public record ExerciseSection(
    CodingLanguage Language,
    string Name,
    string AccentColor,
    bool RuntimeAvailable,
    string ProgressText,
    IReadOnlyList<ExerciseLevelGroup> Levels);

/// <summary>The "Exercises" window: every coding problem, grouped by language and level.</summary>
public partial class ExercisesViewModel : ObservableObject
{
    private readonly INavigationService _navigation;

    public ExercisesViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress, IRuntimeDetector runtime)
    {
        _navigation = navigation;
        var snapshot = progress.Get();

        var sections = new List<ExerciseSection>();
        foreach (var content in catalog.GetAll())
        {
            var levels = ProgressOverview.BuildLevels(content, snapshot);
            var groups = levels.Select(l => new ExerciseLevelGroup(
                l.Id,
                $"Level {l.Id} · {l.Title}",
                l.StatusText,
                l.Problems.Select(p => new ExerciseItem(content.Language, p.Problem, p.Solved, p.Unlocked)).ToList()
            )).ToList();

            var total = groups.Sum(g => g.Problems.Count);
            var done = groups.Sum(g => g.Problems.Count(p => p.Solved));
            sections.Add(new ExerciseSection(
                content.Language,
                content.Language.DisplayName(),
                content.Language.AccentColor(),
                runtime.IsAvailable(content.Language),
                $"{done}/{total} solved",
                groups));
        }

        Sections = new ObservableCollection<ExerciseSection>(sections);
    }

    public ObservableCollection<ExerciseSection> Sections { get; }

    [RelayCommand]
    private void OpenProblem(ExerciseItem item)
    {
        if (!item.Unlocked)
            return;
        _navigation.NavigateTo(AppPage.Problem, new ProblemNavParam(item.Language, item.Problem));
    }
}
