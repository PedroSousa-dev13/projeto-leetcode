using System.IO;
using System.Text.Json;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Threading;
using CodeQuest.Services;
using Microsoft.Web.WebView2.Core;
using Microsoft.Web.WebView2.Wpf;

namespace CodeQuest.Views;

/// <summary>
/// Monaco editor embedded in WebView2. The editor page and all of Monaco ship
/// inside the app (Assets/editor), mapped through a virtual host name so the
/// page gets a proper http origin (workers and ES features need one).
///
/// O editor nunca pode ficar "a carregar" para sempre:
/// <list type="number">
///   <item>se o processo do renderer morrer antes do <c>ready</c> — o que acontece
///   quando a máquina/sessão não consegue criar o sandbox do Chromium — repete uma
///   vez sem esse sandbox, em vez de deixar o painel preso;</item>
///   <item>se o WebView2 faltar ou não responder dentro de <see cref="ReadyTimeout"/>,
///   cai para uma caixa de texto simples e diz porquê.</item>
/// </list>
/// Se o Monaco aparecer depois do prazo, volta a ele sem perder o que já foi escrito.
/// </summary>
public partial class CodeEditor : UserControl
{
    private const string HostName = "codequest.app";

    /// <summary>
    /// Argumento de arranque usado apenas na segunda tentativa. Nesta máquina o
    /// renderer do WebView2 morre nos primeiros 30 ms com qualquer sandbox ativo
    /// (AppContainer ou completo); sem sandbox arranca. É uma descida de segurança
    /// limitada ao renderer, aplicada só depois de a tentativa segura falhar, e fica
    /// registada em <see cref="Diagnostics"/>.
    /// </summary>
    private const string NoRendererSandbox = "--no-sandbox";

    /// <summary>
    /// Quanto tempo o Monaco pode demorar antes de se abrir a alternativa simples.
    /// Generoso de propósito: a primeira execução extrai o runtime e lê 14 MB de
    /// ficheiros, e uma máquina fria leva alguns segundos.
    /// </summary>
    private static readonly TimeSpan ReadyTimeout = TimeSpan.FromSeconds(20);

    private readonly List<string> _diagnostics = [];
    private System.Drawing.Color _background;
    private bool _ready;
    private bool _suppressSync;
    private bool _initialized;
    private bool _retriedWithoutSandbox;
    private string _text = "";
    private string _language = "python";
    private DispatcherTimer? _watchdog;

    public event EventHandler<string>? CodeChanged;
    public event EventHandler? RunRequested;

    /// <summary>O Monaco carregou e aceita comandos.</summary>
    public event EventHandler? EditorReady;

    /// <summary>O Monaco não vai (ou não chegou a) carregar; o argumento diz porquê.</summary>
    public event EventHandler<string>? EditorFailed;

    public bool IsEditorReady => _ready;

    /// <summary>
    /// Motivo pelo qual o editor simples está a ser usado. <c>null</c> enquanto o
    /// Monaco está pronto ou ainda pode vir a estar.
    /// </summary>
    public string? FailureReason { get; private set; }

    /// <summary>Verdadeiro quando foi preciso largar o sandbox do renderer para o Monaco arrancar.</summary>
    public bool UsedNoSandboxRetry { get; private set; }

    /// <summary>Registo do arranque do editor, para o <c>--editor-check</c> e para os erros.</summary>
    public IReadOnlyList<string> Diagnostics => _diagnostics;

    public CodeEditor()
    {
        InitializeComponent();

        // o WebView2 quer um System.Drawing.Color; o token de tema e um Media.Color
        var editorBg = (System.Windows.Media.Color)FindResource("EditorBgColor");
        _background = System.Drawing.Color.FromArgb(editorBg.A, editorBg.R, editorBg.G, editorBg.B);
        Browser.DefaultBackgroundColor = _background;

        FallbackBox.TextChanged += (_, _) =>
        {
            if (_suppressSync) return;
            _text = FallbackBox.Text;
            CodeChanged?.Invoke(this, FallbackBox.Text);
        };
        Unloaded += (_, _) => _watchdog?.Stop();
        Loaded += async (_, _) => await InitializeAsync();
    }

    public string Text
    {
        // kept in sync through CodeChanged, so no blocking round-trip to the page
        get => _text;
        set
        {
            _text = value;
            if (_ready) SetValue(value);
            else FallbackBox.Text = value;
        }
    }

