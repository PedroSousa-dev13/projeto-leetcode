using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// The expectation cache must be invisible: resolving through it gives exactly
/// what a fresh derivation gives, it survives a new instance (the file, not the
/// memory), and it never serves a stale expectation when the content changes.
/// </summary>
public sealed class DerivedExpectationCacheTests
{
    /// <summary>Deriva uma expectativa deterministicamente a partir do codigo e da entrada.</summary>
    private sealed class FakeRunner : ICodeRunner
    {
        public int Calls { get; private set; }

        public Task<RunResult> RunAsync(
            CodingLanguage language, string code, IReadOnlyList<TestCase> testCases, CancellationToken ct = default)
        {
            Calls++;
            var results = testCases
                .Select(t => new TestCaseResult(t, false, $"out({code.Length}:{t.Input})", null))
                .ToList();
            return Task.FromResult(new RunResult(RunStatus.Failed, results, null));
        }
    }

    /// <summary>Nunca pode ser chamado: um hit no ficheiro nao pode correr a referencia.</summary>
    private sealed class ExplodingRunner : ICodeRunner
    {
        public Task<RunResult> RunAsync(
            CodingLanguage language, string code, IReadOnlyList<TestCase> testCases, CancellationToken ct = default)
            => throw new InvalidOperationException("a cache em ficheiro devia ter acertado");
    }

    private static Problem TwoHiddenCases(string? reference = "print(input())") => new(
        "cache-test-1",
        "Cache",
        "descrição",
        "starter",
        10,
        [new TestCase("abc", "visible-answer"),
         new TestCase("xyz", null, Hidden: true),
         new TestCase("klm", null, Hidden: true)],
        [],
        reference);

    private static string CachePath(string name) =>
        Path.Combine(Path.GetTempPath(), "cq-expectation-cache-" + name + ".json");

    private static IReadOnlyList<TestCase> ExpectationsOf(IReadOnlyList<TestCase> cases) =>
        cases.Where(c => c.Input is "xyz" or "klm").Select(c => c with { Hidden = false }).ToList();

    [Fact]
    public async Task A_cache_hit_returns_exactly_what_a_fresh_derivation_returns()
    {
        var path = CachePath("hit");
        if (File.Exists(path)) File.Delete(path);

        var problem = TwoHiddenCases();

        var fresh = new TestCaseResolver(new FakeRunner());
        var expected = ExpectationsOf(await fresh.ResolveAsync(CodingLanguage.Python, problem));

        var cache = new DerivedExpectationCache(new TestCaseResolver(new FakeRunner()), path);
        var resolved = await cache.ResolveAsync(CodingLanguage.Python, problem);

        Assert.Equal(expected, ExpectationsOf(resolved));
        Assert.DoesNotContain(resolved, c => c.NeedsDerivation);
        // o caso visivel nao foi tocado
        Assert.Equal("visible-answer", resolved[0].ExpectedOutput);
    }

    [Fact]
    public async Task A_second_instance_reads_the_cache_from_disk_without_running_the_reference()
    {
        var path = CachePath("disk");
        if (File.Exists(path)) File.Delete(path);

        var problem = TwoHiddenCases();

        var first = new DerivedExpectationCache(new TestCaseResolver(new FakeRunner()), path);
        var expected = ExpectationsOf(await first.ResolveAsync(CodingLanguage.Python, problem));

        var second = new DerivedExpectationCache(new TestCaseResolver(new ExplodingRunner()), path);
        var resolved = await second.ResolveAsync(CodingLanguage.Python, problem);

        Assert.Equal(expected, ExpectationsOf(resolved));
    }

