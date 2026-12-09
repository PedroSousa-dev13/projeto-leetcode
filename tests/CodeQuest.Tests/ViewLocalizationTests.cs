using System.IO;
using System.Text.RegularExpressions;
using CodeQuest.Localization;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Nenhuma vista pode ficar só numa língua. Este teste lê o XAML do repositório e
/// verifica duas coisas que o build não apanha: uma chave usada tem de existir nas
/// duas tabelas, e as vistas já traduzidas não podem voltar a ter texto fixo.
/// </summary>
public class ViewLocalizationTests
{
    /// <summary>
    /// As vistas que ficaram traduzidas por completo nesta ronda. As restantes já
    /// usavam chaves mas ainda têm símbolos próprios (números dos passos do
    /// onboarding, o nome da app, atalhos), que não se traduzem.
    /// </summary>
    private static readonly string[] LocalisedViews =
    [
        "ProblemView", "TheoryView", "FrameworksView", "SettingsView", "CodeEditor",
    ];

    /// <summary>
    /// Texto que não se traduz: atalhos, nomes de ficheiro, símbolos e comentários de
    /// código mostrados como exemplo.
    /// </summary>
    private static readonly HashSet<string> NotTranslatable =
    [
        "Ctrl+Enter", "PROBLEM.md", "•", "// test cases", "// output", "XP", "SQL",
    ];

    private static string ViewsFolder
    {
        get
        {
            var dir = new DirectoryInfo(AppContext.BaseDirectory);
            while (dir is not null && !Directory.Exists(Path.Combine(dir.FullName, "CodeQuest", "Views")))
                dir = dir.Parent;

            Assert.NotNull(dir);
            return Path.Combine(dir!.FullName, "CodeQuest", "Views");
        }
    }

    [Fact]
    public void Every_key_used_in_the_views_exists_in_both_languages()
    {
        var used = new HashSet<string>(StringComparer.Ordinal);

        foreach (var file in Directory.GetFiles(ViewsFolder, "*.xaml"))
        {
            foreach (Match match in Regex.Matches(File.ReadAllText(file), @"\{loc:Tr\s+(\w+)\}"))
                used.Add(match.Groups[1].Value);
        }

        Assert.NotEmpty(used);
        foreach (var key in used)
        {
            Assert.True(StringsPt.Table.ContainsKey(key), $"{key} em falta nas StringsPt");
            Assert.True(StringsEn.Table.ContainsKey(key), $"{key} em falta nas StringsEn");
        }
    }

    [Fact]
    public void The_translation_tables_have_the_same_keys_in_the_same_order()
    {
        Assert.Equal(StringsPt.Table.Keys.ToList(), StringsEn.Table.Keys.ToList());
    }

    [Fact]
    public void The_localised_views_have_no_hardcoded_text_left()
    {
        var leftovers = new List<string>();

        foreach (var name in LocalisedViews)
        {
            var path = Path.Combine(ViewsFolder, name + ".xaml");
            Assert.True(File.Exists(path), $"{name}.xaml não encontrado");

            var xaml = File.ReadAllText(path);
            Assert.Contains("{loc:Tr", xaml);

            foreach (Match match in Regex.Matches(xaml, @"(?:Text|Content|ToolTip)=""([^""{][^""]*)"""))
            {
                var value = match.Groups[1].Value.Trim();
                if (value.Length > 0 && !NotTranslatable.Contains(value))
                    leftovers.Add($"{name}: {value}");
            }
        }

        Assert.Empty(leftovers);
    }
}