    public string EditorLanguage
    {
        set
        {
            _language = value;
            if (_ready) SetLanguage(value);
        }
    }

    /// <summary>
    /// Corre um script na página do editor e devolve o resultado JSON. Serve o
    /// <c>--editor-check</c> para provar que o Monaco está mesmo vivo (e não apenas
    /// que a página respondeu), e devolve <c>null</c> quando não há editor.
    /// </summary>
    public async Task<string?> EvaluateAsync(string script)
    {
        if (!_ready || Browser.CoreWebView2 is null) return null;
        try
        {
            return await Browser.CoreWebView2.ExecuteScriptAsync(script);
        }
        catch (Exception ex)
        {
            Log($"script falhou: {ex.GetBaseException().Message}");
            return null;
        }
    }

    private void Log(string message) => _diagnostics.Add($"{DateTime.Now:HH:mm:ss.fff} {message}");

    private async Task InitializeAsync()
    {
        if (_initialized) return;
        _initialized = true;
        await StartAsync(noRendererSandbox: false);
    }

    /// <summary>
    /// Arranca (ou rearranca) o browser. <paramref name="noRendererSandbox"/> só é
    /// verdadeiro na segunda tentativa, depois de o renderer ter morrido.
    /// </summary>
    private async Task StartAsync(bool noRendererSandbox)
    {
        try
        {
            if (noRendererSandbox)
                await RecreateBrowserAsync();

            var options = new CoreWebView2EnvironmentOptions();
            if (noRendererSandbox)
                options.AdditionalBrowserArguments = NoRendererSandbox;

            // Pasta de cache explícita. Sem ela o runtime cria <exe>.WebView2 ao lado do
            // executável, o que falha em Program Files (só leitura) e deixa lixo no
            // desinstalador — o mesmo motivo pelo qual o progresso vive em %APPDATA%.
            var environment = await CoreWebView2Environment.CreateAsync(
                browserExecutableFolder: null,
                userDataFolder: CacheFolder(noRendererSandbox),
                options: options);
            Log($"runtime={environment.BrowserVersionString}"
                + (noRendererSandbox ? " (sem sandbox do renderer)" : ""));

            await Browser.EnsureCoreWebView2Async(environment);
            Log("core pronto");

            var assets = Path.Combine(AppContext.BaseDirectory, "Assets", "editor");
            if (!File.Exists(Path.Combine(assets, "editor.html")))
            {
                Fail($"editor.html nao encontrado em {assets}");
                return;
            }

            Browser.CoreWebView2!.SetVirtualHostNameToFolderMapping(
                HostName, assets, CoreWebView2HostResourceAccessKind.Allow);
            Browser.CoreWebView2.WebMessageReceived += OnWebMessage;
            Browser.CoreWebView2.NavigationCompleted += OnNavigationCompleted;
            Browser.CoreWebView2.ProcessFailed += OnProcessFailed;

            // the mapping root IS the Assets/editor folder, so the page sits at the host root
            Browser.Source = new Uri($"https://{HostName}/editor.html");
            Log("navegacao pedida");
            StartWatchdog();
        }
        catch (Exception ex)
        {
            // WebView2 runtime missing/unusable: keep the app working with the fallback editor.
            Fail(ex.GetBaseException().Message);
        }
    }

    /// <summary>
    /// O controlo WebView2 não aceita uma segunda inicialização: para mudar de
    /// ambiente (o <c>--no-sandbox</c>) é preciso um controlo novo.
    /// </summary>
    private async Task RecreateBrowserAsync()
    {
        UsedNoSandboxRetry = true;
        var parent = (Grid)Content;
        parent.Children.Remove(Browser);
        Browser.Dispose();

        // O processo anterior tem de largar a pasta de cache antes de outro ambiente
        // a abrir com argumentos diferentes, senão o WebView2 recusa com 0x8007139F.
        await Task.Delay(200);

        Browser = new WebView2 { DefaultBackgroundColor = _background };
        parent.Children.Insert(0, Browser);
        Log("browser recriado");
    }

