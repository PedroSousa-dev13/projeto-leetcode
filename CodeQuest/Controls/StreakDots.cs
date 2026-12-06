using System.Windows;
using System.Windows.Media;

namespace CodeQuest.Controls;

/// <summary>Sete pontos: os dias da streak atual acesos, o de hoje com anel.</summary>
public class StreakDots : FrameworkElement
{
    private const double Radius = 4;
    private const double Gap = 8;

    public static readonly DependencyProperty StreakProperty = DependencyProperty.Register(
        nameof(Streak), typeof(int), typeof(StreakDots),
        new FrameworkPropertyMetadata(0, FrameworkPropertyMetadataOptions.AffectsRender));
    public static readonly DependencyProperty DaysProperty = DependencyProperty.Register(
        nameof(Days), typeof(int), typeof(StreakDots),
        new FrameworkPropertyMetadata(7, FrameworkPropertyMetadataOptions.AffectsMeasure | FrameworkPropertyMetadataOptions.AffectsRender));
    public static readonly DependencyProperty DotBrushProperty = DependencyProperty.Register(
        nameof(DotBrush), typeof(Brush), typeof(StreakDots),
        new FrameworkPropertyMetadata(null, FrameworkPropertyMetadataOptions.AffectsRender));
    public static readonly DependencyProperty TrackBrushProperty = DependencyProperty.Register(
        nameof(TrackBrush), typeof(Brush), typeof(StreakDots),
        new FrameworkPropertyMetadata(null, FrameworkPropertyMetadataOptions.AffectsRender));
    public static readonly DependencyProperty TodayBrushProperty = DependencyProperty.Register(
        nameof(TodayBrush), typeof(Brush), typeof(StreakDots),
        new FrameworkPropertyMetadata(null, FrameworkPropertyMetadataOptions.AffectsRender));
    public static readonly DependencyProperty ActiveTodayProperty = DependencyProperty.Register(
        nameof(ActiveToday), typeof(bool), typeof(StreakDots),
        new FrameworkPropertyMetadata(true, FrameworkPropertyMetadataOptions.AffectsRender));

    public int Streak { get => (int)GetValue(StreakProperty); set => SetValue(StreakProperty, value); }
    public int Days { get => (int)GetValue(DaysProperty); set => SetValue(DaysProperty, value); }
    public Brush? DotBrush { get => (Brush?)GetValue(DotBrushProperty); set => SetValue(DotBrushProperty, value); }
    public Brush? TrackBrush { get => (Brush?)GetValue(TrackBrushProperty); set => SetValue(TrackBrushProperty, value); }
    public Brush? TodayBrush { get => (Brush?)GetValue(TodayBrushProperty); set => SetValue(TodayBrushProperty, value); }
    public bool ActiveToday { get => (bool)GetValue(ActiveTodayProperty); set => SetValue(ActiveTodayProperty, value); }

    protected override Size MeasureOverride(Size availableSize)
    {
        int days = Math.Max(Days, 1);
        return new Size(days * (2 * Radius + Gap) - Gap, 2 * Radius + 4);
    }

    protected override void OnRender(DrawingContext dc)
    {
        int days = Math.Max(Days, 1);
        int lit = Math.Clamp(Streak, 0, days);
        double cy = ActualHeight / 2;
        double todayX = (days - 1) * (2 * Radius + Gap) + Radius;

        // se hoje ainda não houve atividade, a streak terminou ontem
        int endIndex = ActiveToday ? days - 1 : days - 2;
        int startIndex = endIndex - lit + 1;

        for (int i = 0; i < days; i++)
        {
            double cx = i * (2 * Radius + Gap) + Radius;
            bool on = lit > 0 && i >= startIndex && i <= endIndex;
            var brush = on ? DotBrush : TrackBrush;
            if (brush is not null)
                dc.DrawEllipse(brush, null, new Point(cx, cy), Radius, Radius);
        }

        if (TodayBrush is not null)
            dc.DrawEllipse(null, new Pen(TodayBrush, 1), new Point(todayX, cy), Radius + 3, Radius + 3);
    }
}
