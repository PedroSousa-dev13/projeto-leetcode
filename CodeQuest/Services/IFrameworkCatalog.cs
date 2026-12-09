using CodeQuest.Models;

namespace CodeQuest.Services;

public interface IFrameworkCatalog
{
    /// <summary>All framework tracks, in the order the JSON declares them.</summary>
    IReadOnlyList<Framework> GetAll();

    /// <summary>One track by id, or null when the id is unknown.</summary>
    Framework? Find(string id);
}
