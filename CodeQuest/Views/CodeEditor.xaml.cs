using System.IO;
using System.Text.Json;
using System.Windows;
using System.Windows.Controls;
using Microsoft.Web.WebView2.Core;

namespace CodeQuest.Views;

/// <summary>
/// Monaco editor embedded in WebView2. The editor page and all of Monaco ship
/// inside the app (Assets/editor), mapped through a virtual host name so the
/// page gets a proper http origin (workers and ES features need one).
/// Falls back to a plain TextBox when the WebView2 runtime is unavailable.
/// </summary>
public partial class CodeEditor : UserControl
{
    private const string HostName = "codequest.app";
    private bool _ready;
    private bool _suppressSync;
    private string _text = "";
    private string _language = "python";

    public event EventHandler<string>? CodeChanged;
    public event EventHandler? RunRequested;

    public bool IsEditorReady => _ready;

    public CodeEditor()
    {
        InitializeComponent();

        // o WebView2 quer um System.Drawing.Color; o token de tema e um Media.Color
        var editorBg = (System.Windows.Media.Color)FindResource("EditorBgColor");
        Browser.DefaultBackgroundColor =
            System.Drawing.Color.FromArgb(editorBg.A, editorBg.R, editorBg.G, editorBg.B);

        FallbackBox.TextChanged += (_, _) =>
        {
            if (_suppressSync) return;
            _text = FallbackBox.Text;
            CodeChanged?.Invoke(this, FallbackBox.Text);
        };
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

    private async Task InitializeAsync()
    {
        try
        {
            await Browser.EnsureCoreWebView2Async();
            var assets = Path.Combine(AppContext.BaseDirectory, "Assets", "editor");
            Browser.CoreWebView2!.SetVirtualHostNameToFolderMapping(
                HostName, assets, CoreWebView2HostResourceAccessKind.Allow);
            Browser.CoreWebView2.WebMessageReceived += OnWebMessage;
            // the mapping root IS the Assets/editor folder, so the page sits at the host root
            Browser.Source = new Uri($"https://{HostName}/editor.html");
        }
        catch
        {
            // WebView2 runtime missing/unusable: keep the app working with the fallback editor.
            UseFallback();
        }
    }

    private void UseFallback()
    {
        _ready = false;
        Browser.Visibility = Visibility.Collapsed;
        FallbackBox.Visibility = Visibility.Visible;
        LoadingLabel.Visibility = Visibility.Collapsed;
        FallbackBox.Text = _text;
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
                _ready = true;
                _suppressSync = true;
                SetValue(_text);
                SetLanguage(_language);
                _suppressSync = false;
                Browser.Visibility = Visibility.Visible;
                LoadingLabel.Visibility = Visibility.Collapsed;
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