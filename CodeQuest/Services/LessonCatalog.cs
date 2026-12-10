using System.IO;
using System.Text.Json;
using CodeQuest.Localization;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Loads the lesson notes from Content/lessons/lessons.json (English) or
/// Content/lessons/lessons.pt.json (Portuguese). The explanations are
/// language-agnostic; every code section carries one example per language.
/// The catalogue is cached per language, so switching language picks the other
/// file without a restart.
/// </summary>
public class LessonCatalog : ILessonCatalog
{
    private readonly Dictionary<AppLanguage, IReadOnlyList<Lesson>> _cache = [];

    public IReadOnlyList<Lesson> GetAll() => For(LocalizationService.Language);

    public Lesson? Get(int levelId) =>
        GetAll().FirstOrDefault(l => l.LevelId == levelId);

    private IReadOnlyList<Lesson> For(AppLanguage language)
    {
        lock (_cache)
        {
            if (!_cache.TryGetValue(language, out var lessons))
            {
                lessons = LoadAll(PathFor(language));
                _cache[language] = lessons;
            }

            return lessons;
        }
    }

    private static string PathFor(AppLanguage language)
    {
        var folder = Path.Combine(AppContext.BaseDirectory, "Content", "lessons");
        var english = Path.Combine(folder, "lessons.json");
        if (language == AppLanguage.En)
            return english;

        var portuguese = Path.Combine(folder, "lessons.pt.json");
        return File.Exists(portuguese) ? portuguese : english;
    }

    private static IReadOnlyList<Lesson> LoadAll(string path)
    {
        if (!File.Exists(path))
            return [];

        var dto = JsonSerializer.Deserialize<LessonsDto>(
            File.ReadAllText(path),
            new JsonSerializerOptions { PropertyNameCaseInsensitive = true });
        if (dto is null)
            return [];

        return dto.Lessons.Select(l => new Lesson(
            l.LevelId,
            l.Title,
            l.Tagline,
            l.Intro,
            l.WhyItMatters,
            l.UseCases.Select(u => new LessonUseCase(u.Title, u.Text)).ToList(),
            l.Sections.Select(s => new LessonSection(
                s.Title,
                s.Text,
                s.Examples.ToDictionary(
                    e => LanguageFromSlug(e.Key),
                    e => new LessonExample(e.Value.Code, e.Value.Output)))).ToList(),
            l.CommonMistakes.Select(m => new LessonMistake(m.Mistake, m.Why, m.Fix)).ToList(),
            l.Challenge is null ? null : new LessonChallenge(
                l.Challenge.Title, l.Challenge.Statement, l.Challenge.Hint, l.Challenge.Expected),
            l.KeyPoints)).ToList();
    }

    private static CodingLanguage LanguageFromSlug(string slug) => slug.ToLowerInvariant() switch
    {
        "python" => CodingLanguage.Python,
        "csharp" => CodingLanguage.CSharp,
        "java" => CodingLanguage.Java,
        "cpp" => CodingLanguage.Cpp,
        "rust" => CodingLanguage.Rust,
        "php" => CodingLanguage.Php,
        _ => throw new InvalidOperationException($"Linguagem desconhecida nas lições: {slug}")
    };

    private sealed class LessonsDto
    {
        public List<LessonDto> Lessons { get; set; } = [];
    }

    private sealed class LessonDto
    {
        public int LevelId { get; set; }
        public string Title { get; set; } = "";
        public string Tagline { get; set; } = "";
        public string Intro { get; set; } = "";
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
        public Dictionary<string, ExampleDto> Examples { get; set; } = [];
    }

    private sealed class ExampleDto
    {
        public string Code { get; set; } = "";
        public string Output { get; set; } = "";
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
}
