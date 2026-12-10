using CodeQuest.Models;
using CodeQuest.ViewModels;
using Xunit;

namespace CodeQuest.Tests;

/// <summary>
/// Na lista de exercícios, um nível que já não tem nada por abrir começa recolhido —
/// é o que faz o nível terminado fechar-se quando o jogador passa ao seguinte.
/// </summary>
public class ExerciseLevelGroupTests
{
    private static Problem Problem(string id) =>
        new(id, id, "desc", "", 10, [], []);

    private static ExerciseItem Item(string id, bool solved) =>
        new(CodingLanguage.Python, Problem(id), solved, Unlocked: true);

    private static ExerciseLevelGroup Group(params ExerciseItem[] problems) =>
        new(1, "Nível 1 · Test", "Em curso", "", 0, 0, problems);

    [Fact]
    public void A_level_with_unsolved_problems_starts_open()
    {
        var group = Group(Item("a", solved: true), Item("b", solved: false));

        Assert.True(group.IsExpanded);
    }

    [Fact]
    public void A_level_with_every_problem_solved_starts_collapsed()
    {
        var group = Group(Item("a", solved: true), Item("b", solved: true));

        Assert.False(group.IsExpanded);
    }

    [Fact]
    public void A_level_without_problems_starts_collapsed()
    {
        var group = Group();

        Assert.False(group.IsExpanded);
    }

    [Fact]
    public void The_header_toggles_the_level_open_and_closed()
    {
        var group = Group(Item("a", solved: true));

        group.ToggleCommand.Execute(null);
        Assert.True(group.IsExpanded);

        group.ToggleCommand.Execute(null);
        Assert.False(group.IsExpanded);
    }
}
