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
            'editor.background': '#12172B',
            'editor.foreground': '#EEF1FA',
            'editorLineNumber.foreground': '#4C5A7A',
            'editorLineNumber.activeForeground': '#F5C542',
            'editor.selectionBackground': '#2E3A63',
            'editor.lineHighlightBackground': '#1B2440',
            'editorCursor.foreground': '#F5C542',
            'editorWidget.background': '#1B2440',
            'editorSuggestWidget.background': '#1B2440',
            'editorSuggestWidget.selectedBackground': '#2E3A63',
            'scrollbarSlider.background': '#2E3A6388',
            'scrollbarSlider.hoverBackground': '#3B4A7788'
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