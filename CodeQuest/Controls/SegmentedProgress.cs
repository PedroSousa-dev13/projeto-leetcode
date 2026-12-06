using System.Windows;
using System.Windows.Media;

namespace CodeQuest.Controls;

/// <summary>Barra de progresso dividida em marcos (uma pergunta por segmento).</summary>
public class SegmentedProgress : FrameworkElement
{
    public static readonly DependencyProperty ValueProperty = DependencyProperty.Register(
        nameof(Value), typeof(double), typeof(SegmentedProgress),
        new FrameworkPropertyMetadata(0d, FrameworkPropertyMetadataOptions.AffectsRender));
    public static readonly DependencyProperty MaximumProperty = DependencyProperty.Register(
        nameof(Maximum), typeof(double), typeof(SegmentedProgress),
        new FrameworkPropertyMetadata(30d, FrameworkPropertyMetadataOptions.AffectsRender));
    public static readonly DependencyProperty SegmentBrushProperty = DependencyProperty.Register(
        nameof(SegmentBrush), typeof(Brush), typeof(SegmentedProgress),
        new FrameworkPropertyMetadata(null, FrameworkPropertyMetadataOptions.AffectsRender));
    public static readonly DependencyProperty TrackBrushProperty = DependencyProperty.Register(
        nameof(TrackBrush), typeof(Brush), typeof(SegmentedProgress),
        new FrameworkPropertyMetadata(null, FrameworkPropertyMetadataOptions.AffectsRender));
    public static readonly DependencyProperty GapProperty = DependencyProperty.Register(
        nameof(Gap), typeof(double), typeof(SegmentedProgress),
        new FrameworkPropertyMetadata(2d, FrameworkPropertyMetadataOptions.AffectsRender));

    public double Value { get => (double)GetValue(ValueProperty); set => SetValue(ValueProperty, value); }
    public double Maximum { get => (double)GetValue(MaximumProperty); set => SetValue(MaximumProperty, value); }
    public Brush? SegmentBrush { get => (Brush?)GetValue(SegmentBrushProperty); set => SetValue(SegmentBrushProperty, value); }
    public Brush? TrackBrush { get => (Brush?)GetValue(TrackBrushProperty); set => SetValue(TrackBrushProperty, value); }
    public double Gap { get => (double)GetValue(GapProperty); set => SetValue(GapProperty, value); }

    protected override Size MeasureOverride(Size availableSize) =>
        new(0, double.IsInfinity(availableSize.Height) ? 6 : Math.Min(availableSize.Height, 12));

    protected override void OnRender(DrawingContext dc)
    {
        int segments = (int)Math.Clamp(Maximum, 1, 200);
        if (ActualWidth <= 0 || ActualHeight <= 0)
            return;

        double gap = Math.Max(Gap, 0);
        double width = (ActualWidth - gap * (segments - 1)) / segments;
        if (width <= 0)
            return;

        double filled = Maximum <= 0 ? 0 : Math.Clamp(Value / Maximum, 0, 1) * segments;
        double radius = Math.Min(2, ActualHeight / 2);

        for (int i = 0; i < segments; i++)
        {
            var brush = i < filled ? SegmentBrush : TrackBrush;
            if (brush is null)
                continue;
            dc.DrawRoundedRectangle(brush, null,
                new Rect(i * (width + gap), 0, width, ActualHeight), radius, radius);
        }
    }
}
