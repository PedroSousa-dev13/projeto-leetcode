using CodeQuest.Models;
using CodeQuest.Services;

namespace CodeQuest.ViewModels;

/// <summary>
/// Frameworks are grouped by the language they belong to. The grouping key is the
/// display value of <c>framework.Language</c> ("Python", "C#", "SQL", ...), never the
/// language slug of <c>framework-exercises.json</c>: that one is a judge slug and the
/// PostgreSQL track carries <c>python</c> there because SQL runs through its own runner.
/// </summary>
public static class FrameworkLanguageIndex
{
    public static string IconFor(string language) => language switch
    {
        "Python" => TechnologyIconCatalog.ForLanguage(CodingLanguage.Python),
        "C#" => TechnologyIconCatalog.ForLanguage(CodingLanguage.CSharp),
        "Java" => TechnologyIconCatalog.ForLanguage(CodingLanguage.Java),
        "Rust" => TechnologyIconCatalog.ForLanguage(CodingLanguage.Rust),
        "C++" => TechnologyIconCatalog.ForLanguage(CodingLanguage.Cpp),
        "PHP" => TechnologyIconCatalog.ForLanguage(CodingLanguage.Php),
        "SQL" => TechnologyIconCatalog.ForFramework("postgresql"),
        _ => ""
    };

    public static string AccentColorFor(string language) => language switch
    {
        "Python" => CodingLanguage.Python.AccentColor(),
        "C#" => CodingLanguage.CSharp.AccentColor(),
        "Java" => CodingLanguage.Java.AccentColor(),
        "Rust" => CodingLanguage.Rust.AccentColor(),
        "C++" => CodingLanguage.Cpp.AccentColor(),
        "PHP" => CodingLanguage.Php.AccentColor(),
        "SQL" => "#336791",
        _ => "#E3A857"
    };
}

/// <summary>One language card of the frameworks picker (first level of the submenu).</summary>
public record FrameworkLanguageCard(
    string Name,
    string Icon,
    string AccentColor,
    int FrameworkCount,
    string DetailText);
