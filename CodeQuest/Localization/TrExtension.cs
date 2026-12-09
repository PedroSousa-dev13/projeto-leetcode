using System.Windows.Data;
using System.Windows.Markup;

namespace CodeQuest.Localization;

/// <summary>
/// Marca uma string para tradução: <c>Text="{loc:Tr NavHome}"</c>.
/// Devolve um Binding ao indexador do <see cref="LocalizationService"/>, por isso a
/// string muda de idioma sem recriar a vista.
/// </summary>
[MarkupExtensionReturnType(typeof(object))]
public sealed class TrExtension : MarkupExtension
{
    public TrExtension()
    {
    }

    public TrExtension(string key) => Key = key;

    [ConstructorArgument("key")]
    public string Key { get; set; } = string.Empty;

    public override object ProvideValue(IServiceProvider serviceProvider) =>
        new Binding($"[{Key}]")
        {
            Source = LocalizationService.Instance,
            Mode = BindingMode.OneWay,
            FallbackValue = Key,
        }.ProvideValue(serviceProvider);
}
