using CodeQuest.Models;
using CommunityToolkit.Mvvm.ComponentModel;

namespace CodeQuest.ViewModels;

/// <summary>A language selector chip (icon + name) shared by the Exercises and Quizzes pages.</summary>
public partial class LanguageTab : ObservableObject
{
    public LanguageTab(CodingLanguage language, string name, string accentColor, string icon)
    {
        Language = language;
        Name = name;
        AccentColor = accentColor;
        Icon = icon;
    }

    public CodingLanguage Language { get; }
    public string Name { get; }
    public string AccentColor { get; }

    /// <summary>Short monogram drawn inside the coloured tile (a stand-in for a logo).</summary>
    public string Icon { get; }

    [ObservableProperty] private bool _isSelected;

    public static string IconFor(CodingLanguage language) => language switch
    {
        CodingLanguage.Python => "Py",
        CodingLanguage.CSharp => "C#",
        CodingLanguage.Java => "J",
        CodingLanguage.Cpp => "C++",
        CodingLanguage.Rust => "Rs",
        _ => "?"
    };

    public static LanguageTab From(CodingLanguage language) =>
        new(language, language.DisplayName(), language.AccentColor(), IconFor(language));
}
