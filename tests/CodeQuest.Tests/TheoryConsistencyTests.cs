using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Consistency rules the selftest enforces too: an explanation that contradicts
/// (or replaces) the correct answer teaches the wrong thing, and generator
/// placeholders must never reach the answer pool.
/// </summary>
public class TheoryConsistencyTests
{
    [Fact]
    public void No_question_has_consistency_issues()
    {
        var catalog = new LevelCatalog();
        var issues = TheoryContentValidator.ValidateAll(catalog);

        var report = string.Join(
            Environment.NewLine,
            issues.Take(40).Select(i => $"{i.QuestionId} [{i.Rule}] {i.Detail}"));

        Assert.True(issues.Count == 0, $"{issues.Count} consistency issues:{Environment.NewLine}{report}");
    }

    [Fact]
    public void Validator_catches_the_bug_families_it_was_built_for()
    {
        var clean = Good("q-clean", "Which operator returns the remainder of a division?",
            "%", ["/", "*", "**"], "% returns what is left over after a division.");

        var terse = Bad("q-terse", "If n = 8, what does this print? Even or Odd?",
            "Even", ["Odd", "Both", "Neither"], "Nothing");

        var template = Bad("q-template", "Which symbol starts a comment?",
            "//", ["/*", "_hidden", "/* */"], "// starts a single-line comment.");

        var contradiction = Bad("q-immutable", "Are strings mutable?",
            "No, they are immutable", ["Yes, they grow", "Sometimes", "Only when short"],
            "Yes, with brackets");

        // ("x =" alone would also trip restates-wrong-option, so the pool keeps it out)
        var truncated = Bad("q-prefix", "What does this print? x = 7; write \"x = \" + 7",
            "x = 7", ["7 = x", "x == 7", "x=7"], "x =");

        Assert.Empty(TheoryContentValidator.Validate(clean));
        Assert.Contains(TheoryContentValidator.Validate(terse), i => i.Rule == "terse-explanation");
        Assert.Contains(TheoryContentValidator.Validate(template), i => i.Rule == "template-option");
        Assert.Contains(TheoryContentValidator.Validate(contradiction), i => i.Rule == "contradiction");
        Assert.Contains(TheoryContentValidator.Validate(truncated), i => i.Rule == "prefix-truncation");
    }

    private static TheoryQuestion Good(string id, string prompt, string correct, string[] distractors, string explanation)
    {
        var choices = new[] { correct }.Concat(distractors).ToList();
        return new TheoryQuestion(id, prompt, choices, choices.IndexOf(correct), explanation, 15);
    }

    private static TheoryQuestion Bad(string id, string prompt, string correct, string[] distractors, string explanation)
    {
        var choices = distractors.Append(correct).ToList();
        return new TheoryQuestion(id, prompt, choices, choices.IndexOf(correct), explanation, 15);
    }
}