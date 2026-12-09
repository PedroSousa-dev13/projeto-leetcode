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
            ["RuntimeMissingPython"] = "Python is not installed or not on PATH. Install Python 3 from python.org and check that 'python' works in a terminal.",
            ["RuntimeMissingJava"] = "The JDK is not installed or not on PATH. Install a JDK (e.g. Temurin 17+) and check that 'javac' and 'java' work in a terminal.",
            ["RuntimeMissingCSharp"] = "The .NET SDK is not installed or not on PATH. Install the .NET 8+ SDK from dotnet.microsoft.com and check that 'dotnet' works in a terminal.",
            ["RuntimeMissingCpp"] = "No C++ compiler was found. Install MinGW-w64 (g++) or Visual Studio with the 'Desktop development with C++' workload, and make sure the compiler is on PATH.",
            ["RuntimeMissingRust"] = "The Rust compiler is not on PATH. Install rustup from rustup.rs and check that 'rustc --version' works in a terminal.",
            ["RuntimeMissingGeneric"] = "The required runtime is not installed.",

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

            // ---- quiz: block rhythm and revisit ----
            ["QuizBlockProgress"] = "Block {0} · {1}/{2}",
            ["QuizRevisitProgress"] = "Block {0} · revisit {1}/{2}",
            ["QuizBlock1"] = "Warm-up",
            ["QuizBlock2"] = "Application",
            ["QuizBlock3"] = "Wrap-up",
            ["QuizBlockIntro1"] = "Let's warm up — no rush, just to find the rhythm.",
            ["QuizBlockIntro2"] = "Now predict the result without running the code.",
            ["QuizBlockIntro3"] = "Close with what stuck — these last ones count towards the average.",
            ["QuizBlockSummary"] = "Block {0} done: {1} of {2} right in {3} s.",
            ["QuizRevisitResult"] = "{0} of {1} revisits corrected.",
            ["QuizRevisitIntro"] = "These came back because you missed them — a second chance, no XP.",
            ["QuizWrongTone"] = "Not quite — and this is where many people slip.",
            ["QuizCorrectTone"] = "Right!",
        };
}
