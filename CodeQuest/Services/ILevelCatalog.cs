using CodeQuest.Models;

namespace CodeQuest.Services;

public interface ILevelCatalog
{
    IReadOnlyList<LanguageCatalog> GetAll();
    LanguageCatalog Get(CodingLanguage language);
}
