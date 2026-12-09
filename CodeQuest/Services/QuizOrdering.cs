using System.Text.RegularExpressions;

namespace CodeQuest.Services;

/// <summary>
/// Ordena as perguntas de teoria para que a mesma ideia não apareça duas vezes
/// seguidas. O quiz é conteúdo gerado em série e as variantes ficam encostadas no
/// JSON (cinco perguntas "Hello, X" seguidas); responder a 30 perguntas quando só
/// 18 ideias distintas estão em jogo é a queixa que isto resolve — sem tocar em
/// uma única linha de conteúdo.
///
/// A "família" de uma pergunta é o enunciado sem os literais entre aspas e sem os
/// números: é o que sobra quando se retira aquilo que varia entre variantes.
/// </summary>
public static class QuizOrdering
{
    private static readonly Regex Quoted = new("\"[^\"]*\"|'[^']*'", RegexOptions.Compiled);
    private static readonly Regex Numbers = new(@"\d+(?:\.\d+)?", RegexOptions.Compiled);
    private static readonly Regex Spaces = new(@"\s+", RegexOptions.Compiled);

    /// <summary>
    /// Assinatura da ideia por trás do enunciado. <c>name = "Anna"</c> e
    /// <c>name = "Bruno"</c> passam a ser a mesma família, para serem espaçadas em
    /// vez de perguntadas uma a seguir à outra.
    /// </summary>
    public static string FamilyOf(string? prompt)
    {
        if (string.IsNullOrWhiteSpace(prompt))
            return string.Empty;

        var text = Quoted.Replace(prompt, string.Empty);
        text = Numbers.Replace(text, string.Empty);
        return Spaces.Replace(text, " ").Trim().ToLowerInvariant();
    }

    /// <summary>
    /// Reordena <paramref name="items"/> de modo a que vizinhos nunca partilhem a
    /// família: em cada passo sai a família com mais itens por gastar que não seja
    /// a anterior. É o guloso clássico e chega a zero adjacências desde que a maior
    /// família não passe de metade dos itens.
    ///
    /// <paramref name="seed"/> embaralha a ordem dentro de cada família e os
    /// desempates, para que uma segunda tentativa não repita a primeira.
    /// </summary>
    public static List<T> Interleave<T>(IReadOnlyList<T> items, Func<T, string> familyOf, int seed)
    {
        ArgumentNullException.ThrowIfNull(items);
        ArgumentNullException.ThrowIfNull(familyOf);

        var result = new List<T>(items.Count);
        if (items.Count == 0)
            return result;

        var rng = new Random(seed);

        // família -> itens por gastar, e a ordem de desempate (embaralhada)
        var pools = new Dictionary<string, List<T>>(StringComparer.Ordinal);
        var rank = new Dictionary<string, int>(StringComparer.Ordinal);
        var families = new List<string>();

        foreach (var item in items)
        {
            var family = familyOf(item) ?? string.Empty;
            if (!pools.TryGetValue(family, out var pool))
            {
                pool = [];
                pools[family] = pool;
                families.Add(family);
            }

            pool.Add(item);
        }

        Shuffle(families, rng);
        for (var i = 0; i < families.Count; i++)
        {
            rank[families[i]] = i;
            Shuffle(pools[families[i]], rng);
        }

        var pending = families.Count;
        string? previous = null;

        while (pending > 0)
        {
            string? pick = null;
            var best = -1;

            foreach (var family in families)
            {
                var count = pools[family].Count;
                if (count == 0)
                    continue;
                // nunca repetir a família anterior, a não ser que seja a única que resta
                if (family == previous && pending > 1)
                    continue;

                if (count > best || (count == best && pick is not null && rank[family] < rank[pick]))
                {
                    best = count;
                    pick = family;
                }
            }

            // só a família anterior resta: a adjacência é inevitável (conteúdo muito
            // desequilibrado), mas não se perde nenhuma pergunta
            pick ??= families.First(f => pools[f].Count > 0);

            var chosen = pools[pick];
            result.Add(chosen[0]);
            chosen.RemoveAt(0);
            previous = pick;

            if (chosen.Count == 0)
                pending--;
        }

        return result;
    }

    /// <summary>Número de pares vizinhos que partilham a família (0 = ideal).</summary>
    public static int AdjacentPairs<T>(IReadOnlyList<T> items, Func<T, string> familyOf)
    {
        var adjacent = 0;
        for (var i = 1; i < items.Count; i++)
        {
            if (familyOf(items[i]) == familyOf(items[i - 1]))
                adjacent++;
        }

        return adjacent;
    }

    private static void Shuffle<T>(IList<T> list, Random rng)
    {
        for (var i = list.Count - 1; i > 0; i--)
        {
            var j = rng.Next(i + 1);
            (list[i], list[j]) = (list[j], list[i]);
        }
    }
}
