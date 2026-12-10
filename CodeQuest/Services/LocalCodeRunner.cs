using System.IO;
using System.Diagnostics;
using System.Text;
using CodeQuest.Localization;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Compiles and runs user submissions with the locally installed toolchain,
/// one isolated temp folder per run, feeding each test case via stdin and
/// comparing stdout with the expected output. Fully offline.
///
/// Containment: on Windows the run step executes inside a Job Object
/// (ProcessSandbox) with memory, CPU-time and process-count caps, plus a
/// wall-clock timeout and output limits here. Compile steps run unsandboxed
/// (they are our own toolchain, not user code).
/// </summary>
public class LocalCodeRunner(IRuntimeDetector detector) : ICodeRunner
{
    private const int TimeoutMs = 10_000;
    private const int CompileTimeoutMs = 60_000;
    private const int MaxOutputChars = 64_000;

    private sealed record PreparedRun(string FileName, string Arguments, string WorkingDirectory, string? ExtraPath = null);

    private sealed record Preparation(PreparedRun? Run, RunResult? Error);

    public async Task<RunResult> RunAsync(
        CodingLanguage language,
        string code,
        IReadOnlyList<TestCase> testCases,
        CancellationToken ct = default)
    {
        if (testCases.Count == 0)
            return new RunResult(RunStatus.Failed, [], LocalizationService.T("RunNoTestCases"));

        // A hidden case with no expectation would compare against null and pass any output at all.
        // Refusing loudly is the only safe behaviour: the caller must resolve it first.
        if (testCases.Any(t => t.NeedsDerivation))
            return new RunResult(RunStatus.Failed, [],
                LocalizationService.T("RunInternalHiddenCase"));

        if (!detector.IsAvailable(language))
            return RunResult.MissingRuntime(detector.GetMissingRuntimeMessage(language));

        var workDir = Directory.CreateDirectory(
            Path.Combine(Path.GetTempPath(), "CodeQuest", "run-" + Guid.NewGuid().ToString("N"))).FullName;

        try
        {
            var prep = await PrepareAsync(language, code, workDir, ct);
            if (prep.Error is not null)
                return prep.Error;
            var run = prep.Run!;

            var results = new List<TestCaseResult>();
            foreach (var test in testCases)
            {
                ct.ThrowIfCancellationRequested();
                var (stdOut, stdErr, exitCode, timedOut, buildError) = await ExecuteAsync(run, test.Input, TimeoutMs, sandboxed: true, ct);

                if (timedOut)
                    return new RunResult(RunStatus.Timeout, results, LocalizationService.T("RunTimeout"));

                if (buildError is not null)
                    return new RunResult(RunStatus.RuntimeError, results, buildError);

                string? error = string.IsNullOrWhiteSpace(stdErr) ? null : stdErr.Trim();
                bool passed = exitCode == 0 && Normalize(stdOut) == Normalize(test.ExpectedOutput);
                results.Add(new TestCaseResult(test, passed, stdOut, error));

                if (exitCode != 0)
                    return new RunResult(RunStatus.RuntimeError, results, error ?? LocalizationService.T("RunCrashed"));
            }

            var status = results.All(r => r.Passed) ? RunStatus.Passed : RunStatus.Failed;
            return new RunResult(status, results, null);
        }
        finally
        {
            try { Directory.Delete(workDir, recursive: true); }
            catch { /* Temp cleanup is best-effort. */ }
        }
    }

