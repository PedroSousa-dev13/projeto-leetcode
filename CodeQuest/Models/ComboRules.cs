using CodeQuest.Localization;

namespace CodeQuest.Models;

/// <summary>
/// Combo do quiz de teoria: a cada respostas certas seguidas o jogador ganha XP
/// extra; um erro reinicia a sequência. A chave do bónus inclui o marco da
/// sequência, para que o mesmo par (pergunta, marco) só pague uma vez - o mesmo
/// mecanismo de "XP único por questão" que o <see cref="IProgressStore"/> já tem.
/// </summary>
public static class ComboRules
{
    /// <summary>Quantas respostas certas seguidas valem um bónus.</summary>
    public const int Milestone = 5;

    /// <summary>XP do bónus por marco atingido.</summary>
    public const int BonusXp = 25;

    /// <summary>
    /// Chave de XP para o marco atingido com esta sequência, ou null se a
    /// sequência não fechou um marco.
    /// </summary>
    public static string? MilestoneKey(string questionId, int streak) =>
        streak > 0 && streak % Milestone == 0 ? $"{questionId}#combo{streak / Milestone}" : null;

    /// <summary>XP a pagar por esta sequência (0 quando não fecha marco).</summary>
    public static int BonusFor(int streak) =>
        streak > 0 && streak % Milestone == 0 ? BonusXp : 0;

    /// <summary>Texto do feedback quando a sequência fecha um marco.</summary>
    public static string MilestoneText(int streak) =>
        LocalizationService.Format("ComboMilestone", streak, BonusXp);
}