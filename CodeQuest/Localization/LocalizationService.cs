using System.ComponentModel;
using CodeQuest.Models;

namespace CodeQuest.Localization;

/// <summary>
/// Texto da interface num único sítio, trocável a quente.
/// Os bindings do XAML apontam para o indexador (<see cref="TrExtension"/>), por isso
/// mudar de idioma não recria a janela: basta um PropertyChanged em "Item[]".
/// </summary>
public sealed class LocalizationService : INotifyPropertyChanged
{
    public static LocalizationService Instance { get; } = new();

    private static AppLanguage _language = AppLanguage.Pt;
    private static IReadOnlyDictionary<string, string> _table = StringsPt.Table;

    private LocalizationService()
    {
    }

    public static AppLanguage Language => _language;

    public event PropertyChangedEventHandler? PropertyChanged;

    /// <summary>Chave em falta aparece marcada, para não passar despercebida.</summary>
    public string this[string key] => _table.TryGetValue(key, out var value) ? value : $"⟦{key}⟧";

    public static void Set(AppLanguage language)
    {
        if (_language == language)
        {
            return;
        }

        _language = language;
        _table = language == AppLanguage.En ? StringsEn.Table : StringsPt.Table;
        Instance.PropertyChanged?.Invoke(Instance, new PropertyChangedEventArgs("Item[]"));
    }

    /// <summary>Texto traduzido para usar em código (mensagens de estado, badges).</summary>
    public static string T(string key) => Instance[key];

    /// <summary>Texto com placeholders: <c>Format("CardsSolved", 3, 12)</c>.</summary>
    public static string Format(string key, params object?[] args) =>
        string.Format(System.Globalization.CultureInfo.CurrentCulture, T(key), args);
}