    private async Task<Preparation> PrepareAsync(CodingLanguage language, string code, string workDir, CancellationToken ct)
    {
        // compilation gets a longer budget than a single execution: a C# build
        // (restore + compile in a temp project) legitimately takes several seconds
        switch (language)
        {
            case CodingLanguage.Python:
            {
                var file = Path.Combine(workDir, language.FileName());
                await File.WriteAllTextAsync(file, code, ct);
                var py = detector.GetExecutablePath(language) is var exe && exe.Length > 0 ? exe : "python";
                return new Preparation(new PreparedRun(py, Quote(file), workDir), null);
            }

            case CodingLanguage.Java:
            {
                var file = Path.Combine(workDir, "Main.java");
                await File.WriteAllTextAsync(file, code, ct);
                var javac = detector.GetExecutablePath(language);
                var compile = await ExecuteAsync(new PreparedRun(javac, Quote(file), workDir), "", CompileTimeoutMs, sandboxed: false, ct);
                if (compile.ExitCode != 0)
                    return CompileFailed(compile.StdErr);
                var java = Path.Combine(Path.GetDirectoryName(javac)!, "java.exe");
                return new Preparation(new PreparedRun(java, $"-cp {Quote(workDir)} Main", workDir), null);
            }

            case CodingLanguage.CSharp:
            {
                await File.WriteAllTextAsync(Path.Combine(workDir, "Program.cs"), code, ct);
                await File.WriteAllTextAsync(Path.Combine(workDir, "App.csproj"), """
                    <Project Sdk="Microsoft.NET.Sdk">
                      <PropertyGroup>
                        <OutputType>Exe</OutputType>
                        <TargetFramework>net8.0</TargetFramework>
                        <ImplicitUsings>enable</ImplicitUsings>
                        <AssemblyName>App</AssemblyName>
                      </PropertyGroup>
                    </Project>
                    """, ct);
                var dotnet = detector.GetExecutablePath(language);
                var build = await ExecuteAsync(
                    new PreparedRun(dotnet, $"build {Quote(Path.Combine(workDir, "App.csproj"))} -c Debug --nologo -v q", workDir), "", CompileTimeoutMs, sandboxed: false, ct);
                if (build.ExitCode != 0)
                    return CompileFailed(build.StdErr);
                var dll = Path.Combine(workDir, "bin", "Debug", "net8.0", "App.dll");
                return new Preparation(new PreparedRun(dotnet, $"exec {Quote(dll)}", workDir), null);
            }

            case CodingLanguage.Cpp:
            {
                var file = Path.Combine(workDir, "main.cpp");
                await File.WriteAllTextAsync(file, code, ct);
                var gpp = detector.GetExecutablePath(language);
                var exe = Path.Combine(workDir, "main.exe");
                var compile = await ExecuteAsync(new PreparedRun(gpp, $"{Quote(file)} -o {Quote(exe)}", workDir), "", CompileTimeoutMs, sandboxed: false, ct);
                if (compile.ExitCode != 0)
                    return CompileFailed(compile.StdErr);

                // MinGW links against libstdc++-6.dll and friends, which live next to the
                // compiler. If g++ was found outside the PATH, the produced exe cannot start
                // unless that folder is added for the run.
                return new Preparation(new PreparedRun(exe, "", workDir, Path.GetDirectoryName(gpp)), null);
            }

            case CodingLanguage.Rust:
            {
                var file = Path.Combine(workDir, "main.rs");
                await File.WriteAllTextAsync(file, code, ct);
                var rustc = detector.GetExecutablePath(language);
                var exe = Path.Combine(workDir, "main.exe");
                // Erros e avisos do rustc vão para stderr; o stdout fica livre para o programa.
                var compile = await ExecuteAsync(
                    new PreparedRun(rustc, $"--edition 2021 -O {Quote(file)} -o {Quote(exe)}", workDir),
                    "", CompileTimeoutMs, sandboxed: false, ct);
                if (compile.ExitCode != 0)
                    return CompileFailed(compile.StdErr);
                return new Preparation(new PreparedRun(exe, "", workDir), null);
            }

            case CodingLanguage.Php:
            {
                // PHP nao compila: o interpretador le o ficheiro e corre-o. A pasta do
                // php.exe entra no PATH do run para o binario encontrar as suas DLLs
                // quando o XAMPP ou o Laragon o instalam fora do PATH.
                var file = Path.Combine(workDir, language.FileName());
                await File.WriteAllTextAsync(file, code, ct);
                var php = detector.GetExecutablePath(language);
                return new Preparation(
                    new PreparedRun(php, Quote(file), workDir, Path.GetDirectoryName(php)), null);
            }

            default:
                return new Preparation(null, RunResult.MissingRuntime(LocalizationService.T("RunUnsupportedLanguage")));
        }
    }

