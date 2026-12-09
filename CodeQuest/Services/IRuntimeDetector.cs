using CodeQuest.Models;

namespace CodeQuest.Services;

public interface IRuntimeDetector
{
    bool IsAvailable(CodingLanguage language);
    string GetExecutablePath(CodingLanguage language);
    string GetMissingRuntimeMessage(CodingLanguage language);

    /// <summary>
    /// Re-runs detection against the current machine PATH. Without this, a toolchain
    /// installed while the app is open stays invisible until a restart.
    /// </summary>
    void Refresh();
}
