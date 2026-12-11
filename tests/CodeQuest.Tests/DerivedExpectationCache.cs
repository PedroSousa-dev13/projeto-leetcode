using System.Security.Cryptography;
using System.Text;
using System.Text.Json;
using CodeQuest.Models;
using CodeQuest.Services;

namespace CodeQuest.Tests;

/// <summary>
/// Persistent expectation cache for the derived (hidden) test cases.
///
/// The suite used to pay two executions per problem: one to derive the hidden
/// expectations from the reference solution and one to verify it. This wrapper
/// remembers the derived expectations in a JSON file next to the test assembly,
/// keyed by a hash of everything that determines them (language, problem id,
/// reference solution and the hidden inputs), so a content change invalidates
/// the entry automatically and the second run of the suite only verifies.
///
/// The cache only ever holds derived data: a miss re-derives, a corrupt file
/// is discarded, and an unwritable location degrades to in-memory caching.
/// </summary>
public sealed class DerivedExpectationCache
{
    private static readonly JsonSerializerOptions JsonOptions = new()
    {
        WriteIndented = false,
    };

    private readonly ITestCaseResolver _inner;
    private readonly string _path;
    private readonly object _gate = new();
    private Dictionary<string, string[]> _entries = [];
    private bool _loaded;
    private bool _dirty;

    public DerivedExpectationCache(ITestCaseResolver inner, string? path = null)
    {
        _inner = inner;
        _path = path ?? Path.Combine(AppContext.BaseDirectory, "expectation-cache.json");
    }

    /// <summary>How many entries the file currently holds (diagnostics for tests).</summary>
    public int EntryCount
    {
        get
        {
            lock (_gate)
            {
                Load();
                return _entries.Count;
            }
        }
    }

    public async Task<IReadOnlyList<TestCase>> ResolveAsync(
        CodingLanguage language, Problem problem, CancellationToken ct = default)
    {
        var hidden = problem.TestCases.Where(t => t.NeedsDerivation).ToList();
        if (hidden.Count == 0)
            return problem.TestCases;

        var key = KeyFor(language, problem, hidden);

        lock (_gate)
        {
            Load();
            if (_entries.TryGetValue(key, out var cached) && cached.Length == hidden.Count)
                return Merge(problem.TestCases, hidden, cached);
        }

        var resolved = await _inner.ResolveAsync(language, problem, ct);

        // Sem referencia ou sem runtime o resolver devolve os casos por derivar:
        // nao ha nada que mereca ser guardado.
        if (resolved.Any(t => t.NeedsDerivation))
            return resolved;

        var derived = new string[hidden.Count];
        for (int i = 0, cursor = 0; i < resolved.Count && cursor < derived.Length; i++)
        {
            // resolved conserva a ordem e o numero de casos do problema: os que
            // eram ocultos sao, um a um, os que agora trazem expectativa derivada.
            if (problem.TestCases[i].NeedsDerivation)
                derived[cursor++] = resolved[i].ExpectedOutput ?? "";
        }

        lock (_gate)
        {
            _entries[key] = derived;
            _dirty = true;
            Save();
        }

        return resolved;
    }

    /// <summary>
    /// Persiste o que ficou por escrever (o Save por derivacao ja cobre o
    /// normal; existe para uma corrida em paralelo poder forçar o flush no
    /// fim sem depender da ultima derivacao ter sido a que escreveu).
    /// </summary>
    public void Flush()
    {
        lock (_gate)
            Save();
    }

    /// <summary>Folds the cached expectations back into the problem's own cases.</summary>
    private static IReadOnlyList<TestCase> Merge(
        IReadOnlyList<TestCase> cases, List<TestCase> hidden, string[] cached)
    {
        var merged = new List<TestCase>(cases.Count);
        var cursor = 0;
        foreach (var test in cases)
        {
            merged.Add(test.NeedsDerivation
                ? test with { ExpectedOutput = cached[cursor++] }
                : test);
        }

        return merged;
    }

    private static string KeyFor(CodingLanguage language, Problem problem, List<TestCase> hidden)
    {
        var payload = string.Join('\n',
            language.Slug(),
            problem.Id,
            problem.ReferenceSolution ?? "",
            string.Join('\n', hidden.Select(t => t.Input)));
        var hash = SHA256.HashData(Encoding.UTF8.GetBytes(payload));
        return $"{language.Slug()}|{problem.Id}|{Convert.ToHexString(hash)[..16]}";
    }

    private void Load()
    {
        if (_loaded)
            return;
        _loaded = true;
        try
        {
            if (!File.Exists(_path))
                return;
            var json = File.ReadAllText(_path);
            _entries = JsonSerializer.Deserialize<Dictionary<string, string[]>>(json) ?? [];
        }
        catch (Exception)
        {
            // ficheiro ausente, corrompido ou de outra versao: comeca vazio
            _entries = [];
        }
    }

    private void Save()
    {
        if (!_dirty)
            return;
        try
        {
            var json = JsonSerializer.Serialize(_entries, JsonOptions);
            var temp = _path + ".tmp";
            File.WriteAllText(temp, json);
            File.Move(temp, _path, overwrite: true);
            _dirty = false;
        }
        catch (IOException)
        {
            // disco cheito ou ficheiro bloqueado: o pior caso e um miss amanha
        }
    }
}