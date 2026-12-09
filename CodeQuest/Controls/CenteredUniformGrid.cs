using System.Windows;
using System.Windows.Controls;

namespace CodeQuest.Controls;

/// <summary>
/// Grelha uniforme que centra a ultima linha quando ela fica incompleta.
///
/// O <see cref="UniformGrid"/> deixa o cartao sozinho encostado a esquerda: com cinco
/// linguagens e duas colunas, o quinto cartao ficava desalinhado do resto. Aqui cada linha
/// e medida pelo numero de filhos que realmente tem, e o bloco dessa linha e centrado.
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

    private (double Width, double Height) CellSize()
    {
        double width = 0, height = 0;
        foreach (UIElement child in InternalChildren)
        {
            width = Math.Max(width, child.DesiredSize.Width);
            height = Math.Max(height, child.DesiredSize.Height);
        }
        return (width, height);
    }

    protected override Size MeasureOverride(Size availableSize)
    {
        var cols = Math.Max(1, Columns);
        foreach (UIElement child in InternalChildren)
            child.Measure(new Size(double.PositiveInfinity, double.PositiveInfinity));

        var (width, height) = CellSize();
        var rows = (InternalChildren.Count + cols - 1) / cols;
        return new Size(width * cols, height * rows);
    }

    protected override Size ArrangeOverride(Size finalSize)
    {
        var cols = Math.Max(1, Columns);
        var (cellWidth, cellHeight) = CellSize();
        var rows = (InternalChildren.Count + cols - 1) / cols;
        var fullRowWidth = cellWidth * cols;

        for (var i = 0; i < InternalChildren.Count; i++)
        {
            var row = i / cols;
            var column = i % cols;

            // Quantos filhos esta linha tem mesmo: a ultima pode estar incompleta.
            var inRow = Math.Min(cols, InternalChildren.Count - row * cols);
            var rowWidth = cellWidth * inRow;
            var left = (fullRowWidth - rowWidth) / 2 + column * cellWidth;

            InternalChildren[i].Arrange(new Rect(left, row * cellHeight, cellWidth, cellHeight));
        }

        return new Size(fullRowWidth, cellHeight * rows);
    }
}
