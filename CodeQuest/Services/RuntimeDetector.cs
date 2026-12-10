using System.IO;
using CodeQuest.Localization;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Detects the locally installed toolchains used to compile/run each language.
/// Everything runs offline on the user's machine, so a missing runtime is surfaced
/// to the UI instead of failing silently.
///
/// Detection looks at three places, in order: the process PATH, the machine and user
/// PATH as stored in the registry (a terminal started before an install keeps a stale
/// copy), and the usual install folders. Reading only the process PATH is what makes
/// a perfectly installed JDK show up as "missing".
/// </summary>
public class RuntimeDetector : IRuntimeDetector
{
    private readonly bool _machineSources;
    private IReadOnlyDictionary<CodingLanguage, string?> _paths;

    /// <param name="includeMachineSources">
    /// When false, detection looks only at the process PATH. Tests use this to reproduce a
    /// machine without toolchains on a machine that has them installed.
    /// </param>
    public RuntimeDetector(bool includeMachineSources = true)
    {
        _machineSources = includeMachineSources;
        _paths = DetectAll();
    }

    public void Refresh() => _paths = DetectAll();

    public bool IsAvailable(CodingLanguage language) => !string.IsNullOrWhiteSpace(GetExecutablePath(language));

    public string GetExecutablePath(CodingLanguage language) =>
        _paths.TryGetValue(language, out var path) ? path ?? "" : "";

    /// <summary>
    /// Mensagem que explica o que instalar. Vem da tabela de tradução para acompanhar
    /// a escolha pt/en — antes era texto fixo em português dentro do serviço.
    /// </summary>
    public string GetMissingRuntimeMessage(CodingLanguage language) =>
        LocalizationService.T(language switch
        {
            CodingLanguage.Python => "RuntimeMissingPython",
            CodingLanguage.Java => "RuntimeMissingJava",
            CodingLanguage.CSharp => "RuntimeMissingCSharp",
            CodingLanguage.Cpp => "RuntimeMissingCpp",
            CodingLanguage.Rust => "RuntimeMissingRust",
            CodingLanguage.Php => "RuntimeMissingPhp",
            _ => "RuntimeMissingGeneric"
        });

    private IReadOnlyDictionary<CodingLanguage, string?> DetectAll() => new Dictionary<CodingLanguage, string?>
    {
        [CodingLanguage.Python] = FindFirst("python.exe", "python", "py.exe"),
        [CodingLanguage.Java] = FindJavaCompiler(),
        [CodingLanguage.CSharp] = FindFirst("dotnet.exe", "dotnet"),
        [CodingLanguage.Cpp] = FindFirst("g++.exe", "g++", "cl.exe", "clang++.exe", "clang++"),
        [CodingLanguage.Rust] = FindFirst("rustc.exe", "rustc"),
        [CodingLanguage.Php] = FindPhp(),
    };

    /// <summary>
    /// O php.exe raramente esta no PATH: o XAMPP e o Laragon instalam-no dentro da
    /// propria pasta. FindFirst cobre o PATH e as pastas conhecidas; o Laragon
    /// acrescenta um nivel de versao (bin\php\php-8.x\php.exe).
    /// </summary>
    private string? FindPhp()
    {
        var onPath = FindFirst("php.exe", "php");
        if (onPath is not null || !_machineSources)
            return onPath;

        foreach (var root in new[] { @"C:\laragon\bin\php", @"C:\tools\php" })
        {
            var nested = SearchOneLevelDeep(root, "php.exe");
            if (nested is not null)
                return nested;
        }

        return null;
    }

    private string? FindFirst(params string[] executables)
    {
        foreach (var exe in executables)
        {
            var hit = FindOnPath(exe) ?? (_machineSources ? FindInKnownFolders(exe) : null);
            if (hit is not null)
                return hit;
        }
        return null;
    }

