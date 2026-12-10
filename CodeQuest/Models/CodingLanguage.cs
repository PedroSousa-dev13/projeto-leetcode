namespace CodeQuest.Models;

public enum CodingLanguage
{
    Python,
    Java,
    CSharp,
    Cpp,
    Rust,

    /// <summary>Fica no fim: a ordem do enum e a ordem dos separadores, e os valores
    /// ja guardados no progresso usam o slug, nao o indice.</summary>
    Php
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
        CodingLanguage.Php => "PHP",
        _ => lang.ToString()
    };

    public static string Slug(this CodingLanguage lang) => lang switch
    {
        CodingLanguage.Python => "python",
        CodingLanguage.Java => "java",
        CodingLanguage.CSharp => "csharp",
        CodingLanguage.Cpp => "cpp",
        CodingLanguage.Rust => "rust",
        CodingLanguage.Php => "php",
        _ => "unknown"
    };

    public static string FileName(this CodingLanguage lang) => lang switch
    {
        CodingLanguage.Python => "main.py",
        CodingLanguage.Java => "Main.java",
        CodingLanguage.CSharp => "Program.cs",
        CodingLanguage.Cpp => "main.cpp",
        CodingLanguage.Rust => "main.rs",
        CodingLanguage.Php => "main.php",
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
        CodingLanguage.Php => "#777BB4",
        _ => "#0078D7"
    };
}
