using System.IO;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// The Monaco editor ships inside the app (fully offline), so its files must be
/// present in the output directory for the WebView2 page to load.
/// </summary>
public class EditorAssetsTests
{
    private static string EditorFolder =>
        Path.Combine(AppContext.BaseDirectory, "Assets", "editor");

    [Fact]
    public void Editor_page_and_loader_are_shipped()
    {
        Assert.True(File.Exists(Path.Combine(EditorFolder, "editor.html")));
        Assert.True(File.Exists(Path.Combine(EditorFolder, "editor.js")));
        Assert.True(File.Exists(Path.Combine(EditorFolder, "vs", "loader.js")));
        Assert.True(File.Exists(Path.Combine(EditorFolder, "vs", "editor", "editor.main.js")));
    }

    [Fact]
    public void Language_packs_for_the_four_languages_are_shipped()
    {
        foreach (var pack in new[]
        {
            Path.Combine("vs", "basic-languages", "python", "python.js"),
            Path.Combine("vs", "basic-languages", "csharp", "csharp.js"),
            Path.Combine("vs", "basic-languages", "java", "java.js"),
            Path.Combine("vs", "basic-languages", "cpp", "cpp.js")
        })
        {
            Assert.True(File.Exists(Path.Combine(EditorFolder, pack)), $"missing {pack}");
        }
    }
}