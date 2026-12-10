using CodeQuest.Localization;
using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

[Collection("Localization")]
public class RuntimeDetectorTests
{
    [Fact]
    public void Dotnet_is_available_on_the_test_machine()
    {
        // the tests themselves run on the .NET SDK, so C# must be runnable here
        Assert.True(new RuntimeDetector().IsAvailable(CodingLanguage.CSharp));
    }

    [Fact]
    public void Unknown_language_reports_missing_with_a_message()
    {
        var detector = new RuntimeDetector();
        Assert.False(detector.IsAvailable((CodingLanguage)999));
        Assert.False(string.IsNullOrWhiteSpace(detector.GetMissingRuntimeMessage((CodingLanguage)999)));
    }

    [Fact]
    public void Missing_runtime_messages_mention_the_toolchain()
    {
        var detector = new RuntimeDetector();
        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            var message = detector.GetMissingRuntimeMessage(language);
            Assert.False(string.IsNullOrWhiteSpace(message));
        }
        Assert.Contains("python", detector.GetMissingRuntimeMessage(CodingLanguage.Python).ToLowerInvariant());
        Assert.Contains("jdk", detector.GetMissingRuntimeMessage(CodingLanguage.Java).ToLowerInvariant());
        Assert.Contains("rustc", detector.GetMissingRuntimeMessage(CodingLanguage.Rust).ToLowerInvariant());
    }

    [Fact]
    public void Missing_runtime_messages_follow_the_interface_language()
    {
        var detector = new RuntimeDetector();
        var portuguese = detector.GetMissingRuntimeMessage(CodingLanguage.Python);

        try
        {
            LocalizationService.Set(AppLanguage.En);
            var english = detector.GetMissingRuntimeMessage(CodingLanguage.Python);

            Assert.NotEqual(portuguese, english);
            Assert.Contains("Python is not installed", english);
            Assert.DoesNotContain("não está", english);
        }
        finally
        {
            LocalizationService.Set(AppLanguage.Pt);
        }
    }
}