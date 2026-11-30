using System.IO;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Detects the locally installed toolchains used to compile/run each language.
/// Everything runs offline on the user's machine, so a missing runtime is surfaced
/// to the UI instead of failing silently.
/// </summary>
public class RuntimeDetector : IRuntimeDetector
{
    private readonly Lazy<IReadOnlyDictionary<CodingLanguage, string?>> _paths;

    public RuntimeDetector()
    {
        _paths = new Lazy<IReadOnlyDictionary<CodingLanguage, string?>>(DetectAll);
    }

    public bool IsAvailable(CodingLanguage language) => !string.IsNullOrWhiteSpace(GetExecutablePath(language));

    public string GetExecutablePath(CodingLanguage language) =>
        _paths.Value.TryGetValue(language, out var path) ? path ?? "" : "";

    public string GetMissingRuntimeMessage(CodingLanguage language) => language switch
    {
        CodingLanguage.Python => "Python is not installed or not on PATH. Install Python 3 from python.org and make sure 'python' works in a terminal.",
        CodingLanguage.Java => "A JDK is not installed or not on PATH. Install a JDK (e.g. Temurin 17+) and make sure 'javac' and 'java' work in a terminal.",
        CodingLanguage.CSharp => ".NET SDK is not installed or not on PATH. Install the .NET 8+ SDK from dotnet.microsoft.com and make sure 'dotnet' works in a terminal.",
        CodingLanguage.Cpp => "No C++ compiler found. Install MinGW-w64 (g++) or Visual Studio with the 'Desktop development with C++' workload, and make sure the compiler is on PATH.",
        _ => "Required runtime is missing."
    };

    private IReadOnlyDictionary<CodingLanguage, string?> DetectAll() => new Dictionary<CodingLanguage, string?>
    {
        [CodingLanguage.Python] = FindOnPath("python.exe") ?? FindOnPath("python") ?? FindOnPath("py.exe"),
        [CodingLanguage.Java] = FindOnPath("javac.exe") ?? FindOnPath("javac"),
        [CodingLanguage.CSharp] = FindOnPath("dotnet.exe") ?? FindOnPath("dotnet"),
        [CodingLanguage.Cpp] = FindOnPath("g++.exe") ?? FindOnPath("g++") ?? FindOnPath("cl.exe") ?? FindOnPath("clang++.exe") ?? FindOnPath("clang++"),
    };

    private static string? FindOnPath(string exe)
    {
        var pathVar = Environment.GetEnvironmentVariable("PATH") ?? "";
        foreach (var dir in pathVar.Split(Path.PathSeparator, StringSplitOptions.RemoveEmptyEntries))
        {
            try
            {
                var candidate = Path.Combine(dir.Trim(), exe);
                if (File.Exists(candidate))
                    return candidate;
            }
            catch
            {
                // Ignore malformed PATH entries.
            }
        }
        return null;
    }
}
