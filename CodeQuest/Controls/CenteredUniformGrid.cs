using System.Windows;
using System.Windows.Controls;

namespace CodeQuest.Controls;

/// <summary>
/// Grelha uniforme que centra a ultima linha quando ela fica incompleta.
///
/// O <see cref="UniformGrid"/> deixa o cartao sozinho encostado a esquerda: com cinco
/// linguagens e duas colunas, o quinto cartao ficava desalinhado do resto. Aqui a linha
/// incompleta e deslocada meia celula por cada lugar vazio.
///
/// A largura da celula vem do espaco disponivel (como no <see cref="UniformGrid"/>), e
/// nao do tamanho natural do cartao: se a grelha encolhesse para a largura dos filhos,
/// ficaria centrada na pagina e o eixo do conteudo mudava em relacao as outras vistas.
/// </summary>
public sealed class CenteredUniformGrid : Panel
{
    public static readonly DependencyProperty ColumnsProperty = DependencyProperty.Register(
        nameof(Columns), typeof(int), typeof(CenteredUniformGrid),
        new FrameworkPropertyMetadata(2, FrameworkPropertyMetadataOptions.AffectsMeasure));

    public int Columns
    {
        get => (int)GetValue(ColumnsProperty);
        set => SetValue(ColumnsProperty, value);
    }

    private int EffectiveColumns => Math.Max(1, Columns);

    private int Rows => (InternalChildren.Count + EffectiveColumns - 1) / EffectiveColumns;

    /// <summary>Altura da linha: a do cartao mais alto (os cartoes de uma linha alinham no topo).</summary>
    private double CellHeight()
    {
        double height = 0;
        foreach (UIElement child in InternalChildren)
            height = Math.Max(height, child.DesiredSize.Height);
        return height;
    }

    /// <summary>
    /// Largura por celula. Finita: divide o espaco disponivel. Infinita (grelha dentro de
    /// um ScrollViewer horizontal): cai para a largura natural do cartao mais largo.
    /// </summary>
    private double CellWidth(double available)
    {
        if (!double.IsInfinity(available) && available > 0)
            return available / EffectiveColumns;

        double natural = 0;
        foreach (UIElement child in InternalChildren)
        {
            child.Measure(new Size(double.PositiveInfinity, double.PositiveInfinity));
            natural = Math.Max(natural, child.DesiredSize.Width);
        }
        return natural > 0 ? natural : 1;
    }

    protected override Size MeasureOverride(Size availableSize)
    {
        var cellWidth = CellWidth(availableSize.Width);
        foreach (UIElement child in InternalChildren)
            child.Measure(new Size(cellWidth, double.PositiveInfinity));

        return new Size(cellWidth * EffectiveColumns, CellHeight() * Rows);
    }

    protected override Size ArrangeOverride(Size finalSize)
    {
        var cols = EffectiveColumns;
        var cellWidth = CellWidth(finalSize.Width);
        var cellHeight = CellHeight();

        for (var i = 0; i < InternalChildren.Count; i++)
        {
            var row = i / cols;
            var column = i % cols;

            // Quantos filhos esta linha tem mesmo: a ultima pode estar incompleta, e e
            // por isso que ela desliza meia celula para a direita.
            var inRow = Math.Min(cols, InternalChildren.Count - row * cols);
            var left = ((cols - inRow) / 2.0 + column) * cellWidth;

            InternalChildren[i].Arrange(new Rect(left, row * cellHeight, cellWidth, cellHeight));
        }

        return new Size(cellWidth * cols, cellHeight * Rows);
    }
}
