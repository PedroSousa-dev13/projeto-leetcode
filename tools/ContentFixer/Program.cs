using CodeQuest.ContentFixer;
using CodeQuest.Models;
using CodeQuest.Services;

// Content maintenance tool for CodeQuest/Content/levels/*.json.
//
//   dotnet run --project tools/ContentFixer -- --audit [file]   list every consistency issue
//   dotnet run --project tools/ContentFixer -- --check         exit 1 when issues remain (CI)
//   dotnet run --project tools/ContentFixer -- --fix           apply the curated corrections
//
// Reading goes through LevelCatalog (same code path as the app), so what is
// reported here is exactly what the app and the selftest will see. Writing is
// done line by line, so the files keep their original layout (CRLF, indenting,
// property order) and the diff only shows the lines that actually changed.

var mode = args.Length > 0 ? args[0] : string.Empty;
var catalog = new LevelCatalog();
var issues = TheoryContentValidator.ValidateAll(catalog);

switch (mode)
{
    case "--check":
        Console.WriteLine($"content consistency: {issues.Count} issue(s) across {Fixer.CountQuestions(catalog)} questions");
        foreach (var issue in issues.Take(20))
        {
            Console.WriteLine($"  {issue.QuestionId} [{issue.Rule}] {issue.Detail}");
        }
        return issues.Count == 0 ? 0 : 1;

    case "--audit":
        var lines = new List<string>
        {
            $"# content audit {DateTime.Now:yyyy-MM-dd HH:mm}",
            $"# {issues.Count} issue(s) across {Fixer.CountQuestions(catalog)} questions"
        };
        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            foreach (var level in catalog.Get(language).Levels)
            {
                foreach (var question in level.TheoryQuestions)
                {
                    var found = issues.Where(i => i.QuestionId == question.Id).ToList();
                    if (found.Count == 0)
                    {
                        continue;
                    }

                    lines.Add($"{question.Id} [{string.Join(", ", found.Select(f => f.Rule))}]");
                    lines.Add($"  rule detail: {string.Join(" ;; ", found.Select(f => f.Detail))}");
                    lines.Add($"  prompt: {question.Prompt.ReplaceLineEndings(" ")}");
                    lines.Add($"  correct: {question.Choices[question.CorrectIndex]}");
                    lines.Add($"  choices: {string.Join(" | ", question.Choices)}");
                    lines.Add($"  explanation: {question.Explanation.ReplaceLineEndings(" ")}");
                }
            }
        }

        var report = string.Join(Environment.NewLine, lines);
        if (args.Length > 1)
        {
            File.WriteAllText(args[1], report);
            Console.WriteLine($"audit written to {args[1]} ({issues.Count} issues)");
        }
        else
        {
            Console.WriteLine(report);
        }
        return 0;

    case "--fix":
        return Fixer.Apply(args);

    default:
        Console.Error.WriteLine($"usage: ContentFixer (--audit [file] | --check | --fix)");
        return 2;
}