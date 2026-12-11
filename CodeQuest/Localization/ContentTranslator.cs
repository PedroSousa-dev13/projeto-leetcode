using System.IO;
using System.Text.Json.Nodes;
using CodeQuest.Models;

namespace CodeQuest.Localization;

/// <summary>
/// Tradução do conteúdo (enunciados, perguntas, exercícios) por cima dos JSON originais.
///
/// O inglês é a fonte e não se toca nele. <c>Content/pt.json</c> é um dicionário
/// frase inglesa → frase portuguesa; ao carregar um ficheiro de conteúdo, cada string
/// que exista no dicionário é substituída. O que ainda não estiver traduzido fica em
/// inglês, por isso a migração pode ser feita por blocos (nível a nível, track a track)
/// sem quebrar nada nem duplicar os JSON cinco vezes.
/// </summary>
public static class ContentTranslator
{
    /// <summary>
    /// Chaves que nunca podem ser traduzidas: dados do judge (casos de teste) e
    /// código. A tradução substitui a primeira linha quando ela é frase do
    /// dicionário — numa expectativa como "empty\n9\n" isso corrompia o valor
    /// ("empty" -> "vazio") e o caso deixava de poder passar, para a referência
    /// e para o jogador. Só o conteúdo de leitura (títulos, enunciados, dicas,
    /// perguntas) passa pelo dicionário.
    /// </summary>
    private static readonly HashSet<string> UntranslatableKeys = new(StringComparer.Ordinal)
    {
        "testCases", "input", "expectedOutput", "starterCode", "referenceSolution",
    };

    private static readonly object Gate = new();
    private static Dictionary<string, string> _table = [];
    private static AppLanguage _loaded;
    private static bool _loadedOnce;

    /// <summary>Número de frases traduzidas carregadas (0 em inglês ou sem ficheiro).</summary>
    public static int EntryCount
    {
        get
        {
            lock (Gate)
            {
                EnsureLoaded();
                return _table.Count;
            }
        }
    }

    /// <summary>Lê um JSON de conteúdo e devolve-o já no idioma da interface.</summary>
    public static string ReadJson(string path)
    {
        var text = File.ReadAllText(path);

        Dictionary<string, string> table;
        lock (Gate)
        {
            EnsureLoaded();
            table = _table;
        }

        if (table.Count == 0)
            return text;

        var node = JsonNode.Parse(text);
        if (node is null)
            return text;

        Translate(node, table);
        return node.ToJsonString();
    }

    private static void EnsureLoaded()
    {
        var language = LocalizationService.Language;
        if (_loadedOnce && _loaded == language)
            return;

        _loaded = language;
        _loadedOnce = true;
        _table = language == AppLanguage.Pt ? Load() : [];
    }

    private static Dictionary<string, string> Load()
    {
        var path = Path.Combine(AppContext.BaseDirectory, "Content", "pt.json");
        if (!File.Exists(path))
            return [];

        try
        {
            var node = JsonNode.Parse(File.ReadAllText(path));
            var table = new Dictionary<string, string>(StringComparer.Ordinal);
            if (node is JsonObject obj)
            {
                foreach (var (key, value) in obj)
                {
                    if (value is JsonValue json && json.TryGetValue<string>(out var translated))
                        table[key] = translated;
                }
            }

            return table;
        }
        catch (Exception)
        {
            // Um dicionário inválido não pode impedir a app de arrancar: fica tudo no original.
            return [];
        }
    }

    private static void Translate(JsonNode node, Dictionary<string, string> table)
    {
        switch (node)
        {
            case JsonObject obj:
                foreach (var key in obj.Select(pair => pair.Key).ToList())
                {
                    if (UntranslatableKeys.Contains(key))
                        continue; // dados do judge ou código: ficam no original

                    var child = obj[key];
                    if (child is JsonValue value && value.TryGetValue<string>(out var text))
                    {
                        var translated = TranslateText(text, table);
                        if (translated is not null)
                            obj[key] = translated;
                    }
                    else if (child is not null)
                    {
                        Translate(child, table);
                    }
                }

                break;

            case JsonArray array:
                for (var i = 0; i < array.Count; i++)
                {
                    var child = array[i];
                    if (child is JsonValue value && value.TryGetValue<string>(out var text))
                    {
                        var translated = TranslateText(text, table);
                        if (translated is not null)
                            array[i] = translated;
                    }
                    else if (child is not null)
                    {
                        Translate(child, table);
                    }
                }

                break;
        }
    }

    /// <summary>
    /// Traduz uma string: primeiro a frase inteira, depois só a primeira linha quando
    /// o resto é código (os enunciados "O que imprime isto?" seguidos do excerto) e,
    /// por fim, só a última linha quando o enunciado começa com código e acaba numa
    /// pergunta. Devolve null quando não há tradução, para o original ficar intacto.
    /// </summary>
    private static string? TranslateText(string text, Dictionary<string, string> table)
    {
        // Um mapeamento identidade nao traduz nada: nao pode bloquear a regra
        // da ultima linha (o cabecalho de um enunciado com codigo costuma ser
        // um identificador que fica igual nas duas linguas).
        if (table.TryGetValue(text, out var translated) && translated != text)
            return translated;

        var newline = text.IndexOf('\n');
        if (newline <= 0 || newline == text.Length - 1)
            return null;

        var header = text[..newline];
        if (table.TryGetValue(header, out var headerPt) && headerPt != header)
            return headerPt + text[newline..];

        // Enunciados que abrem com código e fecham com a pergunta em prosa.
        var lastBreak = text.LastIndexOf('\n');
        if (lastBreak <= newline)
            return null;

        var footer = text[(lastBreak + 1)..];
        return table.TryGetValue(footer, out var footerPt)
            ? text[..(lastBreak + 1)] + footerPt
            : null;
    }
}
