namespace CodeQuest.Models;

/// <summary>
/// Idioma da interface. O conteúdo pedagógico (problemas, teoria, lições) fica em
/// inglês de propósito: quem aprende a programar lê enunciados em inglês.
/// </summary>
public enum AppLanguage
{
    Pt,
    En,
}

public static class AppLanguageExtensions
{
    public static string ToSetting(this AppLanguage language) =>
        language == AppLanguage.En ? "en" : "pt";

    /// <summary>Normaliza o valor guardado (qualquer coisa estranha cai em pt).</summary>
    public static AppLanguage FromSetting(string? value) =>
        string.Equals(value, "en", StringComparison.OrdinalIgnoreCase) ? AppLanguage.En : AppLanguage.Pt;
}
