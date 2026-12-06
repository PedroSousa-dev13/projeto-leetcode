using System.Text.RegularExpressions;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Consistency rules for the bundled theory content.
///
/// The structural checks (exactly 4 choices, valid <see cref="TheoryQuestion.CorrectIndex"/>,
/// non-empty explanation) only prove the JSON parsed. These rules catch content that
/// teaches the wrong thing: generator text that leaked into the answer pool,
/// explanations that contradict the correct answer, and explanations too terse
/// to explain anything.
/// </summary>
public static class TheoryContentValidator
{
    /// <summary>An explanation this short that is not the answer itself teaches nothing.</summary>
    public const int TerseExplanationMaxLength = 12;

    /// <summary>Generator placeholders that never belong in an answer pool.</summary>
    private static readonly string[] TemplateTokens =
    {
        "_hidden",
        "Reads a line of text typed by the user",
    };

    /// <summary>
    /// Tokens that are legitimate answers to escape-sequence questions and
    /// filler everywhere else.
    /// </summary>
    private static readonly string[] EscapeOnlyTokens =
    {
        "a space",
        "a tab",
        "a single backslash",
    };

    private static readonly Regex Negation = new(@"^\s*(no|not|never|nope)\b", RegexOptions.IgnoreCase | RegexOptions.Compiled);
    private static readonly Regex Affirmation = new(@"^\s*(yes|always|yep)\b", RegexOptions.IgnoreCase | RegexOptions.Compiled);

    public sealed record Issue(string QuestionId, string Rule, string Detail);

    /// <summary>Returns every consistency issue in a single question (empty when it is clean).</summary>
    public static IReadOnlyList<Issue> Validate(TheoryQuestion question)
    {
        ArgumentNullException.ThrowIfNull(question);

        var correct = question.Choices[question.CorrectIndex].Trim();
        var explanation = question.Explanation.Trim();
        var issues = new List<Issue>();

        foreach (var raw in question.Choices)
        {
            var choice = raw.Trim();

            if (!IsCorrect(choice, correct) && TemplateTokens.Contains(choice, StringComparer.OrdinalIgnoreCase))
            {
                issues.Add(new Issue(question.Id, "template-option",
                    $"'{choice}' is generator placeholder text, not an answer"));
            }
            else if (!IsCorrect(choice, correct)
                     && !question.Prompt.Contains("escape", StringComparison.OrdinalIgnoreCase)
                     && !question.Prompt.Contains("print", StringComparison.OrdinalIgnoreCase)
                     && !question.Prompt.Contains("text", StringComparison.OrdinalIgnoreCase)
                     && !question.Prompt.Contains("string", StringComparison.OrdinalIgnoreCase)
                     && EscapeOnlyTokens.Contains(choice, StringComparer.OrdinalIgnoreCase))
            {
                issues.Add(new Issue(question.Id, "template-option",
                    $"'{choice}' reads like filler outside an escape-sequence question"));
            }
        }

        // The explanation says the opposite of the correct answer.
        if ((Negation.IsMatch(explanation) && Affirmation.IsMatch(correct))
            || (Affirmation.IsMatch(explanation) && Negation.IsMatch(correct)))
        {
            issues.Add(new Issue(question.Id, "contradiction",
                $"explanation '{Shorten(explanation)}' contradicts the correct answer '{correct}'"));
        }
        // The explanation restates one of the *wrong* options.
        else if (question.Choices.Any(c => !IsCorrect(c, correct) && c.Trim().Equals(explanation, StringComparison.OrdinalIgnoreCase)))
        {
            issues.Add(new Issue(question.Id, "restates-wrong-option",
                $"explanation '{Shorten(explanation)}' is one of the incorrect options"));
        }
        // The explanation is the correct answer cut short ("x = 5" explained by "x =").
        else if (explanation.Length is >= 2 and <= TerseExplanationMaxLength
                 && correct.Length > explanation.Length
                 && correct.StartsWith(explanation, StringComparison.OrdinalIgnoreCase))
        {
            issues.Add(new Issue(question.Id, "prefix-truncation",
                $"explanation '{Shorten(explanation)}' is the correct answer '{correct}' cut short"));
        }
        // Nothing but the bare answer (or a bare fragment) - not an explanation.
        else if (explanation.Length <= TerseExplanationMaxLength && !IsCorrect(explanation, correct))
        {
            issues.Add(new Issue(question.Id, "terse-explanation",
                $"'{Shorten(explanation)}' is a fragment, not an explanation of '{correct}'"));
        }

        return issues;
    }

    /// <summary>Returns every issue across the whole catalog, ordered by question id.</summary>
    public static IReadOnlyList<Issue> ValidateAll(ILevelCatalog catalog)
    {
        ArgumentNullException.ThrowIfNull(catalog);

        var issues = new List<Issue>();
        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            foreach (var level in catalog.Get(language).Levels)
            {
                foreach (var question in level.TheoryQuestions)
                {
                    issues.AddRange(Validate(question));
                }
            }
        }

        return issues;
    }

    private static bool IsCorrect(string text, string correct) =>
        text.Trim().Equals(correct, StringComparison.OrdinalIgnoreCase);

    private static string Shorten(string text) =>
        text.Length <= 60 ? text : string.Concat(text.AsSpan(0, 57), "...");
}