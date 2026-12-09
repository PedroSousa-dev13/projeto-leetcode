using System.Diagnostics;
using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Judge tests. Python and .NET are available on the development machine; the
/// RuntimeMissing test fakes a stripped PATH so it works everywhere.
/// </summary>
public class LocalCodeRunnerTests
{
    private static TestCase Case(string input, string expected) => new(input, expected);

    [Fact]
    public async Task Correct_solution_passes_all_tests()
    {
        var runner = new LocalCodeRunner(new RuntimeDetector());
        var result = await runner.RunAsync(
            CodingLanguage.Python,
            "print(\"Hello, Coder!\")",
            [Case("", "Hello, Coder!"), Case("", "Hello, Coder!\n")]);

        Assert.Equal(RunStatus.Passed, result.Status);
        Assert.True(result.AllPassed);
        Assert.Equal(2, result.Results.Count);
    }

    [Fact]
    public async Task Wrong_output_fails_the_affected_test()
    {
        var runner = new LocalCodeRunner(new RuntimeDetector());
        var result = await runner.RunAsync(
            CodingLanguage.Python,
            "print(\"Bye\")",
            [Case("", "Hello, Coder!")]);

        Assert.Equal(RunStatus.Failed, result.Status);
        Assert.False(result.AllPassed);
        Assert.False(result.Results[0].Passed);
    }

    [Fact]
    public async Task Reading_stdin_is_fed_to_the_program()
    {
        var runner = new LocalCodeRunner(new RuntimeDetector());
        var result = await runner.RunAsync(
            CodingLanguage.Python,
            "name = input()\nprint(\"Hi \" + name)",
            [Case("Ada", "Hi Ada"), Case("Grace", "Hi Grace")]);

        Assert.Equal(RunStatus.Passed, result.Status);
    }

    [Fact]
    public async Task Crashing_program_reports_a_runtime_error()
    {
        var runner = new LocalCodeRunner(new RuntimeDetector());
        var result = await runner.RunAsync(
            CodingLanguage.Python,
            "print(1 / 0)",
            [Case("", "1")]);

        Assert.Equal(RunStatus.RuntimeError, result.Status);
    }

    [Fact]
    public async Task Infinite_loop_times_out()
    {
        var runner = new LocalCodeRunner(new RuntimeDetector());
        var result = await runner.RunAsync(
            CodingLanguage.Python,
            "while True:\n    pass",
            [Case("", "never")]);

        Assert.Equal(RunStatus.Timeout, result.Status);
    }

    [Fact]
    public async Task Broken_csharp_reports_a_compile_error()
    {
        var runner = new LocalCodeRunner(new RuntimeDetector());
        var result = await runner.RunAsync(
            CodingLanguage.CSharp,
            "this is not C# code",
            [Case("", "whatever")]);

        Assert.Equal(RunStatus.CompileError, result.Status);
    }

    [Fact]
    public async Task Problem_without_test_cases_never_passes()
    {
        var runner = new LocalCodeRunner(new RuntimeDetector());
        var result = await runner.RunAsync(CodingLanguage.Python, "print(1)", []);

        Assert.Equal(RunStatus.Failed, result.Status);
        Assert.False(result.AllPassed);
    }

    [Fact]
    public async Task Missing_runtime_is_reported_not_crashed()
    {
        // A stripped PATH means no toolchain is found: every language must
        // answer RuntimeMissing with an install hint instead of throwing.
        var previous = Environment.GetEnvironmentVariable("PATH");
        Environment.SetEnvironmentVariable("PATH", Path.Combine(Path.GetTempPath(), "codequest-empty-path"));
        try
        {
            // Só o PATH do processo: a deteção normal também lê o registo e as pastas
            // conhecidas, o que encontraria as toolchains desta máquina.
            var runner = new LocalCodeRunner(new RuntimeDetector(includeMachineSources: false));
            foreach (var language in Enum.GetValues<CodingLanguage>())
            {
                var result = await runner.RunAsync(language, "ignored", [Case("", "x")]);
                Assert.Equal(RunStatus.RuntimeMissing, result.Status);
                Assert.False(string.IsNullOrWhiteSpace(result.ErrorOutput));
            }
        }
        finally
        {
            Environment.SetEnvironmentVariable("PATH", previous);
        }
    }

    [Fact]
    public async Task Memory_hog_is_contained_instead_of_eating_the_machine()
    {
        // The sandbox caps the process at 512 MB, so a 2 GB allocation must fail
        // fast inside the child (MemoryError / killed) rather than time out.
        var runner = new LocalCodeRunner(new RuntimeDetector());
        var result = await runner.RunAsync(
            CodingLanguage.Python,
            "x = bytearray(2_000_000_000)\nprint('allocated', len(x))",
            [Case("", "never")]);

        Assert.NotEqual(RunStatus.Passed, result.Status);
        Assert.NotEqual(RunStatus.Timeout, result.Status);
        Assert.Equal(RunStatus.RuntimeError, result.Status);
    }

    [Fact]
    public async Task Trailing_whitespace_and_line_endings_are_normalised()
    {
        var runner = new LocalCodeRunner(new RuntimeDetector());
        var result = await runner.RunAsync(
            CodingLanguage.Python,
            "print(\"hello\")",
            [Case("", "hello   \r\n\r\n")]);

        Assert.Equal(RunStatus.Passed, result.Status);
    }

    [Fact]
    public async Task Rust_code_is_compiled_with_rustc_and_run()
    {
        var detector = new RuntimeDetector();
        if (!detector.IsAvailable(CodingLanguage.Rust))
            return; // rustc is optional on the developer machine

        var runner = new LocalCodeRunner(detector);
        var result = await runner.RunAsync(
            CodingLanguage.Rust,
            "fn main() { println!(\"Hello, Coder!\"); }",
            [Case("", "Hello, Coder!")]);

        Assert.Equal(RunStatus.Passed, result.Status);
        Assert.True(result.AllPassed);
    }

    [Fact]
    public async Task Rust_compile_errors_are_reported_by_the_judge()
    {
        var detector = new RuntimeDetector();
        if (!detector.IsAvailable(CodingLanguage.Rust))
            return;

        var runner = new LocalCodeRunner(detector);
        var result = await runner.RunAsync(
            CodingLanguage.Rust,
            "fn main() { let x: i32 = \"not a number\"; println!(\"{}\", x); }",
            [Case("", "")]);

        Assert.Equal(RunStatus.CompileError, result.Status);
        Assert.Contains("mismatched types", result.ErrorOutput, StringComparison.OrdinalIgnoreCase);
    }
}