    /// <summary>
    /// Pasta de cache por tentativa. A segunda tentativa não pode partilhar a pasta da
    /// primeira: o WebView2 não abre dois ambientes com argumentos diferentes sobre a
    /// mesma pasta.
    /// </summary>
    private static string CacheFolder(bool noRendererSandbox) =>
        noRendererSandbox
            ? Path.Combine(AppPaths.DataDirectory, "WebView2-nosandbox")
            : AppPaths.WebView2Directory;

    private async void OnProcessFailed(object? sender, CoreWebView2ProcessFailedEventArgs e)
    {
        Log($"processo falhou: {e.ProcessFailedKind}");

        // Renderer morto antes de a página falar: quase sempre o sandbox do Chromium a
        // não conseguir arrancar nesta máquina/sessão. Uma segunda tentativa sem ele
        // evita o painel preso em "A carregar editor..." para sempre.
        if (!_ready && !_retriedWithoutSandbox && e.ProcessFailedKind == CoreWebView2ProcessFailedKind.RenderProcessExited)
        {
            _retriedWithoutSandbox = true;
            _watchdog?.Stop();
            Log("a repetir sem sandbox do renderer");
            await StartAsync(noRendererSandbox: true);
            return;
        }

        Fail($"processo do browser terminou: {e.ProcessFailedKind}");
    }

    private void OnNavigationCompleted(object? sender, CoreWebView2NavigationCompletedEventArgs e)
    {
        Log(e.IsSuccess ? "navegacao ok" : $"navegacao falhou: {e.WebErrorStatus}");
        if (!e.IsSuccess)
            Fail($"a pagina do editor nao abriu ({e.WebErrorStatus})");
    }

    private void StartWatchdog()
    {
        _watchdog?.Stop();
        _watchdog = new DispatcherTimer { Interval = ReadyTimeout };
        _watchdog.Tick += (_, _) =>
        {
            _watchdog?.Stop();
            if (!_ready)
                Fail($"o editor nao respondeu em {ReadyTimeout.TotalSeconds:0}s");
        };
        _watchdog.Start();
    }

    /// <summary>
    /// Passa para a caixa de texto simples. Nunca degrada um editor que já está a
    /// funcionar: o Monaco pode falhar uma navegação posterior sem que isso seja
    /// motivo para perder o realce de sintaxe.
    /// </summary>
    private void Fail(string reason)
    {
        if (_ready) return;

        _watchdog?.Stop();
        FailureReason = reason;
        Log("falha: " + reason);

        _suppressSync = true;
        FallbackBox.Text = _text;
        _suppressSync = false;

        Browser.Visibility = Visibility.Collapsed;
        FallbackBox.Visibility = Visibility.Visible;
        LoadingLabel.Visibility = Visibility.Collapsed;
        EditorFailed?.Invoke(this, reason);
    }

    private void OnWebMessage(object? sender, CoreWebView2WebMessageReceivedEventArgs e)
    {
        string type, value;
        try
        {
            using var doc = JsonDocument.Parse(e.TryGetWebMessageAsString());
            type = doc.RootElement.GetProperty("type").GetString() ?? "";
            value = doc.RootElement.TryGetProperty("value", out var v) ? v.GetString() ?? "" : "";
        }
        catch
        {
            return;
        }

        switch (type)
        {
            case "ready":
                _watchdog?.Stop();
                _ready = true;
                FailureReason = null;
                // o que o utilizador tenha escrito na alternativa enquanto esperava nao se perde
                if (FallbackBox.Visibility == Visibility.Visible)
                    _text = FallbackBox.Text;
                _suppressSync = true;
                SetValue(_text);
                SetLanguage(_language);
                _suppressSync = false;
                Browser.Visibility = Visibility.Visible;
                FallbackBox.Visibility = Visibility.Collapsed;
                LoadingLabel.Visibility = Visibility.Collapsed;
                Log("editor pronto");
                EditorReady?.Invoke(this, EventArgs.Empty);
                break;
            case "codeChanged":
                if (_suppressSync) return;
                _text = value;
                CodeChanged?.Invoke(this, value);
                break;
            case "run":
                RunRequested?.Invoke(this, EventArgs.Empty);
                break;
        }
    }

    private void SetValue(string code) =>
        Browser.CoreWebView2!.ExecuteScriptAsync($"setEditorValue({JsonSerializer.Serialize(code)});");

    private void SetLanguage(string language) =>
        Browser.CoreWebView2!.ExecuteScriptAsync($"setEditorLanguage({JsonSerializer.Serialize(language)});");
}
