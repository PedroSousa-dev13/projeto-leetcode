using System.IO;
using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// The Frameworks tab is content-driven: these tests keep the bundled
/// frameworks.json honest (unique ids, four real choices, six teaching blocks,
/// reading that teaches something) and prove the progress keys do not collide
/// with the languages.
/// </summary>
public class FrameworkCatalogTests
{
    /// <summary>
    /// O catálogo sem caminho segue o idioma da UI; os testes fixam o ficheiro para
    /// não dependerem da instância global (as asserções abaixo são sobre o texto inglês).
    /// </summary>
    private static FrameworkCatalog Catalog() => new(ContentPath("frameworks.json"));

    private static string ContentPath(string file)
    {
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null && !Directory.Exists(Path.Combine(dir.FullName, "CodeQuest", "Content")))
            dir = dir.Parent;

        Assert.NotNull(dir);
        return Path.Combine(dir!.FullName, "CodeQuest", "Content", file);
    }

    [Fact]
    public void All_tracks_carry_five_or_six_modules_of_twenty_questions()
    {
        var all = Catalog().GetAll();

        Assert.Equal(13, all.Count);
        Assert.All(all, framework =>
        {
            Assert.InRange(framework.Modules.Count, 5, 6);
            Assert.Equal(framework.Modules.Count * 20, framework.AllQuestions.Count());
        });
        // 13 tracks x 100 perguntas = 1300; a gama apanha de 12 a 14 tracks.
        Assert.InRange(all.Sum(f => f.AllQuestions.Count()), 1200, 1400);
    }

    [Fact]
    public void Every_module_has_the_six_teaching_blocks()
    {
        foreach (var framework in Catalog().GetAll())
        {
            foreach (var module in framework.Modules)
            {
                Assert.True(module.HasLessonFormat, $"{module.Id}: without the six-block format");
                Assert.True(module.WhyItMatters.Length > 80, $"{module.Id}: why does not explain anything");
                Assert.True(module.UseCases!.Count >= 2, $"{module.Id}: fewer than 2 use cases");
                Assert.True(module.Sections!.Count >= 2, $"{module.Id}: fewer than 2 example sections");
                Assert.All(module.Sections, section =>
                {
                    Assert.False(string.IsNullOrWhiteSpace(section.Title));
                    Assert.False(string.IsNullOrWhiteSpace(section.Text));
                    Assert.True(section.HasExample, $"{module.Id}: section without a code example");
                    Assert.False(string.IsNullOrWhiteSpace(section.Example!.Output));
                });
                Assert.True(module.CommonMistakes!.Count >= 2, $"{module.Id}: fewer than 2 common mistakes");
                Assert.All(module.CommonMistakes, mistake =>
                {
                    Assert.False(string.IsNullOrWhiteSpace(mistake.Mistake));
                    Assert.False(string.IsNullOrWhiteSpace(mistake.Why));
                    Assert.False(string.IsNullOrWhiteSpace(mistake.Fix));
                });
                Assert.True(module.HasChallenge, $"{module.Id}: without a challenge");
                Assert.False(string.IsNullOrWhiteSpace(module.Challenge!.Expected));
                Assert.True(module.KeyPoints!.Count >= 3, $"{module.Id}: fewer than 3 key points");
            }
        }
    }

    [Fact]
    public void Correct_index_points_at_the_authored_answer()
    {
        // Regressao do gerador: as opcoes eram escritas [certa, d1, d2, d3] mas o
        // correctIndex vinha da posicao pedida, pelo que 3 em 4 perguntas marcavam
        // um distrator como certo. Estas tres respostas sao o contrato minimo.
        var byId = Catalog().GetAll().SelectMany(f => f.AllQuestions).ToDictionary(q => q.Id);

        foreach (var (id, expected) in new[]
        {
            ("axum-m1-q2", "get(list).post(create) in one route call"),
            ("django-m1-q1", "Map URL patterns to the view that answers them"),
            ("postgresql-m1-q1", "Excludes the row, because the comparison is unknown"),
        })
        {
            var question = byId[id];
            Assert.Equal(expected, question.Choices[question.CorrectIndex]);
        }
    }

    [Fact]
    public void Every_question_has_four_distinct_choices_and_a_real_explanation()
    {
        foreach (var framework in Catalog().GetAll())
        {
            foreach (var question in framework.AllQuestions)
            {
                Assert.Equal(4, question.Choices.Count);
                Assert.Equal(4, question.Choices.Distinct(StringComparer.OrdinalIgnoreCase).Count());
                Assert.InRange(question.CorrectIndex, 0, 3);
                Assert.False(string.IsNullOrWhiteSpace(question.Explanation));
                Assert.True(question.Explanation.Length > 40,
                    $"{question.Id}: explanation too short to teach anything");
                Assert.True(question.XpReward > 0, $"{question.Id}: no XP reward");
            }
        }
    }

    [Fact]
    public void Question_ids_are_unique_across_tracks()
    {
        var ids = Catalog().GetAll().SelectMany(f => f.AllQuestions).Select(q => q.Id).ToList();

        Assert.Equal(ids.Count, ids.Distinct(StringComparer.OrdinalIgnoreCase).Count());
    }

    [Fact]
    public void Framework_ids_do_not_collide_with_language_slugs()
    {
        var languageSlugs = Enum.GetValues<CodingLanguage>().Select(l => l.Slug()).ToHashSet(StringComparer.OrdinalIgnoreCase);

        foreach (var framework in Catalog().GetAll())
            Assert.DoesNotContain(framework.Id, languageSlugs);
    }

    [Fact]
    public void Every_module_has_reading_and_a_descriptive_title()
    {
        foreach (var framework in Catalog().GetAll())
        {
            Assert.False(string.IsNullOrWhiteSpace(framework.Name));
            Assert.False(string.IsNullOrWhiteSpace(framework.Tagline));
            Assert.Matches("^#[0-9A-Fa-f]{6}$", framework.AccentColor);

            foreach (var module in framework.Modules)
            {
                Assert.InRange(module.Reading.Count, 2, 4);
                Assert.All(module.Reading, line => Assert.False(string.IsNullOrWhiteSpace(line)));
                Assert.False(string.IsNullOrWhiteSpace(module.Title));
                Assert.False(string.IsNullOrWhiteSpace(module.Description));
                Assert.True(module.Number > 0, "modules must be numbered for the progress key");
            }
        }
    }

    [Fact]
    public void Modules_are_numbered_from_one_in_file_order()
    {
        foreach (var framework in Catalog().GetAll())
            Assert.Equal(Enumerable.Range(1, framework.Modules.Count), framework.Modules.Select(m => m.Number));
    }

    [Fact]
    public void Find_is_case_insensitive_and_null_for_unknown_ids()
    {
        var catalog = Catalog();

        Assert.Equal("django", catalog.Find("DJANGO")?.Id);
        Assert.Null(catalog.Find("nope"));
    }

    [Fact]
    public void A_missing_file_yields_an_empty_catalog_instead_of_crashing()
    {
        var catalog = new FrameworkCatalog(Path.Combine(Path.GetTempPath(), "cq-missing-" + Guid.NewGuid() + ".json"));

        Assert.Empty(catalog.GetAll());
        Assert.Null(catalog.Find("django"));
    }

    /// <summary>
    /// O ficheiro PT é um espelho do EN: mesmos tracks, módulos e perguntas pela mesma
    /// ordem (os ids são a chave do progresso). Um track traduzido não pode mudar a
    /// estrutura, só o texto. Enquanto a migração não chega a um track, a cópia
    /// inglesa tem de continuar válida, por isso a contagem de perguntas é igual.
    /// </summary>
    [Fact]
    public void The_portuguese_catalogue_mirrors_the_english_structure()
    {
        var english = new FrameworkCatalog(ContentPath("frameworks.json")).GetAll();
        var portuguese = new FrameworkCatalog(ContentPath("frameworks.pt.json")).GetAll();

        Assert.Equal(english.Select(f => f.Id), portuguese.Select(f => f.Id));
        Assert.Equal(
            english.SelectMany(f => f.AllQuestions).Select(q => q.Id),
            portuguese.SelectMany(f => f.AllQuestions).Select(q => q.Id));

        Assert.All(portuguese, framework =>
            Assert.Equal(framework.Modules.Count * 20, framework.AllQuestions.Count()));
    }

    [Fact]
    public void The_django_track_is_translated_and_its_derived_questions_follow_the_lesson()
    {
        var english = new FrameworkCatalog(ContentPath("frameworks.json")).GetAll().Single(f => f.Id == "django");
        var django = new FrameworkCatalog(ContentPath("frameworks.pt.json")).GetAll().Single(f => f.Id == "django");

        Assert.Equal("Do pedido à resposta", django.Modules[0].Title);
        Assert.Contains("URLconf", django.Modules[0].Reading[1]);

        // As 12 derivadas nascem do texto PT: nenhuma pergunta pode continuar em inglês.
        var englishById = english.Modules.SelectMany(m => m.Questions).ToDictionary(q => q.Id);
        Assert.All(django.Modules.SelectMany(m => m.Questions), question =>
            Assert.NotEqual(englishById[question.Id].Prompt, question.Prompt));
    }
}
