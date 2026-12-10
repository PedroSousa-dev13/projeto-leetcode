using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// O conteúdo dos níveis é inglês na fonte e traduz-se por cima (Content/pt.json).
/// Estes testes provam que a camada liga de facto e que não estraga o que não é prosa.
/// </summary>
[Collection("Localization")]
public class ContentTranslationTests
{
    [Fact]
    public void Portuguese_shows_the_translated_problem_and_keeps_code_intact()
    {
        LocalizationService.Set(AppLanguage.Pt);
        try
        {
            var level = new LevelCatalog().Get(CodingLanguage.Python).Levels[0];
            var problem = level.Problems[0];

            Assert.Equal("Hello, Coder!", problem.Title);
            Assert.StartsWith("Imprime exatamente o texto", problem.Description);
            Assert.Contains("print", problem.StarterCode);
            Assert.Equal("Hello, Coder!\n", problem.TestCases[0].ExpectedOutput);
        }
        finally
        {
            LocalizationService.Set(AppLanguage.Pt);
        }
    }

    [Fact]
    public void English_keeps_the_original_source_text()
    {
        LocalizationService.Set(AppLanguage.En);
        try
        {
            var level = new LevelCatalog().Get(CodingLanguage.Python).Levels[0];

            Assert.Equal(
                "Print exactly the text Hello, Coder! on the screen. Nothing more, nothing less.",
                level.Problems[0].Description);
        }
        finally
        {
            LocalizationService.Set(AppLanguage.Pt);
        }
    }

    [Fact]
    public void A_question_that_opens_with_code_translates_its_closing_question()
    {
        LocalizationService.Set(AppLanguage.Pt);
        try
        {
            var level = new LevelCatalog().Get(CodingLanguage.Cpp).Levels.First(l => l.Id == 7);
            var question = level.TheoryQuestions.First(q => q.Prompt.Contains("void inc(int& n)"));

            Assert.Contains("void inc(int& n)", question.Prompt);
            Assert.EndsWith("Quanto vale x depois disto?", question.Prompt);
        }
        finally
        {
            LocalizationService.Set(AppLanguage.Pt);
        }
    }

    [Fact]
    public void The_derived_question_header_is_translated_and_its_code_survives()
    {
        LocalizationService.Set(AppLanguage.Pt);
        try
        {
            var questions = new LevelCatalog().Get(CodingLanguage.Python).Levels[0].TheoryQuestions;

            Assert.All(questions.Where(q => q.Prompt.Contains("print(")), question =>
                Assert.DoesNotContain("What does", question.Prompt));
        }
        finally
        {
            LocalizationService.Set(AppLanguage.Pt);
        }
    }
}
