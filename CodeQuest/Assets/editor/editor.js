// Monaco host page logic (kept external so a strict CSP can stay in place).
const languageModule = {
    python: 'vs/basic-languages/python/python',
    csharp: 'vs/basic-languages/csharp/csharp',
    java: 'vs/basic-languages/java/java',
    cpp: 'vs/basic-languages/cpp/cpp'
};

let editor = null;
let suppressChange = false;
let lastPost = 0;

require.config({ paths: { vs: 'vs' } });

require(['vs/editor/editor.main'], function () {
    monaco.editor.defineTheme('codequest', {
        base: 'vs-dark',
        inherit: true,
        rules: [
            { token: 'comment', foreground: '6B7A99', fontStyle: 'italic' },
            { token: 'keyword', foreground: 'C792EA' },
            { token: 'string', foreground: 'C3E88D' },
            { token: 'number', foreground: 'F78C6C' },
            { token: 'type', foreground: 'FFCB6B' },
            { token: 'identifier', foreground: 'EEF1FA' }
        ],
        colors: {
            'editor.background': '#0E0F11',
            'editor.foreground': '#E8E6E1',
            'editorLineNumber.foreground': '#4A4C50',
            'editorLineNumber.activeForeground': '#E3A857',
            'editor.selectionBackground': '#2A2E33',
            'editor.lineHighlightBackground': '#16181B',
            'editorCursor.foreground': '#E3A857',
            'editorWidget.background': '#1B1E22',
            'editorSuggestWidget.background': '#1B1E22',
            'editorSuggestWidget.selectedBackground': '#2A2E33',
            'scrollbarSlider.background': '#2A2E3388',
            'scrollbarSlider.hoverBackground': '#3A3E4488'
        }
    });

    editor = monaco.editor.create(document.getElementById('editor'), {
        value: '',
        language: 'python',
        theme: 'codequest',
        fontFamily: 'Consolas, Cascadia Mono, monospace',
        fontSize: 14,
        lineNumbersMinChars: 3,
        minimap: { enabled: false },
        scrollBeyondLastLine: false,
        automaticLayout: true,
        tabSize: 4,
        insertSpaces: true,
        renderWhitespace: 'selection',
        quickSuggestions: { other: true, comments: false, strings: false },
        suggestOnTriggerCharacters: true,
        wordBasedSuggestions: 'currentDocument',
        scrollbar: { verticalScrollbarSize: 10, horizontalScrollbarSize: 10 }
    });

    editor.onDidChangeModelContent(() => {
        if (suppressChange) return;
        const now = Date.now();
        if (now - lastPost < 250) return; // throttle change spam
        lastPost = now;
        window.chrome.webview.postMessage(JSON.stringify({ type: 'codeChanged', value: editor.getValue() }));
    });

    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => {
        window.chrome.webview.postMessage(JSON.stringify({ type: 'run' }));
    });

    window.chrome.webview.postMessage(JSON.stringify({ type: 'ready' }));
});

// ---- API used by the host (via ExecuteScriptAsync / WebMessage) ----
function setEditorValue(code) {
    if (!editor) return;
    suppressChange = true;
    editor.setValue(code || '');
    suppressChange = false;
    editor.setPosition({ lineNumber: 1, column: 1 });
    editor.focus();
}

function setEditorLanguage(language) {
    if (!editor) return;
    const model = editor.getModel();
    if (!model) return;
    const modulePath = languageModule[language];
    if (modulePath) {
        require([modulePath], () => monaco.editor.setModelLanguage(model, language));
    } else {
        monaco.editor.setModelLanguage(model, 'plaintext');
    }
}