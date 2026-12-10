using System.IO;
using System.Text.Json;
using CodeQuest.Localization;
using CodeQuest.Models;

namespace CodeQuest.Services;

public interface IFrameworkExerciseCatalog
{
    /// <summary>Every track that ships executable exercises, in file order.</summary>
    IReadOnlyList<FrameworkExerciseTrack> GetAll();

    /// <summary>The track of one framework, or null when it has none yet.</summary>
    FrameworkExerciseTrack? Find(string frameworkId);
}

/// <summary>
/// Loads Content/framework-exercises.json. A missing file yields an empty
/// catalogue, so a build without the content still starts.
/// </summary>
public class FrameworkExerciseCatalog : IFrameworkExerciseCatalog
{
    private static readonly JsonSerializerOptions JsonOptions = new()
    {
        PropertyNameCaseInsensitive = true,
        Converters = { new System.Text.Json.Serialization.JsonStringEnumConverter() }
    };

    private readonly object _gate = new();
    private readonly Dictionary<AppLanguage, IReadOnlyList<FrameworkExerciseTrack>> _cache = [];
    private readonly string? _fixedPath;

    public FrameworkExerciseCatalog()
        : this(Path.Combine(AppContext.BaseDirectory, "Content", "framework-exercises.json"))
    {
    }

    public FrameworkExerciseCatalog(string path) => _fixedPath = path;

    public IReadOnlyList<FrameworkExerciseTrack> GetAll() => For(LocalizationService.Language);

    public FrameworkExerciseTrack? Find(string frameworkId) =>
        GetAll().FirstOrDefault(t =>
            string.Equals(t.FrameworkId, frameworkId, StringComparison.OrdinalIgnoreCase));

    private IReadOnlyList<FrameworkExerciseTrack> For(AppLanguage language)
    {
        lock (_gate)
        {
            if (!_cache.TryGetValue(language, out var tracks))
            {
                tracks = Load(_fixedPath!);
                _cache[language] = tracks;
            }

            return tracks;
        }
    }

    private static IReadOnlyList<FrameworkExerciseTrack> Load(string path)
    {
        if (!File.Exists(path))
            return [];

        var dto = JsonSerializer.Deserialize<CatalogDto>(ContentTranslator.ReadJson(path), JsonOptions)
                  ?? throw new InvalidOperationException($"Could not parse {path}.");

        return dto.Tracks.Select(t => new FrameworkExerciseTrack(
            t.FrameworkId,
            t.Language,
            string.Equals(t.Runner, "sql", StringComparison.OrdinalIgnoreCase),
            t.Problems.Select(p => new Problem(
                p.Id,
                p.Title,
                p.Description,
                p.StarterCode,
                p.XpReward,
                p.TestCases.Select(c => new TestCase(c.Input, c.ExpectedOutput)).ToList(),
                p.Hints.ToList(),
                p.ReferenceSolution)).ToList(),
            t.Project is null
                ? null
                : new GuidedProject(
                    t.Project.Title,
                    t.Project.Summary,
                    t.Project.Steps
                        .Select(s => new GuidedProjectStep(s.ProblemId, s.Title, s.Goal))
                        .ToList()))).ToList();
    }

    private sealed class GuidedProjectDto
    {
        public string Title { get; set; } = "";
        public string Summary { get; set; } = "";
        public List<GuidedStepDto> Steps { get; set; } = [];
    }

    private sealed class GuidedStepDto
    {
        public string ProblemId { get; set; } = "";
        public string Title { get; set; } = "";
        public string Goal { get; set; } = "";
    }

    private sealed class CatalogDto
    {
        public List<TrackDto> Tracks { get; set; } = [];
    }

    private sealed class TrackDto
    {
        public string FrameworkId { get; set; } = "";
        public CodingLanguage Language { get; set; }
        public string Runner { get; set; } = "";
        public List<ProblemDto> Problems { get; set; } = [];
        public GuidedProjectDto? Project { get; set; }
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
    }

    private sealed class TestCaseDto
    {
        public string Input { get; set; } = "";
        public string ExpectedOutput { get; set; } = "";
    }
}