    /// <summary>javac lives in the JDK bin folder, which is often not on PATH even when JAVA_HOME is set.</summary>
    private string? FindJavaCompiler()
    {
        var onPath = FindFirst("javac.exe", "javac");
        if (onPath is not null)
            return onPath;

        if (!_machineSources)
            return null;

        var javaHome = Environment.GetEnvironmentVariable("JAVA_HOME");
        if (!string.IsNullOrWhiteSpace(javaHome))
        {
            var candidate = Path.Combine(javaHome, "bin", "javac.exe");
            if (File.Exists(candidate))
                return candidate;
        }

        // C:\Program Files\Eclipse Adoptium\jdk-21...\bin\javac.exe
        foreach (var root in new[]
                 {
                     Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles), "Eclipse Adoptium"),
                     Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles), "Java"),
                     Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles), "Microsoft"),
                 })
        {
            var hit = SearchOneLevelDeep(root, Path.Combine("bin", "javac.exe"));
            if (hit is not null)
                return hit;
        }

        return null;
    }

    private string? FindOnPath(string exe)
    {
        foreach (var dir in SearchPath())
        {
            try
            {
                var candidate = Path.Combine(dir, exe);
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

    /// <summary>Process PATH first, then the machine and user PATH kept in the registry.</summary>
    private IEnumerable<string> SearchPath()
    {
        var seen = new HashSet<string>(StringComparer.OrdinalIgnoreCase);

        foreach (var dir in Split(Environment.GetEnvironmentVariable("PATH")))
            if (seen.Add(dir))
                yield return dir;

        if (!_machineSources)
            yield break;

        foreach (var dir in Split(ReadRegistryPath("Environment", RegistryRoot.LocalMachine))
                     .Concat(Split(ReadRegistryPath("Environment", RegistryRoot.CurrentUser))))
            if (seen.Add(dir))
                yield return dir;
    }

    private enum RegistryRoot { LocalMachine, CurrentUser }

    private static string ReadRegistryPath(string key, RegistryRoot root)
    {
        try
        {
            var hive = root == RegistryRoot.LocalMachine
                ? Microsoft.Win32.Registry.LocalMachine
                : Microsoft.Win32.Registry.CurrentUser;

            using var baseKey = hive.OpenSubKey(key);
            return baseKey?.GetValue("Path") as string ?? "";
        }
        catch
        {
            // Reading the registry can fail in restricted environments; the process PATH still works.
            return "";
        }
    }

    private static IEnumerable<string> Split(string? pathVar) =>
        (pathVar ?? "").Split(Path.PathSeparator, StringSplitOptions.RemoveEmptyEntries)
            .Select(d => d.Trim().Trim('"'))
            .Where(d => d.Length > 0);

    /// <summary>Checks the well-known per-user install folders (rustup, dotnet, MinGW, Python).</summary>
    private static string? FindInKnownFolders(string exe)
    {
        var home = Environment.GetFolderPath(Environment.SpecialFolder.UserProfile);
        var local = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
        var programFiles = Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles);
        var programData = Environment.GetFolderPath(Environment.SpecialFolder.CommonApplicationData);

        var candidates = new List<string>
        {
            Path.Combine(home, ".cargo", "bin"),
            Path.Combine(programFiles, "dotnet"),
            Path.Combine(programFiles, "nodejs"),
            Path.Combine(local, "Programs", "Python"),
            @"C:\MinGW\bin",
            @"C:\msys64\mingw64\bin",
            Path.Combine(programData, "mingw64", "bin"),
            Path.Combine(programData, "chocolatey", "bin"),
            @"C:\xampp\php",
            @"C:\php",
            Path.Combine(programFiles, "PHP"),
        };

        foreach (var dir in candidates)
        {
            try
            {
                var direct = Path.Combine(dir, exe);
                if (File.Exists(direct))
                    return direct;
            }
            catch
            {
                // Ignore paths that do not exist or cannot be combined.
            }
        }

        // Python and JDK install into a versioned folder: <root>\Python312\python.exe
        foreach (var root in new[] { Path.Combine(local, "Programs", "Python"), programFiles })
        {
            var hit = SearchOneLevelDeep(root, exe);
            if (hit is not null)
                return hit;
        }

        return null;
    }

    /// <summary>Looks for root\*\relative (one versioned folder deep).</summary>
    private static string? SearchOneLevelDeep(string root, string relative)
    {
        try
        {
            if (!Directory.Exists(root))
                return null;

            foreach (var child in Directory.EnumerateDirectories(root))
            {
                var candidate = Path.Combine(child, relative);
                if (File.Exists(candidate))
                    return candidate;
            }
        }
        catch
        {
            // A folder we cannot read is a folder we cannot use.
        }

        return null;
    }
}
