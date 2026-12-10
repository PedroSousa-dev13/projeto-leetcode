using System.IO;
using System.Text.Json;
using System.Text.Json.Serialization;
using CodeQuest.Localization;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Loads the bundled level/problem definitions from Content/levels/{language}.json.
/// All content is local, so the app works fully offline. The Portuguese text comes
/// from the shared translation overlay (Content/pt.json), so the JSON stays the
/// single English source.
/// </summary>
public class LevelCatalog : ILevelCatalog
{
    private static readonly JsonSerializerOptions JsonOptions = new()
    {
        PropertyNameCaseInsensitive = true,
        Converters = { new JsonStringEnumConverter() }
    };

    private readonly object _gate = new();
    private readonly Dictionary<AppLanguage, IReadOnlyDictionary<CodingLanguage, LanguageCatalog>> _cache = [];

    public IReadOnlyList<LanguageCatalog> GetAll() =>
        Enum.GetValues<CodingLanguage>()
            .Select(Get)
            .ToList();

    public LanguageCatalog Get(CodingLanguage language)
    {
        var catalogs = Catalogs();
        return catalogs.TryGetValue(language, out var catalog)
            ? catalog
            : throw new InvalidOperationException($"Não foi encontrado conteúdo de níveis para {language}.");
    }

    private IReadOnlyDictionary<CodingLanguage, LanguageCatalog> Catalogs()
    {
        lock (_gate)
        {
            var language = LocalizationService.Language;
            if (!_cache.TryGetValue(language, out var catalogs))
            {
                catalogs = LoadAll();
                _cache[language] = catalogs;
            }

            return catalogs;
        }
    }

    private static IReadOnlyDictionary<CodingLanguage, LanguageCatalog> LoadAll()
    {
        var result = new Dictionary<CodingLanguage, LanguageCatalog>();
        var dir = Path.Combine(AppContext.BaseDirectory, "Content", "levels");

        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            var path = Path.Combine(dir, $"{language.Slug()}.json");
            if (!File.Exists(path))
                continue;

            var dto = JsonSerializer.Deserialize<CatalogDto>(ContentTranslator.ReadJson(path), JsonOptions)
                      ?? throw new InvalidOperationException($"Could not parse {path}.");

            result[language] = new LanguageCatalog(
                language,
                dto.Levels.Select(l => new Level(
                    l.Id,
                    l.Title,
                    l.Description,
                    l.XpReward,
                    l.Problems.Select(p => new Problem(
                        p.Id,
                        p.Title,
                        p.Description,
                        p.StarterCode,
                        p.XpReward,
                        p.TestCases.Select(t => new TestCase(t.Input, t.ExpectedOutput, t.Hidden)).ToList(),
                        p.Hints.ToList(),
                        p.ReferenceSolution,
                        ParseKind(p.Kind),
                        ParseDifficulty(p.Difficulty))).ToList(),
                    l.Theory.Select(q => new TheoryQuestion(
                        q.Id,
                        q.Prompt,
                        q.Choices.ToList(),
                        q.CorrectIndex,
                        q.Explanation,
                        q.XpReward)).ToList())).ToList());
        }

        return result;
    }

    private sealed class CatalogDto
    {
        public List<LevelDto> Levels { get; set; } = [];
    }

    private sealed class LevelDto
    {
        public int Id { get; set; }
        public string Title { get; set; } = "";
        public string Description { get; set; } = "";
        public int XpReward { get; set; }
        public List<ProblemDto> Problems { get; set; } = [];
        public List<TheoryDto> Theory { get; set; } = [];
    }

    private sealed class TheoryDto
    {
        public string Id { get; set; } = "";
        public string Prompt { get; set; } = "";
        public List<string> Choices { get; set; } = [];
        public int CorrectIndex { get; set; }
        public string Explanation { get; set; } = "";
        public int XpReward { get; set; }
    }

    private sealed class ProblemDto
    {
        public string Id { get; set; } = "";
        public string Title { get; set; } = "";
        public string Description { get; set; } = "";
        public string StarterCode { get; set; } = "";
        public int XpReward { get; set; }
        public List<TestCaseDto> TestCases { get; set; } = [];
        public List<string> Hints { get; set; } = [];
        public string? ReferenceSolution { get; set; }

        /// <summary>"fix" marks a debugging task; anything else (or absent) is a write task.</summary>
        public string? Kind { get; set; }

        /// <summary>1 easy, 2 medium, 3 hard. Absent (or out of range) becomes medium.</summary>
        public int? Difficulty { get; set; }
    }

    private sealed class TestCaseDto
    {
        public string Input { get; set; } = "";

        /// <summary>Absent (null) on hidden cases — the expectation is derived from the reference solution.</summary>
        public string? ExpectedOutput { get; set; }

        public bool Hidden { get; set; }
    }

    private static ProblemKind ParseKind(string? kind) =>
        string.Equals(kind, "fix", StringComparison.OrdinalIgnoreCase) ? ProblemKind.Fix : ProblemKind.Write;

    /// <summary>Keeps a bad value in the content from reaching the UI.</summary>
    private static int ParseDifficulty(int? difficulty) => Math.Clamp(difficulty ?? 2, 1, 3);
}
