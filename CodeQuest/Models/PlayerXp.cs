using CodeQuest.Localization;

namespace CodeQuest.Models;

/// <summary>
/// Leitura do XP para os cabeçalhos das páginas (Início e Estatísticas).
/// Existe porque os bindings por <c>RelativeSource AncestorType</c> dentro das vistas
/// de página falham: as vistas são construídas (e os bindings ligados) antes de entrarem
/// no <c>Frame</c>, e o WPF resolve o antepassado nesse instante — sem antepassado, o
/// binding fica vazio para sempre.
/// </summary>
public readonly record struct PlayerXp(int Level, int TotalXp, int IntoLevel, int Span, string ProgressText)
{
    public static PlayerXp From(UserProgress progress)
    {
        int baseXp = UserProgress.XpForNextLevel(progress.PlayerLevel - 1);
        int nextXp = UserProgress.XpForNextLevel(progress.PlayerLevel);
        int span = Math.Max(1, nextXp - baseXp);
        int into = Math.Clamp(progress.TotalXp - baseXp, 0, span);
        return new PlayerXp(
            progress.PlayerLevel,
            progress.TotalXp,
            into,
            span,
            LocalizationService.Format(
                "XpProgress", progress.TotalXp, span - into, progress.PlayerLevel + 1));
    }
}
