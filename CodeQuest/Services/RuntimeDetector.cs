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
        CodingLanguage.Python => "O Python não está instalado ou não está no PATH. Instala o Python 3 de python.org e confirma que 'python' funciona no terminal.",
        CodingLanguage.Java => "O JDK não está instalado ou não está no PATH. Instala um JDK (ex.: Temurin 17+) e confirma que 'javac' e 'java' funcionam no terminal.",
        CodingLanguage.CSharp => "O SDK .NET não está instalado ou não está no PATH. Instala o SDK .NET 8+ de dotnet.microsoft.com e confirma que 'dotnet' funciona no terminal.",
        CodingLanguage.Cpp => "Não foi encontrado um compilador de C++. Instala o MinGW-w64 (g++) ou o Visual Studio com a carga de trabalho 'Desenvolvimento para Desktop com C++', e garante que o compilador está no PATH.",
        CodingLanguage.Rust => "O compilador Rust não está no PATH. Instala o rustup em rustup.rs e confirma que 'rustc --version' funciona no terminal.",
        _ => "O runtime necessário não está instalado."
    };

    private IReadOnlyDictionary<CodingLanguage, string?> DetectAll() => new Dictionary<CodingLanguage, string?>
    {
        [CodingLanguage.Python] = FindOnPath("python.exe") ?? FindOnPath("python") ?? FindOnPath("py.exe"),
        [CodingLanguage.Java] = FindOnPath("javac.exe") ?? FindOnPath("javac"),
        [CodingLanguage.CSharp] = FindOnPath("dotnet.exe") ?? FindOnPath("dotnet"),
        [CodingLanguage.Cpp] = FindOnPath("g++.exe") ?? FindOnPath("g++") ?? FindOnPath("cl.exe") ?? FindOnPath("clang++.exe") ?? FindOnPath("clang++"),
        [CodingLanguage.Rust] = FindOnPath("rustc.exe") ?? FindOnPath("rustc"),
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
