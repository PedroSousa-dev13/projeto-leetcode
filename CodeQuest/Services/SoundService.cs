using System.IO;
using System.Media;
using System.Text.Json;

namespace CodeQuest.Services;

/// <summary>Short synthesized feedback sounds with a persisted mute switch.</summary>
public static class SoundService
{
    private static readonly object Gate = new();
    private static SoundPlayer? _correctPlayer;
    private static bool _muted = LoadMuted();

    public static bool IsMuted => _muted;

    public static void ToggleMute()
    {
        lock (Gate)
        {
            _muted = !_muted;
            SaveMuted();
        }
    }

    public static void PlayCorrect()
    {
        if (_muted)
            return;

        lock (Gate)
        {
            if (_correctPlayer is null)
            {
                // o MemoryStream fica vivo dentro do SoundPlayer: Play() usa-o depois de retornar
                var stream = new MemoryStream(BuildCorrectWav());
                _correctPlayer = new SoundPlayer(stream);
            }

            _correctPlayer.Play();
        }
    }

    private static string SettingsPath()
    {
        var configuredDir = Environment.GetEnvironmentVariable("CODEQUEST_DATA_DIR");
        var dir = string.IsNullOrWhiteSpace(configuredDir)
            ? Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), "CodeQuest")
            : Path.GetFullPath(configuredDir);
        Directory.CreateDirectory(dir);
        return Path.Combine(dir, "sound.json");
    }

    private static bool LoadMuted()
    {
        try
        {
            var path = SettingsPath();
            if (!File.Exists(path))
                return false;
            using var doc = JsonDocument.Parse(File.ReadAllText(path));
            return doc.RootElement.TryGetProperty("muted", out var muted) && muted.GetBoolean();
        }
        catch
        {
            return false;
        }
    }

    private static void SaveMuted()
    {
        try
        {
            File.WriteAllText(SettingsPath(), JsonSerializer.Serialize(new { muted = _muted }));
        }
        catch
        {
            // a preferência é secundária: falhar aqui não pode partir o quiz
        }
    }

    /// <summary>Two quick rising notes (E5 → B5) with a soft decay, as a 16-bit mono WAV.</summary>
    private static byte[] BuildCorrectWav()
    {
        const int sampleRate = 44100;
        const double note1 = 659.25, note2 = 987.77;
        const double seconds1 = 0.09, seconds2 = 0.16;
        int total = (int)(sampleRate * (seconds1 + seconds2));

        using var stream = new MemoryStream();
        using var writer = new BinaryWriter(stream);
        int dataSize = total * 2;
        writer.Write("RIFF"u8.ToArray());
        writer.Write(36 + dataSize);
        writer.Write("WAVE"u8.ToArray());
        writer.Write("fmt "u8.ToArray());
        writer.Write(16);
        writer.Write((short)1);
        writer.Write((short)1);
        writer.Write(sampleRate);
        writer.Write(sampleRate * 2);
        writer.Write((short)2);
        writer.Write((short)16);
        writer.Write("data"u8.ToArray());
        writer.Write(dataSize);

        for (int i = 0; i < total; i++)
        {
            double t = (double)i / sampleRate;
            double value;
            if (t < seconds1)
            {
                value = Math.Sin(2 * Math.PI * note1 * t) * (1 - t / seconds1) * 0.35;
            }
            else
            {
                double localT = t - seconds1;
                double envelope = 1 - localT / seconds2;
                value = Math.Sin(2 * Math.PI * note2 * localT) * envelope * envelope * 0.35;
            }

            writer.Write((short)(value * short.MaxValue));
        }

        writer.Flush();
        return stream.ToArray();
    }
}
