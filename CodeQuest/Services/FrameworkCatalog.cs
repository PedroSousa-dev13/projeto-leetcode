using System.IO;
using System.Text.Json;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Loads the framework tracks from Content/frameworks.json. Local file, no network:
/// the tab works offline like the rest of the app. A missing file yields an empty
/// catalogue instead of a crash, so a trimmed build still starts.
/// </summary>
public class FrameworkCatalog : IFrameworkCatalog
{
    private static readonly JsonSerializerOptions JsonOptions = new()
    {
        PropertyNameCaseInsensitive = true
    };

    private readonly Lazy<IReadOnlyList<Framework>> _frameworks;

    public FrameworkCatalog()
        : this(Path.Combine(AppContext.BaseDirectory, "Content", "frameworks.json"))
    {
    }

    public FrameworkCatalog(string path)
    {
        _frameworks = new Lazy<IReadOnlyList<Framework>>(() => Load(path));
    }

    public IReadOnlyList<Framework> GetAll() => _frameworks.Value;

    public Framework? Find(string id) =>
        _frameworks.Value.FirstOrDefault(f => string.Equals(f.Id, id, StringComparison.OrdinalIgnoreCase));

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
                    q.XpReward)).ToList())).ToList())).ToList();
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
