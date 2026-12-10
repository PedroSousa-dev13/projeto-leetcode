using System.IO;
using System.Text.Json;
using CodeQuest.Localization;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Loads the framework tracks from Content/frameworks.json (English) or
/// Content/frameworks.pt.json (Portuguese). Local files, no network: the tab works
/// offline like the rest of the app. A missing file yields an empty catalogue instead
/// of a crash, so a trimmed build still starts. The catalogue is cached per language:
/// ViewModels are transient and ask for it on every navigation, so switching language
/// picks the other file without a restart.
/// </summary>
public class FrameworkCatalog : IFrameworkCatalog
{
    private static readonly JsonSerializerOptions JsonOptions = new()
    {
        PropertyNameCaseInsensitive = true
    };

    private readonly string? _fixedPath;
    private readonly Dictionary<AppLanguage, IReadOnlyList<Framework>> _cache = [];

    public FrameworkCatalog()
    {
    }

    /// <summary>Fixes one file, whatever the language - used by tests.</summary>
    public FrameworkCatalog(string path) => _fixedPath = path;

    public IReadOnlyList<Framework> GetAll() => For(LocalizationService.Language);

    public Framework? Find(string id) =>
        GetAll().FirstOrDefault(f => string.Equals(f.Id, id, StringComparison.OrdinalIgnoreCase));

    private IReadOnlyList<Framework> For(AppLanguage language)
    {
        lock (_cache)
        {
            if (!_cache.TryGetValue(language, out var frameworks))
            {
                frameworks = Load(PathFor(language));
                _cache[language] = frameworks;
            }

            return frameworks;
        }
    }

    private string PathFor(AppLanguage language)
    {
        if (_fixedPath is not null)
            return _fixedPath;

        var folder = Path.Combine(AppContext.BaseDirectory, "Content");
        var english = Path.Combine(folder, "frameworks.json");
        if (language == AppLanguage.En)
            return english;

        var portuguese = Path.Combine(folder, "frameworks.pt.json");
        return File.Exists(portuguese) ? portuguese : english;
    }

    private static IReadOnlyList<Framework> Load(string path)
    {
        if (!File.Exists(path))
            return [];

        var dto = JsonSerializer.Deserialize<CatalogDto>(File.ReadAllText(path), JsonOptions)
                  ?? throw new InvalidOperationException($"Could not parse {path}.");

        return dto.Frameworks.Select(f => new Framework(
            f.Id,
            f.Name,
            TechnologyIconCatalog.ForFramework(f.Id),
            f.AccentColor,
            f.Language,
            f.Tagline,
            f.Modules.Select((m, index) => new FrameworkModule(
                m.Id,
                index + 1,
                m.Title,
                m.Description,
                m.Reading.ToList(),
                m.Questions.Select(q => new TheoryQuestion(
                    q.Id,
                    q.Prompt,
                    q.Choices.ToList(),
                    q.CorrectIndex,
                    q.Explanation,
                    q.XpReward)).ToList(),
                m.WhyItMatters,
                m.UseCases.Select(u => new FrameworkUseCase(u.Title, u.Text)).ToList(),
                m.Sections.Select(s => new FrameworkLessonSection(
                    s.Title,
                    s.Text,
                    s.Code is null ? null : new FrameworkExample(s.Code, s.Output ?? ""))).ToList(),
                m.CommonMistakes.Select(x => new FrameworkMistake(x.Mistake, x.Why, x.Fix)).ToList(),
                m.Challenge is null
                    ? null
                    : new FrameworkChallenge(
                        m.Challenge.Title,
                        m.Challenge.Statement,
                        m.Challenge.Hint,
                        m.Challenge.Expected),
                m.KeyPoints.ToList())).ToList())).ToList();
    }

    private sealed class CatalogDto
    {
        public List<FrameworkDto> Frameworks { get; set; } = [];
    }

    private sealed class FrameworkDto
    {
        public string Id { get; set; } = "";
        public string Name { get; set; } = "";
        public string Icon { get; set; } = "";
        public string AccentColor { get; set; } = "#E3A857";
        public string Language { get; set; } = "";
        public string Tagline { get; set; } = "";
        public List<ModuleDto> Modules { get; set; } = [];
    }

    private sealed class ModuleDto
    {
        public string Id { get; set; } = "";
        public string Title { get; set; } = "";
        public string Description { get; set; } = "";
        public List<string> Reading { get; set; } = [];
        public List<TheoryDto> Questions { get; set; } = [];
        public string WhyItMatters { get; set; } = "";
        public List<UseCaseDto> UseCases { get; set; } = [];
        public List<SectionDto> Sections { get; set; } = [];
        public List<MistakeDto> CommonMistakes { get; set; } = [];
        public ChallengeDto? Challenge { get; set; }
        public List<string> KeyPoints { get; set; } = [];
    }

    private sealed class UseCaseDto
    {
        public string Title { get; set; } = "";
        public string Text { get; set; } = "";
    }

    private sealed class SectionDto
    {
        public string Title { get; set; } = "";
        public string Text { get; set; } = "";
        public string? Code { get; set; }
        public string? Output { get; set; }
    }

    private sealed class MistakeDto
    {
        public string Mistake { get; set; } = "";
        public string Why { get; set; } = "";
        public string Fix { get; set; } = "";
    }

    private sealed class ChallengeDto
    {
        public string Title { get; set; } = "";
        public string Statement { get; set; } = "";
        public string Hint { get; set; } = "";
        public string Expected { get; set; } = "";
    }

    private sealed class TheoryDto
    {
        public string Id { get; set; } = "";
        public string Prompt { get; set; } = "";
        public List<string> Choices { get; set; } = [];
        public int CorrectIndex { get; set; }
        public string Explanation { get; set; } = "";
        public int XpReward { get; set; } = 15;
    }
}
