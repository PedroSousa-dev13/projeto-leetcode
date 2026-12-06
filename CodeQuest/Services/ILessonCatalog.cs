using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>The written theory for each level module, shared across languages.</summary>
public interface ILessonCatalog
{
    IReadOnlyList<Lesson> GetAll();

    Lesson? Get(int levelId);
}
