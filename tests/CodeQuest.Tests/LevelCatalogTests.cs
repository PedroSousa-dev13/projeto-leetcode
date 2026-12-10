using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Content integrity: the bundled JSON must load and respect the rules the
/// selftest enforces (4 real choices, no fillers, unique prompts, ...).
/// </summary>
public class LevelCatalogTests
{
    private static bool IsFiller(string choice) =>
        System.Text.RegularExpressions.Regex.IsMatch(choice.Trim().ToLowerInvariant(), @"\b(none|all|neither) of\b");

    [Fact]
    public void All_languages_load_with_full_content()
    {
        var catalog = new LevelCatalog();
        var all = catalog.GetAll();

        Assert.Equal(6, all.Count);
        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            var content = catalog.Get(language);
            // O PHP e um track em construcao (13 niveis por agora); nao aplica
            // os totais dos tracks completos, por isso salta as contagens abaixo.
            if (language != CodingLanguage.Php)
            {
            if (language == CodingLanguage.Rust)
            {
                // 4 originais + 8 modulos base (5-12) + Big-O (13) + 7 de Estruturas de Dados + piloto do formato (21) + I/O (22) + depuracao (23) + idiomas modernos (24) + concorrencia (25) + entrevista (26) + greedy (27) + memoria (28)
                Assert.Equal(28, content.Levels.Count);
                Assert.Equal(81, content.Levels.Sum(l => l.Problems.Count));
                Assert.Equal(840, content.Levels.Sum(l => l.TheoryQuestions.Count));
            }
            else
            {
                // 12 originais + Big-O (13) + 7 de Estruturas de Dados + piloto do formato (21) + I/O (22) + depuracao (23) + idiomas modernos (24) + concorrencia (25) + entrevista (26) + greedy (27) + memoria (28)
                Assert.Equal(28, content.Levels.Count);
                // 39 problemas de escrita + tarefas de depuracao + 3 de Big-O + 21 de Estruturas de Dados + 3 de I/O + 3 de depuracao + 3 de idiomas modernos + 3 de entrevista + 3 de greedy
                // (a concorrencia e so teoria: nao conta aqui)
                var expectedProblems = language == CodingLanguage.Cpp ? 80 : 81;
                Assert.Equal(expectedProblems, content.Levels.Sum(l => l.Problems.Count));
                Assert.Equal(840, content.Levels.Sum(l => l.TheoryQuestions.Count));
            }

            }

            // Toda a linguagem tem pratica de depuracao; sem ela o credito parcial nao existe.
            Assert.True(content.Levels.SelectMany(l => l.Problems).Any(p => p.Kind == ProblemKind.Fix),
                $"{language} has no Fix task");
        }
    }

    [Fact]
    public void Every_question_has_four_distinct_real_choices()
    {
        var catalog = new LevelCatalog();

        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            foreach (var level in catalog.Get(language).Levels)
            {
                foreach (var question in level.TheoryQuestions)
                {
                    Assert.Equal(4, question.Choices.Count);
                    Assert.DoesNotContain(question.Choices, c => string.IsNullOrWhiteSpace(c) || IsFiller(c));
                    Assert.Equal(4, question.Choices.Distinct(StringComparer.Ordinal).Count());
                    Assert.InRange(question.CorrectIndex, 0, 3);
                    Assert.False(string.IsNullOrWhiteSpace(question.Explanation));
                    Assert.DoesNotMatch(@"^-?\d+(\.\d+)?$", question.Explanation.Trim());
                }
            }
        }
    }

    [Fact]
    public void Every_module_uses_all_four_answer_positions()
    {
        var catalog = new LevelCatalog();

        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            foreach (var level in catalog.Get(language).Levels)
            {
                var positions = level.TheoryQuestions.Select(q => q.CorrectIndex).Distinct().Count();
                Assert.Equal(4, positions);
            }
        }
    }

    [Fact]
    public void Prompts_are_unique_within_a_level_and_end_with_a_question()
    {
        var catalog = new LevelCatalog();

        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            foreach (var level in catalog.Get(language).Levels)
            {
                var prompts = level.TheoryQuestions.Select(q => q.Prompt).ToList();
                Assert.Equal(prompts.Count, prompts.Distinct(StringComparer.Ordinal).Count());
                foreach (var prompt in prompts)
                {
                    // multi-line prompts may carry the '?' on the first line (code
                    // questions) or on the last line (escape-sequence questions)
                    var lines = prompt.Trim().Split('\n').Select(l => l.Trim());
                    Assert.Contains(lines, l => l.EndsWith("?"));
                    Assert.DoesNotMatch(@"(?:%|\*\*|//|[-+*/]|=)\s*$", prompt.Trim());
                }
            }
        }
    }

    [Fact]
    public void Every_problem_has_test_cases_and_rewards_xp()
    {
        var catalog = new LevelCatalog();

        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            foreach (var level in catalog.Get(language).Levels)
            {
                foreach (var problem in level.Problems)
                {
                    Assert.NotEmpty(problem.TestCases);
                    Assert.True(problem.XpReward > 0, $"{problem.Id} has no XP reward");
                    Assert.False(string.IsNullOrWhiteSpace(problem.StarterCode));
                }
            }
        }
    }

    [Fact]
    public void Every_problem_ships_a_reference_solution()
    {
        var catalog = new LevelCatalog();

        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            foreach (var level in catalog.Get(language).Levels)
            {
                foreach (var problem in level.Problems)
                {
                    Assert.False(
                        string.IsNullOrWhiteSpace(problem.ReferenceSolution),
                        $"{problem.Id} has no reference solution for --verify");
                }
            }
        }
    }

    [Fact]
    public void Every_problem_has_a_difficulty_from_one_to_three()
    {
        var catalog = new LevelCatalog();

        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            foreach (var level in catalog.Get(language).Levels)
            {
                foreach (var problem in level.Problems)
                    Assert.InRange(problem.Difficulty, 1, 3);
            }
        }

        // A level with more than one problem has to mix difficulties, otherwise the
        // ordering in the Exercises list would never change.
        Assert.Contains(
            catalog.Get(CodingLanguage.Python).Levels,
            level => level.Problems.Select(p => p.Difficulty).Distinct().Count() > 1);
    }

    [Fact]
    public void Unknown_language_throws_instead_of_returning_null()
    {
        var catalog = new LevelCatalog();
        Assert.Throws<InvalidOperationException>(() => catalog.Get((CodingLanguage)999));
    }
}