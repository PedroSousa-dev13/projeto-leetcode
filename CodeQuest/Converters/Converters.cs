using System.Globalization;
using System.Windows;
using System.Windows.Data;

namespace CodeQuest.Converters;

/// <summary>Estado de uma opção de resposta depois do feedback: "", "Correct" ou "Wrong".</summary>
public class ChoiceStateConverter : IMultiValueConverter
{
    public object Convert(object[] values, Type targetType, object parameter, CultureInfo culture)
    {
        if (values.Length < 4 || values[3] is not bool feedback || !feedback)
            return "";
        var choice = values[0] as string;
        var correct = values[1] as string;
        var selected = values[2] as string;
        if (choice is null)
            return "";
        if (choice == correct)
            return "Correct";
        return choice == selected ? "Wrong" : "";
    }

    public object[] ConvertBack(object value, Type[] targetTypes, object parameter, CultureInfo culture) =>
        throw new NotSupportedException();
}

public class InverseBoolConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture) =>
        value is bool b ? !b : true;

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture) =>
        value is bool b ? !b : false;
}

public class BoolToVisibilityConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture) =>
        value is bool b && b ? Visibility.Visible : Visibility.Collapsed;

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture) =>
        value is Visibility v && v == Visibility.Visible;
}

public class InverseBoolToVisibilityConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture) =>
        value is bool b && b ? Visibility.Collapsed : Visibility.Visible;

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture) =>
        value is Visibility v && v == Visibility.Visible;
}

public class NewlineToSpaceConverter : IValueConverter
{
    public object Convert(object value, Type targetType, object parameter, CultureInfo culture) =>
        (value as string ?? string.Empty).Replace("\r\n", " ⏎ ").Replace("\n", " ⏎ ");

    public object ConvertBack(object value, Type targetType, object parameter, CultureInfo culture) =>
        throw new NotSupportedException();
}

/// <summary>Estado do run: "a correr", "passou", "falhou" ou "pronto" (ordem: IsRunning, IsSolved, Results).</summary>
public class RunStateConverter : IMultiValueConverter
{
    public object Convert(object[] values, Type targetType, object parameter, CultureInfo culture)
    {
        bool running = values.Length > 0 && values[0] is bool r && r;
        bool solved = values.Length > 1 && values[1] is bool s && s;
        if (running) return "a correr";
        if (solved) return "passou";

        if (values.Length > 2 && values[2] is System.Collections.IEnumerable results)
        {
            int count = 0;
            bool failed = false;
            foreach (var item in results)
            {
                count++;
                if (item is Models.TestCaseResult test && !test.Passed)
                    failed = true;
            }

            if (count > 0 && failed) return "falhou";
        }

        return "pronto";
    }

    public object[] ConvertBack(object value, Type[] targetTypes, object parameter, CultureInfo culture) =>
        throw new NotSupportedException();
}