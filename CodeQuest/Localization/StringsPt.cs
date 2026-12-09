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
            ["RuntimeMissingPython"] = "O Python não está instalado ou não está no PATH. Instala o Python 3 de python.org e confirma que 'python' funciona no terminal.",
            ["RuntimeMissingJava"] = "O JDK não está instalado ou não está no PATH. Instala um JDK (ex.: Temurin 17+) e confirma que 'javac' e 'java' funcionam no terminal.",
            ["RuntimeMissingCSharp"] = "O SDK .NET não está instalado ou não está no PATH. Instala o SDK .NET 8+ de dotnet.microsoft.com e confirma que 'dotnet' funciona no terminal.",
            ["RuntimeMissingCpp"] = "Não foi encontrado um compilador de C++. Instala o MinGW-w64 (g++) ou o Visual Studio com a carga de trabalho 'Desenvolvimento para Desktop com C++', e garante que o compilador está no PATH.",
            ["RuntimeMissingRust"] = "O compilador Rust não está no PATH. Instala o rustup em rustup.rs e confirma que 'rustc --version' funciona no terminal.",
            ["RuntimeMissingGeneric"] = "O runtime necessário não está instalado.",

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

            // ---- quiz: ritmo por blocos e revisita ----
            ["QuizBlockProgress"] = "Bloco {0} · {1}/{2}",
            ["QuizRevisitProgress"] = "Bloco {0} · revisão {1}/{2}",
            ["QuizBlock1"] = "Aquecimento",
            ["QuizBlock2"] = "Aplicação",
            ["QuizBlock3"] = "Fecho",
            ["QuizBlockIntro1"] = "Vamos aquecer: sem pressa, só para entrar no ritmo.",
            ["QuizBlockIntro2"] = "Agora prevê o resultado sem correr o código.",
            ["QuizBlockIntro3"] = "Fecha com o que ficou: estas últimas contam para a média.",
            ["QuizBlockSummary"] = "Bloco {0} fechado: {1} de {2} certas em {3} s.",
            ["QuizRevisitResult"] = "{0} de {1} revisões corrigidas.",
            ["QuizRevisitIntro"] = "Estas voltaram porque falhaste — segunda chance, sem XP.",
            ["QuizWrongTone"] = "Não — e é aqui que muita gente tropeça.",
            ["QuizCorrectTone"] = "Certo!",
        };
}
