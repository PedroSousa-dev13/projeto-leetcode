using CodeQuest.Models;

namespace CodeQuest.Tests;

[Collection("Localization")]
public class PlayerXpTests
{
    private static UserProgress Progress(int xp) =>
        UserProgress.Empty with { TotalXp = xp, PlayerLevel = UserProgress.LevelForXp(xp) };

    [Fact]
    public void Level_one_starts_with_a_full_bar_to_fill()
    {
        var player = PlayerXp.From(Progress(0));

        Assert.Equal(1, player.Level);
        Assert.Equal(0, player.TotalXp);
        Assert.Equal(0, player.IntoLevel);
        Assert.Equal(50, player.Span);
        Assert.Contains("faltam 50", player.ProgressText);
    }

    [Fact]
    public void Reaching_a_level_resets_the_bar()
    {
        var player = PlayerXp.From(Progress(50));

        Assert.Equal(2, player.Level);
        Assert.Equal(0, player.IntoLevel);
        Assert.Equal(150, player.Span);
        Assert.Contains("para o nível 3", player.ProgressText);
    }

    [Fact]
    public void Progress_inside_a_level_is_measured_from_its_base()
    {
        var player = PlayerXp.From(Progress(125));

        Assert.Equal(2, player.Level);
        Assert.Equal(75, player.IntoLevel);
        Assert.Equal(150, player.Span);
        Assert.Contains("faltam 75", player.ProgressText);
    }

    [Fact]
    public void Into_level_never_exceeds_the_span()
    {
        var progress = Progress(0) with { TotalXp = 49, PlayerLevel = 1 };
        var player = PlayerXp.From(progress);

        Assert.InRange(player.IntoLevel, 0, player.Span);
    }
}
