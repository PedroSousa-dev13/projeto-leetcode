using System.Text.RegularExpressions;
using CodeQuest.Models;
using CodeQuest.Services;

namespace CodeQuest.ContentFixer;

/// <summary>
/// Applies the curated corrections in <see cref="Corrections"/> to the bundled
/// content, editing the JSON files line by line so the layout (CRLF, indenting,
/// property order) survives and the diff shows only the lines that changed.
/// </summary>
internal static partial class Fixer
{
    public static int Apply(string[] args)
    {
        var contentDir = LocateContentDirectory(args);
        if (contentDir is null)
        {
            Console.Error.WriteLine("could not find CodeQuest/Content/levels (pass --content <dir>)");
            return 2;
        }

        var totalExplanations = 0;
        var totalPools = 0;
        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            var path = Path.Combine(contentDir, $"{language.Slug()}.json");
            var (explanations, pools) = FixFile(path);
            totalExplanations += explanations;
            totalPools += pools;
            Console.WriteLine($"{language.Slug()}.json: {explanations} explanation(s), {pools} answer pool(s) rewritten");
        }

        Console.WriteLine($"done: {totalExplanations} explanations, {totalPools} pools. Re-run --check to verify.");
        return totalExplanations + totalPools > 0 ? 0 : 1;
    }

    public static int CountQuestions(ILevelCatalog catalog) =>
        Enum.GetValues<CodingLanguage>().Sum(l => catalog.Get(l).Levels.Sum(lv => lv.TheoryQuestions.Count));

    private static string? LocateContentDirectory(string[] args)
    {
        var explicitDir = Array.IndexOf(args, "--content");
        if (explicitDir >= 0 && explicitDir + 1 < args.Length)
        {
            return Directory.Exists(args[explicitDir + 1]) ? args[explicitDir + 1] : null;
        }

        for (var dir = new DirectoryInfo(AppContext.BaseDirectory); dir is not null; dir = dir.Parent)
        {
            var candidate = Path.Combine(dir.FullName, "CodeQuest", "Content", "levels");
            if (Directory.Exists(candidate))
            {
                return candidate;
            }
        }

        return null;
    }

    private static (int Explanations, int Pools) FixFile(string path)
    {
        var lines = File.ReadAllLines(path).ToList();
        var explanations = 0;
        var pools = 0;
        string? currentId = null;

        for (var i = 0; i < lines.Count; i++)
        {
            var idMatch = IdRegex().Match(lines[i]);
            if (idMatch.Success)
            {
                currentId = idMatch.Groups["id"].Value;
                continue;
            }

            if (currentId is null
                || (!Corrections.Explanations.ContainsKey(currentId)
                    && !Corrections.ChoiceReplacements.ContainsKey(currentId)))
            {
                continue;
            }

            if (Corrections.Explanations.TryGetValue(currentId, out var explanation)
                && ExplanationRegex().Match(lines[i]) is { Success: true } explanationMatch)
            {
                lines[i] = $"{explanationMatch.Groups["indent"].Value}\"explanation\":  \"{Escape(explanation)}\"{TrailingComma(explanationMatch)}";
                explanations++;
            }

            if (Corrections.ChoiceReplacements.TryGetValue(currentId, out var replacements)
                && ChoicesOpenRegex().Match(lines[i]) is { Success: true } openMatch)
            {
                var close = FindChoicesEnd(lines, i);
                if (close < 0)
                {
                    continue;
                }

                var itemIndent = ChoiceRegex().Match(lines[i + 1]).Groups["indent"].Value;
                var buffer = new List<string> { $"{openMatch.Groups["indent"].Value}\"choices\":  [{TrailingComma(openMatch)}" };
                for (var c = i + 1; c < close; c++)
                {
                    var item = ChoiceRegex().Match(lines[c]);
                    if (!item.Success)
                    {
                        continue;
                    }

                    var value = Unescape(item.Groups["value"].Value).Trim();
                    var replacement = replacements.FirstOrDefault(r => value.Equals(r.Key, StringComparison.Ordinal));
                    buffer.Add($"{itemIndent}\"{Escape(replacement.Key is null ? value : replacement.Value)}\"{TrailingComma(item)}");
                }

                buffer.Add($"{LeadingWhitespaceRegex().Match(lines[close]).Value}],");
                lines.RemoveRange(i, close - i + 1);
                lines.InsertRange(i, buffer);
                pools++;
            }
        }

        File.WriteAllLines(path, lines);
        return (explanations, pools);
    }

    private static int FindChoicesEnd(List<string> lines, int open)
    {
        for (var i = open + 1; i < lines.Count; i++)
        {
            if (ChoicesCloseRegex().IsMatch(lines[i]))
            {
                return i;
            }
        }

        return -1;
    }

    private static string TrailingComma(Match match) =>
        match.Value.TrimEnd().EndsWith(',') ? "," : string.Empty;

    private static string Escape(string text) =>
        text.Replace("\\", "\\\\").Replace("\"", "\\\"").Replace("\n", "\\n").Replace("\r", "\\r").Replace("\t", "\\t");

    private static string Unescape(string json) =>
        json.Replace("\\\"", "\"").Replace("\\n", "\n").Replace("\\r", "\r").Replace("\\t", "\t").Replace("\\\\", "\\");

    [GeneratedRegex(@"^(?<indent>\s*)""id"":\s*""(?<id>[^""]+)"",?\s*$")]
    private static partial Regex IdRegex();

    [GeneratedRegex(@"^(?<indent>\s*)""explanation"":\s*""(?<value>(?:[^""\\]|\\.)*)"",?\s*$")]
    private static partial Regex ExplanationRegex();

    [GeneratedRegex(@"^(?<indent>\s*)""choices"":\s*\[(?<comma>,?)\s*$")]
    private static partial Regex ChoicesOpenRegex();

    [GeneratedRegex(@"^\s*\],?\s*$")]
    private static partial Regex ChoicesCloseRegex();

    [GeneratedRegex(@"^\s*")]
    private static partial Regex LeadingWhitespaceRegex();

    [GeneratedRegex(@"^(?<indent>\s*)""(?<value>(?:[^""\\]|\\.)*)"",?\s*$")]
    private static partial Regex ChoiceRegex();
}