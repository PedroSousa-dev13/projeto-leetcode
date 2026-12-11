using System.Collections.Concurrent;
using CodeQuest.Models;

namespace CodeQuest.Services;

/// <summary>
/// Fills in the expectation of hidden test cases by running the problem's own reference
/// solution. The expectation never travels in the content JSON, so a player cannot read
/// the answer out of the file, and a big case costs one line of input instead of a page of output.
/// </summary>
public interface ITestCaseResolver
{
    /// <summary>
    /// Returns the problem's cases with every hidden expectation resolved. Cases that need no
    /// derivation come back untouched; the result is cached per language and problem.
    /// </summary>
    Task<IReadOnlyList<TestCase>> ResolveAsync(CodingLanguage language, Problem problem, CancellationToken ct = default);
}

public sealed class TestCaseResolver(ICodeRunner runner) : ITestCaseResolver
{
    // Concorrente: um resolver partilhado serve corridas em paralelo por linguagem
    // (o teste lento corre as seis linguagens ao mesmo tempo).
    private readonly ConcurrentDictionary<string, IReadOnlyList<TestCase>> _cache = new();

    public async Task<IReadOnlyList<TestCase>> ResolveAsync(
        CodingLanguage language, Problem problem, CancellationToken ct = default)
    {
        if (!problem.TestCases.Any(t => t.NeedsDerivation))
            return problem.TestCases;

        var key = $"{language.Slug()}|{problem.Id}";
        if (_cache.TryGetValue(key, out var cached))
            return cached;

        // Without a reference there is nothing to derive from. Returning the cases unresolved is
        // deliberate: the runner refuses to judge them, so a missing expectation can never pass.
        if (string.IsNullOrWhiteSpace(problem.ReferenceSolution))
            return problem.TestCases;

        var hidden = problem.TestCases.Where(t => t.NeedsDerivation).ToList();

        // A sonda corre a referencia com uma expectativa vazia: nao interessa se "passa",
        // interessa o que o programa escreve. Sem isto o guarda do judge recusava a corrida.
        var probes = hidden.Select(t => t with { ExpectedOutput = "" }).ToList();
        var reference = await runner.RunAsync(language, problem.ReferenceSolution, probes, ct);

        if (reference.Status is RunStatus.CompileError or RunStatus.RuntimeError
            or RunStatus.Timeout or RunStatus.RuntimeMissing)
            return problem.TestCases;

        if (reference.Results.Count != hidden.Count)
            return problem.TestCases;

        var derived = reference.Results.Select(r => r.ActualOutput).ToList();
        var resolved = new List<TestCase>(problem.TestCases.Count);
        var cursor = 0;

        foreach (var test in problem.TestCases)
        {
            resolved.Add(test.NeedsDerivation
                ? test with { ExpectedOutput = derived[cursor++] }
                : test);
        }

        _cache[key] = resolved;
        return resolved;
    }
}
