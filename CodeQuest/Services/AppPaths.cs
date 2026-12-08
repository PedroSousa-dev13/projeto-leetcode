using System.IO;

namespace CodeQuest.Services;

/// <summary>
/// Onde a app escreve os dados do jogador. Tudo fora da pasta de instalação: o
/// programa pode viver em Program Files (só de leitura) e o progresso não deve
/// ser apagado por uma atualização ou desinstalação.
/// </summary>
public static class AppPaths
{
    /// <summary>
    /// %APPDATA%\CodeQuest, ou <c>CODEQUEST_DATA_DIR</c> quando definido (testes e
    /// instâncias descartáveis). Nunca ao lado do executável.
    /// </summary>
    public static string DataDirectory
    {
        get
        {
            var configured = Environment.GetEnvironmentVariable("CODEQUEST_DATA_DIR");
            var dir = string.IsNullOrWhiteSpace(configured)
                ? Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), "CodeQuest")
                : Path.GetFullPath(configured);
            Directory.CreateDirectory(dir);
            return dir;
        }
    }

    /// <summary>
    /// Cache do WebView2. Sem isto o runtime cria <c>CodeQuest.exe.WebView2</c> ao lado
    /// do executável — que falha em Program Files e deixa lixo no desinstalador.
    /// </summary>
    public static string WebView2Directory
    {
        get
        {
            var dir = Path.Combine(DataDirectory, "WebView2");
            Directory.CreateDirectory(dir);
            return dir;
        }
    }
}