    private static Preparation CompileFailed(string stderr) =>
        new(null, new RunResult(RunStatus.CompileError, [],
            string.IsNullOrWhiteSpace(stderr) ? LocalizationService.T("RunCompileFailed") : stderr.Trim()));

    private static async Task<(string StdOut, string StdErr, int ExitCode, bool TimedOut, string? BuildError)> ExecuteAsync(
        PreparedRun run, string input, int timeoutMs, bool sandboxed, CancellationToken ct)
    {
        try
        {
            var psi = new ProcessStartInfo
            {
                FileName = run.FileName,
                Arguments = run.Arguments,
                WorkingDirectory = run.WorkingDirectory,
                RedirectStandardInput = true,
                RedirectStandardOutput = true,
                RedirectStandardError = true,
                UseShellExecute = false,
                CreateNoWindow = true
            };

            if (!string.IsNullOrWhiteSpace(run.ExtraPath))
            {
                // O executável precisa de encontrar as DLLs da toolchain mesmo quando ela
                // não está no PATH do processo (deteção por pasta conhecida).
                var current = psi.Environment.TryGetValue("PATH", out var existing) ? existing : "";
                psi.Environment["PATH"] = run.ExtraPath + Path.PathSeparator + current;
            }

            using var proc = new Process { StartInfo = psi };
            var outBuffer = new StringBuilder();
            var errBuffer = new StringBuilder();
            proc.OutputDataReceived += (_, e) => { if (e.Data is not null) Append(outBuffer, e.Data); };
            proc.ErrorDataReceived += (_, e) => { if (e.Data is not null) Append(errBuffer, e.Data); };

            if (!proc.Start())
            {
                var startFailed = LocalizationService.T("RunStartFailed");
                return ("", startFailed, -1, false, startFailed);
            }

            // Jail the submission (memory, CPU, process count). Compile steps run
            // outside the sandbox: they are our own toolchain, not user code.
            using var sandbox = sandboxed ? ProcessSandbox.TryCreate(proc) : null;

            proc.BeginOutputReadLine();
            proc.BeginErrorReadLine();

            await proc.StandardInput.WriteAsync(input);
            proc.StandardInput.Close();

            using var timeoutCts = CancellationTokenSource.CreateLinkedTokenSource(ct);
            timeoutCts.CancelAfter(timeoutMs);

            try
            {
                await proc.WaitForExitAsync(timeoutCts.Token);
            }
            catch (OperationCanceledException)
            {
                if (sandbox is not null)
                {
                    sandbox.Terminate(); // kills the whole job tree in one call
                }
                else
                {
                    try { proc.Kill(entireProcessTree: true); } catch { /* Already dead. */ }
                }
                return (outBuffer.ToString(), LocalizationService.T("RunExecutionTimeout"), -1, true, null);
            }

            return (outBuffer.ToString(), errBuffer.ToString(), proc.ExitCode, false, null);
        }
        catch (Exception ex)
        {
            return (string.Empty, ex.Message, -1, false,
                LocalizationService.Format("RunStartError", ex.Message));
        }
    }

    private static void Append(StringBuilder sb, string line)
    {
        if (sb.Length + line.Length + 1 > MaxOutputChars)
            sb.AppendLine(LocalizationService.T("RunOutputTruncated"));
        else
            sb.AppendLine(line);
    }

    /// <summary>Trims trailing whitespace and trailing empty lines so judging is stable.</summary>
    private static string Normalize(string? text)
    {
        if (string.IsNullOrEmpty(text))
            return string.Empty;

        var lines = text.Replace("\r\n", "\n").Split('\n').Select(l => l.TrimEnd()).ToList();
        while (lines.Count > 0 && lines[^1].Length == 0)
            lines.RemoveAt(lines.Count - 1);
        return string.Join('\n', lines);
    }

    private static string Quote(string path) => $"\"{path}\"";
}
