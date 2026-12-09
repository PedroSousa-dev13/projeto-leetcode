namespace CodeQuest.Localization;

/// <summary>English (en). Chaves iguais às de <see cref="StringsPt"/>.</summary>
public static class StringsEn
{
    public static readonly IReadOnlyDictionary<string, string> Table =
        new Dictionary<string, string>(StringComparer.Ordinal)
        {
            // ---- common ----
            ["CommonLevel"] = "LEVEL",
            ["CommonXp"] = "XP",
            ["CommonModules"] = "modules",
            ["CommonBackToLanguages"] = "← All languages",
            ["CommonRuntimeMissing"] = "runtime missing",

            // ---- shell ----
            ["ShellTagline"] = "learn to code by playing",
            ["ShellMinimize"] = "Minimize",
            ["ShellMaximize"] = "Maximize or restore",
            ["ShellClose"] = "Close",
            ["ShellOpenPalette"] = "Open the command palette",
            ["ShellNavHome"] = "Home",
            ["ShellNavLearn"] = "Learn",
            ["ShellNavExercises"] = "Exercises",
            ["ShellNavQuizzes"] = "Quizzes",
            ["ShellNavStats"] = "Stats",
            ["ShellNavSettings"] = "Settings",
            ["ShellSeeStats"] = "See your stats",
            ["ShellPlayerStats"] = "Player stats",
            ["ShellPaletteHint"] = "Enter opens · Esc closes · ↑↓ selects",
            ["ShellLevelUp"] = "Level up!",

            // ---- home ----
            ["HomeGreeting"] = "Welcome back",
            ["HomeSubtitle"] = "Solve exercises, pass quizzes, earn XP and keep the streak. Everything runs offline on your machine.",
            ["HomeXpTotal"] = "TOTAL XP",
            ["HomeContinue"] = "CONTINUE",
            ["HomeOnboardingTitle"] = "Welcome to CodeQuest",
            ["HomeOnboardingSubtitle"] = "Learn to code by playing. Three steps and you are in.",
            ["HomeStep1Title"] = "Pick a language",
            ["HomeStep1Text"] = "Python, Java, C# or C++ - same theory, syntax in your language.",
            ["HomeStep2Title"] = "Solve an exercise",
            ["HomeStep2Text"] = "Write real code and run it against hidden tests.",
            ["HomeStep3Title"] = "Pass the quiz",
            ["HomeStep3Text"] = "30 questions per module, 80% to pass. That unlocks the next level.",
            ["HomeStart"] = "Start now →",
            ["HomeNextAchievement"] = "NEXT ACHIEVEMENT",
            ["HomeLast7Days"] = "LAST 7 DAYS",
            ["HomeLast7DaysHint"] = "Each dot is a day with activity; the ring marks today.",
            ["HomeExploreLanguages"] = "EXPLORE LANGUAGES",

            // ---- stats: appearance and language ----
            ["StatsAppearance"] = "APPEARANCE",
            ["StatsTheme"] = "Theme",
            ["StatsThemeHint"] = "The light one has the same sections, on paper backgrounds.",
            ["StatsThemeDark"] = "Dark",
            ["StatsThemeLight"] = "Light",
            ["StatsAccent"] = "Accent colour",
            ["StatsAccentCurrent"] = "Current: {0}",
            ["StatsLanguage"] = "Language",
            ["StatsLanguageHint"] = "The interface changes; problem statements stay in English.",
            ["StatsAccentApplied"] = "Accent colour applied.",
            ["StatsLanguageApplied"] = "Language applied.",
            ["StatsThemeLightApplied"] = "Light theme applied.",
            ["StatsThemeDarkApplied"] = "Dark theme applied.",
        };
}
