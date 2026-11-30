using CodeQuest.Models;

namespace CodeQuest.Services;

public interface IRuntimeDetector
{
    bool IsAvailable(CodingLanguage language);
    string GetExecutablePath(CodingLanguage language);
    string GetMissingRuntimeMessage(CodingLanguage language);
}
