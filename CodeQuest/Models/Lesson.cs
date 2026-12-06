namespace CodeQuest.Models;

public record LessonExample(string Code, string Output);

public record LessonSection(
    string Title,
    string Text,
    IReadOnlyDictionary<CodingLanguage, LessonExample> Examples)
{
    public bool HasExamples => Examples.Count > 0;
}

public record LessonUseCase(string Title, string Text);

public record LessonMistake(string Mistake, string Why, string Fix);

public record LessonChallenge(string Title, string Statement, string Hint, string Expected);

public record Lesson(
    int LevelId,
    string Title,
    string Tagline,
    string Intro,
    string WhyItMatters,
    IReadOnlyList<LessonUseCase> UseCases,
    IReadOnlyList<LessonSection> Sections,
    IReadOnlyList<LessonMistake> CommonMistakes,
    LessonChallenge? Challenge,
    IReadOnlyList<string> KeyPoints);