    [Fact]
    public async Task A_changed_reference_solution_invalidates_the_cache_entry()
    {
        var path = CachePath("invalidate");
        if (File.Exists(path)) File.Delete(path);

        var original = TwoHiddenCases("print(input())");
        var tweaked = TwoHiddenCases("print(input()) # mais um comentario");

        // primeira execucao (processo 1): deriva com a referencia original
        var first = new DerivedExpectationCache(new TestCaseResolver(new FakeRunner()), path);
        var firstResult = await first.ResolveAsync(CodingLanguage.Python, original);

        // o conteudo mudou e a suite corre de novo: resolver novo, ficheiro o mesmo
        var second = new DerivedExpectationCache(new TestCaseResolver(new FakeRunner()), path);
        var secondResult = await second.ResolveAsync(CodingLanguage.Python, tweaked);

        Assert.NotEqual(
            ExpectationsOf(firstResult).Select(c => c.ExpectedOutput).ToArray(),
            ExpectationsOf(secondResult).Select(c => c.ExpectedOutput).ToArray());
        Assert.Equal(2, second.EntryCount);
    }

    [Fact]
    public async Task A_problem_without_hidden_cases_is_returned_untouched()
    {
        var problem = new Problem(
            "cache-test-visible", "Visivel", "descrição", "starter", 10,
            [new TestCase("abc", "abc")], [], "print('x')");

        var runner = new TestCaseResolver(new ExplodingRunner());
        var cache = new DerivedExpectationCache(runner, CachePath("visible"));

        var resolved = await cache.ResolveAsync(CodingLanguage.Python, problem);

        Assert.Same(problem.TestCases, resolved);
    }

    [Fact]
    public async Task A_corrupt_cache_file_is_discarded_not_fatal()
    {
        var path = CachePath("corrupt");
        File.WriteAllText(path, "{ isto nao e json }");

        var problem = TwoHiddenCases();
        var fresh = new TestCaseResolver(new FakeRunner());
        var expected = ExpectationsOf(await fresh.ResolveAsync(CodingLanguage.Python, problem));

        var cache = new DerivedExpectationCache(new TestCaseResolver(new FakeRunner()), path);
        var resolved = await cache.ResolveAsync(CodingLanguage.Python, problem);

        Assert.Equal(expected, ExpectationsOf(resolved));
    }

    [Fact]
    public async Task A_missing_reference_keeps_the_cases_unresolved()
    {
        var path = CachePath("noref");
        if (File.Exists(path)) File.Delete(path);

        var problem = TwoHiddenCases(reference: null);
        var cache = new DerivedExpectationCache(new TestCaseResolver(new FakeRunner()), path);

        var resolved = await cache.ResolveAsync(CodingLanguage.Python, problem);

        Assert.Contains(resolved, c => c.NeedsDerivation);
        Assert.False(File.Exists(path));
    }

[Fact]
        public async Task The_cache_and_the_real_judge_agree_on_the_shipped_catalog()
        {
            // uma amostra do catalogo real: a cache nao pode inventar expectativas
            var detector = new RuntimeDetector();
            var catalog = new LevelCatalog();
            var samples = new List<(CodingLanguage Language, Problem Problem)>();

            foreach (var language in Enum.GetValues<CodingLanguage>())
            {
                if (!detector.IsAvailable(language))
                    continue;
                foreach (var problem in catalog.Get(language).Levels.SelectMany(l => l.Problems))
                {
                    if (problem.TestCases.Any(t => t.NeedsDerivation))
                    {
                        samples.Add((language, problem));
                        break;
                    }
                }
            }

            Assert.NotEmpty(samples);

            var path = CachePath("catalog");
            if (File.Exists(path)) File.Delete(path);

            foreach (var (language, problem) in samples)
            {
                var fresh = new TestCaseResolver(new LocalCodeRunner(detector));
                var expected = await fresh.ResolveAsync(language, problem);
                Assert.DoesNotContain(expected, c => c.NeedsDerivation);

                var cache = new DerivedExpectationCache(new TestCaseResolver(new LocalCodeRunner(detector)), path);
                var cached = await cache.ResolveAsync(language, problem);

                Assert.Equal(expected, cached);
            }
        }
}