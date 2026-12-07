using System.Globalization;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Media.Animation;

namespace CodeQuest.Controls;

/// <summary>Número que conta até ao valor novo em vez de saltar.</summary>
public class AnimatedNumber : TextBlock
{
    public static readonly DependencyProperty ValueProperty = DependencyProperty.Register(
        nameof(Value), typeof(int), typeof(AnimatedNumber),
        new PropertyMetadata(0, OnValueChanged));

    private static readonly DependencyProperty AnimatedValueProperty = DependencyProperty.Register(
        "AnimatedValue", typeof(double), typeof(AnimatedNumber),
        new PropertyMetadata(0d, OnAnimatedValueChanged));

    public AnimatedNumber()
    {
        // Sem isto, um valor 0 nunca chega a ser escrito: OnValueChanged só corre
        // quando o valor muda, e 0 já é o valor por omissão da propriedade.
        Text = "0";
    }

    public int Value { get => (int)GetValue(ValueProperty); set => SetValue(ValueProperty, value); }

    private static void OnValueChanged(DependencyObject d, DependencyPropertyChangedEventArgs e)
    {
        var number = (AnimatedNumber)d;
        number.BeginAnimation(AnimatedValueProperty,
            new DoubleAnimation((int)e.NewValue, TimeSpan.FromMilliseconds(500))
            {
                EasingFunction = new QuadraticEase { EasingMode = EasingMode.EaseOut }
            });
    }

    private static void OnAnimatedValueChanged(DependencyObject d, DependencyPropertyChangedEventArgs e) =>
        ((AnimatedNumber)d).Text = Math.Round((double)e.NewValue).ToString(CultureInfo.InvariantCulture);
}
