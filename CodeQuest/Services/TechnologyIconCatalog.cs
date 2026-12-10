using System.IO;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Maps the technologies in the curriculum to the bundled AI-generated thumbnails.
/// Paths are resolved from the application directory so the same assets work in
/// Debug, in the published self-contained build and in the installer.
/// </summary>
public static class TechnologyIconCatalog
{
    private static readonly HashSet<string> FrameworkIds = new(StringComparer.OrdinalIgnoreCase)
    {
        "django", "fastapi", "flask", "aspnet", "blazor", "spring",
        "quarkus", "axum", "actix", "qt", "postgresql", "laravel", "symfony"
    };

    public static string ForLanguage(CodingLanguage language) =>
        Path.Combine(AppContext.BaseDirectory, "Assets", "technologies", $"{language.Slug()}.png");

    public static string ForFramework(string id) =>
        FrameworkIds.Contains(id)
            ? Path.Combine(AppContext.BaseDirectory, "Assets", "technologies", $"{id.ToLowerInvariant()}.png")
            : "";
}
