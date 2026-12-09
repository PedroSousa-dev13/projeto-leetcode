using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Ritmo e ordem do quiz de teoria: a mesma ideia não pode aparecer duas vezes
/// seguidas. As variantes do conteúdo ficam encostadas no JSON ("Hello, Anna",
/// "Hello, Bruno", ...), por isso a ordem de jogo é intercalada em vez de seguir
/// o ficheiro — sem tocar no conteúdo.
/// </summary>
public class QuizOrderingTests
{
    private static TheoryQuestion Q(string id, string prompt) =>
        new(id, prompt, ["a", "b", "c", "d"], 0, "explicacao suficientemente longa", 15);

    [Fact]
    public void Family_ignores_quoted_literals_and_numbers()
    {
        var anna = QuizOrdering.FamilyOf("What does this program print?\nname = \"Anna\"\nprint(name)");
        var bruno = QuizOrdering.FamilyOf("What does this program print?\nname = \"Bruno\"\nprint(name)");
        var three = QuizOrdering.FamilyOf("What does this program print?\nprint(3 + 4)");
        var five = QuizOrdering.FamilyOf("What does this program print?\nprint(5 + 6)");

        Assert.Equal(anna, bruno);
        Assert.Equal(three, five);
    }

    [Fact]
    public void Family_keeps_different_ideas_apart()
    {
        var print = QuizOrdering.FamilyOf("What does this program print?\nprint(1)");
        var loop = QuizOrdering.FamilyOf("How many times does this loop run?\nfor i in range(1):");
        var error = QuizOrdering.FamilyOf("Which error does this program raise?\nprint(undefined)");

        Assert.NotEqual(print, loop);
        Assert.NotEqual(print, error);
        Assert.NotEqual(loop, error);
    }

    [Fact]
    public void Interleave_removes_every_adjacent_pair()
    {
        // cinco variantes da mesma ideia, encostadas, no meio de outras
        var questions = new List<TheoryQuestion>
        {
            Q("a1", "What does this program print?\nname = \"Anna\"\nprint(name)"),
            Q("a2", "What does this program print?\nname = \"Bruno\"\nprint(name)"),
            Q("a3", "What does this program print?\nname = \"Carla\"\nprint(name)"),
            Q("a4", "What does this program print?\nname = \"Diego\"\nprint(name)"),
            Q("a5", "What does this program print?\nname = \"Elena\"\nprint(name)"),
            Q("b1", "How many times does this loop run?\nfor i in range(3):"),
            Q("c1", "Which value does this expression return?\nlen([1, 2])"),
            Q("d1", "What is the type of the value below?\n1 / 2"),
            Q("e1", "Which line would fail first if the list were empty?\nprint(items[0])"),
        };

        Assert.True(QuizOrdering.AdjacentPairs(questions, q => QuizOrdering.FamilyOf(q.Prompt)) > 0);

        var ordered = QuizOrdering.Interleave(questions, q => QuizOrdering.FamilyOf(q.Prompt), seed: 7);

        Assert.Equal(0, QuizOrdering.AdjacentPairs(ordered, q => QuizOrdering.FamilyOf(q.Prompt)));
    }

    [Fact]
    public void Interleave_keeps_every_question_exactly_once()
    {
        var questions = Enumerable.Range(0, 30)
            .Select(i => Q($"q{i}", $"Same prompt number {i}"))
            .ToList();

        var ordered = QuizOrdering.Interleave(questions, q => QuizOrdering.FamilyOf(q.Prompt), seed: 1);

        Assert.Equal(questions.Count, ordered.Count);
        Assert.Equal(questions.Select(q => q.Id).OrderBy(x => x), ordered.Select(q => q.Id).OrderBy(x => x));
    }

    [Fact]
    public void Interleave_never_drops_a_question_when_one_family_dominates()
    {
        // 9 de 10 da mesma família: a adjacência é inevitável, a perda não é aceitável
        var questions = Enumerable.Range(0, 9)
            .Select(i => Q($"same{i}", $"Repeated idea {i}"))
            .Append(Q("other", "A completely different question about loops"))
            .ToList();

        var ordered = QuizOrdering.Interleave(questions, q => QuizOrdering.FamilyOf(q.Prompt), seed: 3);

        Assert.Equal(10, ordered.Count);
        Assert.Equal(10, ordered.Select(q => q.Id).Distinct().Count());
    }

    [Fact]
    public void Interleave_is_stable_for_the_same_seed()
    {
        var questions = Enumerable.Range(0, 12)
            .Select(i => Q($"q{i}", $"Prompt {i % 3} about the same thing"))
            .ToList();

        var first = QuizOrdering.Interleave(questions, q => QuizOrdering.FamilyOf(q.Prompt), seed: 42);
        var second = QuizOrdering.Interleave(questions, q => QuizOrdering.FamilyOf(q.Prompt), seed: 42);

        Assert.Equal(first.Select(q => q.Id), second.Select(q => q.Id));
    }

    [Fact]
    public void Real_content_has_no_adjacent_families_once_interleaved()
    {
        var catalog = new LevelCatalog();

        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            foreach (var level in catalog.Get(language).Levels)
            {
                var theory = level.TheoryQuestions;
                var ordered = QuizOrdering.Interleave(theory, q => QuizOrdering.FamilyOf(q.Prompt), seed: 0);
                var adjacent = QuizOrdering.AdjacentPairs(ordered, q => QuizOrdering.FamilyOf(q.Prompt));

                Assert.Equal(0, adjacent);
                Assert.Equal(theory.Count, ordered.Count);
            }
        }
    }
}
