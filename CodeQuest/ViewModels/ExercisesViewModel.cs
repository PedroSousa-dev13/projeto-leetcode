using System.Collections.ObjectModel;
using CodeQuest.Models;
using CodeQuest.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CodeQuest.ViewModels;

public record ExerciseItem(CodingLanguage Language, Problem Problem, bool Solved, bool Unlocked);

public record ExerciseLevelGroup(
    int Id,
    string Title,
    string StatusText,
    string ProgressText,
    IReadOnlyList<ExerciseItem> Problems);

public record ExerciseSection(
    CodingLanguage Language,
    string Name,
    string AccentColor,
    string Icon,
    bool RuntimeAvailable,
    string ProgressText,
    string LevelProgressText,
    IReadOnlyList<ExerciseLevelGroup> Levels);

/// <summary>The "Exercises" window: every coding problem, one language at a time.</summary>
public partial class ExercisesViewModel : ObservableObject
{
    private readonly INavigationService _navigation;
    private readonly List<ExerciseSection> _sections;

    public ExercisesViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress, IRuntimeDetector runtime)
    {
        _navigation = navigation;
        var snapshot = progress.Get();

        _sections = [];
        foreach (var content in catalog.GetAll())
        {
            var levels = ProgressOverview.BuildLevels(content, snapshot);
            var groups = levels.Select(l =>
            {
                var items = l.Problems.Select(p => new ExerciseItem(content.Language, p.Problem, p.Solved, p.Unlocked)).ToList();
                return new ExerciseLevelGroup(
                    l.Id,
                    $"Level {l.Id} · {l.Title}",
                    l.StatusText,
                    $"{items.Count(x => x.Solved)}/{items.Count} solved",
                    items);
            }).ToList();

            var total = groups.Sum(g => g.Problems.Count);
            var done = groups.Sum(g => g.Problems.Count(p => p.Solved));
            var completedLevels = levels.Count(l => l.IsComplete);
            _sections.Add(new ExerciseSection(
                content.Language,
                content.Language.DisplayName(),
                content.Language.AccentColor(),
                LanguageTab.IconFor(content.Language),
                runtime.IsAvailable(content.Language),
                $"{done}/{total} problems solved",
                $"{completedLevels}/{levels.Count} levels complete",
                groups));
        }

        Tabs = new ObservableCollection<LanguageTab>(_sections.Select(s => LanguageTab.From(s.Language)));
        SelectLanguage(Tabs[0]);
    }

    public ObservableCollection<LanguageTab> Tabs { get; }

    [ObservableProperty] private ExerciseSection? _selected;

    [RelayCommand]
    private void SelectLanguage(LanguageTab tab)
    {
        foreach (var t in Tabs)
            t.IsSelected = ReferenceEquals(t, tab);
        Selected = _sections.FirstOrDefault(s => s.Language == tab.Language);
    }

    [RelayCommand]
    private void OpenProblem(ExerciseItem item)
    {
        if (!item.Unlocked)
            return;
        _navigation.NavigateTo(AppPage.Problem, new ProblemNavParam(item.Language, item.Problem));
    }
}
