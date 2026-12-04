using CodeQuest.Models;
using Xunit;

namespace CodeQuest.Tests;

public class UserProgressTests
{
    [Theory]
    [InlineData(0, 1)]
    [InlineData(49, 1)]
    [InlineData(50, 2)]
    [InlineData(199, 2)]
    [InlineData(200, 3)]
    [InlineData(449, 3)]
    [InlineData(450, 4)]
    [InlineData(800, 5)]
    public void LevelForXp_follows_the_sqrt_curve(int xp, int expectedLevel)
    {
        Assert.Equal(expectedLevel, UserProgress.LevelForXp(xp));
    }

    [Theory]
    [InlineData(1, 50)]
    [InlineData(2, 200)]
    [InlineData(3, 450)]
    [InlineData(5, 1250)]
    public void XpForNextLevel_is_50_times_level_squared(int level, int expected)
    {
        Assert.Equal(expected, UserProgress.XpForNextLevel(level));
    }

    [Fact]
    public void XpForNextLevel_thresholds_land_exactly_on_the_next_level()
    {
        for (var level = 2; level <= 25; level++)
        {
            var threshold = UserProgress.XpForNextLevel(level - 1);
            Assert.Equal(level, UserProgress.LevelForXp(threshold));
            Assert.Equal(level - 1, UserProgress.LevelForXp(threshold - 1));
        }
    }

    [Fact]
    public void Negative_xp_is_clamped_to_level_1()
    {
        Assert.Equal(1, UserProgress.LevelForXp(-500));
    }

    [Fact]
    public void ModuleKey_joins_language_and_level()
    {
        Assert.Equal("python:3", UserProgress.ModuleKey("python", 3));
        Assert.Equal("cpp:12", UserProgress.ModuleKey("cpp", 12));
    }

    [Fact]
    public void TheoryPassThreshold_is_80_percent()
    {
        Assert.Equal(0.8, UserProgress.TheoryPassThreshold);
    }
}