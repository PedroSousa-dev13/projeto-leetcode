using CodeQuest.Models;
using System.Collections.ObjectModel;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;
using CodeQuest.Services;

namespace CodeQuest.ViewModels;

public record LanguageCard(CodingLanguage Language, string Name, string AccentColor, bool Available, string StatusText, int SolvedCount, int TotalProblems);

public partial class HomeViewModel : ObservableObject
{
    private readonly INavigationService _navigation;

    public HomeViewModel(INavigationService navigation, ILevelCatalog catalog, IProgressStore progress, IRuntimeDetector runtime)
    {
        _navigation = navigation;

        var solved = progress.Get().SolvedProblemIds;
        var cards = catalog.GetAll().Select(catalog =>
        {
            var problems = catalog.Levels.SelectMany(l => l.Problems).ToList();
            var solvedCount = problems.Count(p => solved.Contains(p.Id));
            var available = runtime.IsAvailable(catalog.Language);
            return new LanguageCard(
                catalog.Language,
                catalog.Language.DisplayName(),
                catalog.Language.AccentColor(),
                available,
                available ? $"{solvedCount}/{problems.Count} solved" : "Runtime missing",
                solvedCount,
                problems.Count);
        });

        Languages = new ObservableCollection<LanguageCard>(cards);
    }

    public ObservableCollection<LanguageCard> Languages { get; }

    [RelayCommand]
    private void PlayLanguage(CodingLanguage language) =>
        _navigation.NavigateTo(AppPage.Levels, new LevelsNavParam(language));
}
