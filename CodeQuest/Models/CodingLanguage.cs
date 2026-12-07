namespace CodeQuest.Models;

public enum CodingLanguage
{
    Python,
    Java,
    CSharp,
    Cpp,
    Rust
}

public static class CodingLanguageExtensions
{
    public static string DisplayName(this CodingLanguage lang) => lang switch
    {
        CodingLanguage.Python => "Python",
        CodingLanguage.Java => "Java",
        CodingLanguage.CSharp => "C#",
        CodingLanguage.Cpp => "C++",
        CodingLanguage.Rust => "Rust",
        _ => lang.ToString()
    };

    public static string Slug(this CodingLanguage lang) => lang switch
    {
        CodingLanguage.Python => "python",
        CodingLanguage.Java => "java",
        CodingLanguage.CSharp => "csharp",
        CodingLanguage.Cpp => "cpp",
        CodingLanguage.Rust => "rust",
        _ => "unknown"
    };

    public static string FileName(this CodingLanguage lang) => lang switch
    {
        CodingLanguage.Python => "main.py",
        CodingLanguage.Java => "Main.java",
        CodingLanguage.CSharp => "Program.cs",
        CodingLanguage.Cpp => "main.cpp",
        CodingLanguage.Rust => "main.rs",
        _ => "main.txt"
    };

    public static string MonacoLanguage(this CodingLanguage lang) => lang switch
    {
        CodingLanguage.CSharp => "csharp",
        _ => lang.Slug()
    };

    public static string AccentColor(this CodingLanguage lang) => lang switch
    {
        CodingLanguage.Python => "#3776AB",
        CodingLanguage.Java => "#E76F00",
        CodingLanguage.CSharp => "#68217A",
        CodingLanguage.Cpp => "#00599C",
        CodingLanguage.Rust => "#DEA584",
        _ => "#0078D7"
    };
}
