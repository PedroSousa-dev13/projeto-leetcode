using CodeQuest.Models;
using CodeQuest.Services;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Runs every problem's bundled reference solution against its own test cases -
/// the same check the "--verify" mode performs, now available inside the suite.
/// Languages without a local runtime are skipped (reported, not failed).
///
/// É o teste que domina a duração da suite: 485 problemas x 6 linguagens. As
/// expectativas dos casos ocultos passam por <see cref="DerivedExpectationCache"/>:
/// a derivacao (que corria a referencia uma segunda vez) fica em ficheiro e só
/// volta a correr quando o conteudo muda. Fica marcado como "Slow" para o ciclo
/// local poder saltá-lo com <c>dotnet test --filter "Category!=Slow"</c> — o CI
/// corre tudo.
/// </summary>
[Trait("Category", "Slow")]
public class ReferenceSolutionTests
{
    [Fact]
    public async Task Reference_solutions_pass_their_own_tests()
    {
        var detector = new RuntimeDetector();
        var runner = new LocalCodeRunner(detector);
        var resolver = new DerivedExpectationCache(new TestCaseResolver(runner));
        var catalog = new LevelCatalog();

        var failures = new List<string>();
        var gate = new object();
        int passed = 0, skipped = 0;

        // Um item de trabalho por problema: a paralelização é ao nível do
        // problema, não da linguagem — senão o caminho crítico seria a linguagem
        // mais lenta (o C#, cujo build de projecto temporário domina). Cada run
        // usa a sua própria pasta temporária e resolver e cache são thread-safe.
        // Grau adaptativo: metade dos núcleos em máquinas com folga; 1 (em série)
        // em máquinas pequenas — nos 2 núcleos do CI a disputa fazia derivações
        // falharem por timeout e o teste lento ficava intermitente, que é pior
        // do que lento.
        var work = new List<(CodingLanguage Language, Problem Problem)>();
        foreach (var language in Enum.GetValues<CodingLanguage>())
        {
            if (!detector.IsAvailable(language))
            {
                skipped += catalog.Get(language).Levels.Sum(l => l.Problems.Count);
                continue;
            }

            foreach (var problem in catalog.Get(language).Levels.SelectMany(l => l.Problems))
                work.Add((language, problem));
        }

        var options = new ParallelOptions
        {
            MaxDegreeOfParallelism =
            Environment.ProcessorCount >= 8 ? Environment.ProcessorCount / 2 : 1,
        };

        await Parallel.ForEachAsync(work, options, async (item, ct) =>
        {
            var (language, problem) = item;

            Assert.False(string.IsNullOrWhiteSpace(problem.ReferenceSolution),
                $"{problem.Id} has no reference solution");

            // Hidden cases carry no expectation: derive it from the reference first.
            var cases = await resolver.ResolveAsync(language, problem, ct);
            Assert.DoesNotContain(cases, c => c.NeedsDerivation);

            var result = await runner.RunAsync(language, problem.ReferenceSolution!, cases, ct);
            if (result.AllPassed) Interlocked.Increment(ref passed);
            else
            {
                lock (gate)
                    failures.Add($"{problem.Id} [{language.Slug()}] status={result.Status} :: {result.ErrorOutput}");
            }
        });

        resolver.Flush();

        Assert.True(failures.Count == 0,
            $"{failures.Count} reference solution(s) failed:{Environment.NewLine}{string.Join(Environment.NewLine, failures)}");
        Assert.True(passed > 0, "no reference solution was executed (no runtime available?)");
    }
}