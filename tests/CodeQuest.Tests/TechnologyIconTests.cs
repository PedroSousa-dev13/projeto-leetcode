using CodeQuest.Models;
using CodeQuest.Services;

namespace CodeQuest.Tests;

/// <summary>
/// Every technology advertised by the curriculum must ship with the thumbnail
/// used by the picker cards. This catches new tracks with a missing PNG before release.
/// </summary>
public class TechnologyIconTests
{
    [Fact]
    public void Every_language_has_a_bundled_thumbnail()
    {
        var paths = Enum.GetValues<CodingLanguage>()
            .Select(TechnologyIconCatalog.ForLanguage)
            .ToArray();

        Assert.Equal(5, paths.Length);
        Assert.Equal(paths.Length, paths.Distinct(StringComparer.OrdinalIgnoreCase).Count());
        Assert.All(paths, path => Assert.True(File.Exists(path), $"Missing technology thumbnail: {path}"));
    }

    [Fact]
    public void Every_framework_track_has_a_bundled_thumbnail()
    {
        var frameworks = new FrameworkCatalog().GetAll();
        var paths = frameworks.Select(f => TechnologyIconCatalog.ForFramework(f.Id)).ToArray();

        Assert.Equal(11, frameworks.Count);
        Assert.All(paths, path => Assert.False(string.IsNullOrWhiteSpace(path), "Framework has no thumbnail mapping."));
        Assert.All(paths, path => Assert.True(File.Exists(path), $"Missing technology thumbnail: {path}"));
    }

    [Fact]
    public void Unknown_framework_ids_do_not_point_to_missing_files()
    {
        Assert.Equal("", TechnologyIconCatalog.ForFramework("not-a-framework"));
    }
}
