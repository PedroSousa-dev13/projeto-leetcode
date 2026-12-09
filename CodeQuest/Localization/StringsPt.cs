namespace CodeQuest.Localization;

/// <summary>Português (pt-PT). Chaves iguais às de <see cref="StringsEn"/>.</summary>
public static class StringsPt
{
    public static readonly IReadOnlyDictionary<string, string> Table =
        new Dictionary<string, string>(StringComparer.Ordinal)
        {
            // ---- comum ----
            ["CommonLevel"] = "NÍVEL",
            ["CommonXp"] = "XP",
            ["CommonModules"] = "módulos",
            ["CommonBackToLanguages"] = "← Todas as linguagens",
            ["CommonRuntimeMissing"] = "runtime em falta",

            // ---- shell ----
            ["ShellTagline"] = "aprende a programar a jogar",
            ["ShellMinimize"] = "Minimizar",
            ["ShellMaximize"] = "Maximizar ou restaurar",
            ["ShellClose"] = "Fechar",
            ["ShellOpenPalette"] = "Abrir a command palette",
            ["ShellNavHome"] = "Início",
            ["ShellNavLearn"] = "Aprender",
            ["ShellNavExercises"] = "Exercícios",
            ["ShellNavQuizzes"] = "Quizzes",
            ["ShellNavStats"] = "Estatísticas",
            ["ShellNavSettings"] = "Definições",
            ["ShellSeeStats"] = "Ver estatísticas",
            ["ShellPlayerStats"] = "Estatísticas do jogador",
            ["ShellPaletteHint"] = "Enter abre · Esc fecha · ↑↓ escolhe",
            ["ShellLevelUp"] = "Subiste de nível!",

            // ---- início ----
            ["HomeGreeting"] = "Bem-vindo de volta",
            ["HomeSubtitle"] = "Resolve exercícios, passa quizzes, ganha XP e mantém a streak. Tudo corre offline na tua máquina.",
            ["HomeXpTotal"] = "XP TOTAL",
            ["HomeContinue"] = "CONTINUAR",
            ["HomeOnboardingTitle"] = "Bem-vindo ao CodeQuest",
            ["HomeOnboardingSubtitle"] = "Aprende a programar a jogar. Três passos e estás dentro.",
            ["HomeStep1Title"] = "Escolhe uma linguagem",
            ["HomeStep1Text"] = "Python, Java, C# ou C++ - a mesma teoria, sintaxe na tua linguagem.",
            ["HomeStep2Title"] = "Faz um exercício",
            ["HomeStep2Text"] = "Escreve código de verdade e corre-o contra testes escondidos.",
            ["HomeStep3Title"] = "Passa o quiz",
            ["HomeStep3Text"] = "30 perguntas por módulo, 80% para passar. Desbloqueias o nível seguinte.",
            ["HomeStart"] = "Começar agora →",
            ["HomeNextAchievement"] = "PRÓXIMA CONQUISTA",
            ["HomeLast7Days"] = "ÚLTIMOS 7 DIAS",
            ["HomeLast7DaysHint"] = "Cada ponto é um dia com atividade; o anel marca hoje.",
            ["HomeExploreLanguages"] = "EXPLORAR LINGUAGENS",

            // ---- estatísticas: aparência e idioma ----
            ["StatsAppearance"] = "APARÊNCIA",
            ["StatsTheme"] = "Tema",
            ["StatsThemeHint"] = "O claro tem as mesmas secções, com fundos de papel.",
            ["StatsThemeDark"] = "Escuro",
            ["StatsThemeLight"] = "Claro",
            ["StatsAccent"] = "Cor de destaque",
            ["StatsAccentCurrent"] = "Atual: {0}",
            ["StatsLanguage"] = "Idioma",
            ["StatsLanguageHint"] = "A interface muda; os enunciados ficam em inglês.",
            ["StatsAccentApplied"] = "Cor de destaque aplicada.",
            ["StatsLanguageApplied"] = "Idioma aplicado.",
            ["StatsThemeLightApplied"] = "Tema claro aplicado.",
            ["StatsThemeDarkApplied"] = "Tema escuro aplicado.",
        };
}
