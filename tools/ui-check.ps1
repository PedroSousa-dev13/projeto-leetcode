<#
    Harness de verificação da interface do CodeQuest.

    Abre a app com uma base de dados descartável, percorre as vistas principais,
    guarda uma captura de cada uma em .ui-check/ e mede o eixo esquerdo do
    conteúdo com tools/ui-edges.py.

    Uso:
        powershell -File tools/ui-check.ps1
        powershell -File tools/ui-check.ps1 -Width 1240 -Height 820 -KeepOpen

    Requer: app compilada (dotnet build) e Pillow (pip install pillow).
#>
[CmdletBinding()]
param(
    [string]$Exe = "",
    [string]$OutDir = "",
    [int]$Width = 1240,
    [int]$Height = 820,
    [ValidateSet('', 'en')][string]$Language = '',
    [switch]$KeepOpen
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
Add-Type -AssemblyName System.Drawing
Add-Type -MemberDefinition @'
[DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint flags);
[DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
[DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int cmd);
[DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
[DllImport("user32.dll")] public static extern void mouse_event(uint f, uint x, uint y, uint d, int e);
[DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
[DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, IntPtr p);
[DllImport("user32.dll")] public static extern bool AttachThreadInput(uint a, uint b, bool f);
[DllImport("kernel32.dll")] public static extern uint GetCurrentThreadId();
[DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
[DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
public struct RECT { public int Left, Top, Right, Bottom; }
'@ -Name Native -Namespace CodeQuestUiCheck

$ae = [System.Windows.Automation.AutomationElement]
$All = [System.Windows.Automation.Condition]::TrueCondition
$Btn = [System.Windows.Automation.ControlType]::Button
$Text = [System.Windows.Automation.ControlType]::Text
$WindowType = [System.Windows.Automation.ControlType]::Window

$root = Split-Path -Parent $PSScriptRoot
if (-not $Exe) { $Exe = Join-Path $root "CodeQuest\bin\Debug\net8.0-windows\CodeQuest.exe" }
if (-not $OutDir) { $OutDir = Join-Path $root ".ui-check" }
if (-not (Test-Path $Exe)) { throw "exe não encontrado: $Exe (corre 'dotnet build' primeiro)" }
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
# As capturas são saída descartável: limpar no início garante que uma vista que
# não abriu aparece como "sem captura" em vez de reaproveitar a imagem de ontem.
Get-ChildItem -Path $OutDir -Filter *.png -ErrorAction SilentlyContinue | Remove-Item -Force

# A janela é procurada pelo pid do processo: o shell é recriado quando o tema
# muda e o elemento apanhado no arranque pode ficar sem handle (a conversão
# para IntPtr falhava com "cannot convert null" a meio da corrida).
$script:TargetPid = 0
# Win32/MainWindowHandle em vez de enumerar a raiz da árvore de automação: a
# enumeração da raiz pode devolver E_UNEXPECTED quando a janela está a ser
# recriada, e ficar 20 s sem a encontrar mesmo depois de ela já existir.
function Wait-MainWindow($timeoutSeconds) {
    $deadline = (Get-Date).AddSeconds($timeoutSeconds)
    while ((Get-Date) -lt $deadline) {
        $owner = Get-Process -Id $script:TargetPid -ErrorAction SilentlyContinue
        if (-not $owner) { throw "o processo do CodeQuest terminou a meio da corrida" }
        if ($owner.MainWindowHandle -ne 0) {
            try {
                $candidate = $ae::FromHandle($owner.MainWindowHandle)
                if ($candidate -and $candidate.Current.NativeWindowHandle -gt 0) { return $candidate }
            }
            catch { }
        }
        Start-Sleep -Milliseconds 300
    }
    return $null
}
function Resolve-Shell($shell) {
    if ($shell) {
        try {
            $handle = $shell.Current.NativeWindowHandle
            if ($null -ne $handle -and $handle -gt 0) { return $shell }
        }
        catch { }
    }
    $resolved = Wait-MainWindow 60
    if ($resolved) { return $resolved }
    throw "a janela principal desapareceu (o processo ainda está vivo?)"
}

function Elems($shell) {
    # FindAll falha com E_UNEXPECTED quando a árvore de automação muda a meio da
    # enumeração (outra instância a arrancar, a janela a ser recriada). A árvore
    # fica boa de imediato, por isso repetir é suficiente.
    for ($attempt = 0; $attempt -lt 8; $attempt++) {
        try { return $shell.FindAll([System.Windows.Automation.TreeScope]::Descendants, $All) }
        catch { Start-Sleep -Milliseconds 400 }
    }
    throw "a árvore de automação não respondeu"
}
function FindEl($shell, [scriptblock]$match) {
    foreach ($e in (Elems $shell)) {
        if ($e.Current.BoundingRectangle.Width -gt 2 -and (& $match $e)) { return $e }
    }
    return $null
}
function WaitEl($shell, [scriptblock]$match, $seconds, $what) {
    $deadline = (Get-Date).AddSeconds($seconds)
    while ((Get-Date) -lt $deadline) {
        $found = FindEl $shell $match
        if ($found) { return $found }
        Start-Sleep -Milliseconds 300
    }
    throw "timeout à espera de: $what"
}
function Place($shell, $w, $h) {
    $shell = Resolve-Shell $shell
    $handle = [IntPtr][int]$shell.Current.NativeWindowHandle
    [void][CodeQuestUiCheck.Native]::ShowWindow($handle, 9)
    [void][CodeQuestUiCheck.Native]::SetWindowPos($handle, [IntPtr]::Zero, 60, 40, $w, $h, 0x0040)
    [void][CodeQuestUiCheck.Native]::SetForegroundWindow($handle)
    # esperar que a janela assuma mesmo o tamanho pedido: a primeira captura
    # chegou a sair com 199x34 porque o layout ainda nao tinha corrido
    $deadline = (Get-Date).AddSeconds(8)
    while ((Get-Date) -lt $deadline) {
        $rect = $shell.Current.BoundingRectangle
        if ($rect.Width -ge ($w * 0.95) -and $rect.Height -ge ($h * 0.95)) { break }
        Start-Sleep -Milliseconds 250
    }
    Start-Sleep -Milliseconds 700
}
function InvokeEl($element) {
    $element.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
    Start-Sleep -Milliseconds 900
}
function Force-Foreground($shell) {
    $shell = Resolve-Shell $shell
    $handle = [IntPtr][int]$shell.Current.NativeWindowHandle
    if ([CodeQuestUiCheck.Native]::GetForegroundWindow() -eq $handle) { return $shell }
    $fg = [CodeQuestUiCheck.Native]::GetWindowThreadProcessId([CodeQuestUiCheck.Native]::GetForegroundWindow(), [IntPtr]::Zero)
    [void][CodeQuestUiCheck.Native]::AttachThreadInput([CodeQuestUiCheck.Native]::GetCurrentThreadId(), $fg, $true)
    [void][CodeQuestUiCheck.Native]::SetWindowPos($handle, [IntPtr]::Zero, 0, 0, 0, 0, 0x0003)
    [void][CodeQuestUiCheck.Native]::SetForegroundWindow($handle)
    [void][CodeQuestUiCheck.Native]::AttachThreadInput([CodeQuestUiCheck.Native]::GetCurrentThreadId(), $fg, $false)
    Start-Sleep -Milliseconds 300
    return $shell
}
function ClickAt($shell, $x, $y) {
    $shell = Force-Foreground $shell
    [void][CodeQuestUiCheck.Native]::SetCursorPos([int]$x, [int]$y)
    Start-Sleep -Milliseconds 180
    [CodeQuestUiCheck.Native]::mouse_event(0x0002, 0, 0, 0, 0)
    Start-Sleep -Milliseconds 70
    [CodeQuestUiCheck.Native]::mouse_event(0x0004, 0, 0, 0, 0)
    Start-Sleep -Milliseconds 1200
}
# Cartões que são Border (sem InvokePattern) precisam de clique físico; um Button
# aceita Invoke, que não depende de a janela estar à frente nem da posição do rato.
function ClickCard($shell, $element, [scriptblock]$marker, $seconds = 12) {
    for ($i = 0; $i -lt 5; $i++) {
        $invoked = $false
        try {
            $pattern = $element.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern)
            if ($pattern) { $pattern.Invoke(); $invoked = $true }
        }
        catch { $invoked = $false }

        if (-not $invoked) {
            $rect = $element.Current.BoundingRectangle
            if ($rect.Width -lt 2) { Start-Sleep -Milliseconds 300; continue }
            ClickAt $shell ($rect.X + $rect.Width / 2) ($rect.Y + $rect.Height / 2)
        }
        $deadline = (Get-Date).AddSeconds($seconds)
        while ((Get-Date) -lt $deadline) {
            if (FindEl $shell $marker) { return $true }
            Start-Sleep -Milliseconds 300
        }
    }
    return $false
}
function Nav($shell, $pattern) {
    $shell = Resolve-Shell $shell
    InvokeEl (WaitEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -like $pattern } 20 "nav $pattern")
    # as páginas entram com fade + translate: medir antes de a animação acabar dá
    # um eixo diferente do real
    Start-Sleep -Milliseconds 1500
}
# O modo (Linguagens/Frameworks) vem do perfil: fixá-lo no início torna a corrida
# independente do que ficou guardado e de outro harness a mexer na mesma sessão.
function Ensure-Mode($shell, $name) {
    $button = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -eq $name }
    if ($button) {
        InvokeEl $button
        Start-Sleep -Milliseconds 1200
    }
}
function Shot($shell, $name) {
    # trazer a janela para a frente: se outra janela a tapar, o CopyFromScreen
    # captura o que estiver por cima. TOPMOST garante-o mesmo com um video em
    # primeiro plano a roubar o foco.
    $shell = Force-Foreground $shell
    $handle = [IntPtr][int]$shell.Current.NativeWindowHandle
    [void][CodeQuestUiCheck.Native]::SetWindowPos($handle, [IntPtr](-1), 0, 0, 0, 0, 0x0003)
    Start-Sleep -Milliseconds 400
    $rect = $shell.Current.BoundingRectangle
    # uma janela minimizada ou ainda sem geometria dá um bitmap inválido. Não
    # basta esperar: o WebView2 do problema pode deixar a janela minimizada, e
    # nesse estado ela fica a 199x34 para sempre. Restaurar e repor o tamanho
    # devolve a geometria antes de desistir.
    for ($attempt = 0; $attempt -lt 20 -and ($rect.Width -lt 50 -or $rect.Height -lt 50); $attempt++) {
        $shell = Resolve-Shell $shell
        $handle = [IntPtr][int]$shell.Current.NativeWindowHandle
        [void][CodeQuestUiCheck.Native]::ShowWindow($handle, 9)
        [void][CodeQuestUiCheck.Native]::SetWindowPos($handle, [IntPtr](-1), 60, 40, $Width, $Height, 0x0040)
        Start-Sleep -Milliseconds 500
        $rect = $shell.Current.BoundingRectangle
    }
    if ($rect.Width -lt 50 -or $rect.Height -lt 50) {
        # Diagnóstico: 199x34 é o rect de uma janela minimizada. Listar as janelas
        # do processo distingue "minimizada" de "handle trocado".
        $details = foreach ($c in $ae::RootElement.FindAll([System.Windows.Automation.TreeScope]::Children, $All)) {
            if ($c.Current.ProcessId -ne $script:TargetPid) { continue }
            $win = [IntPtr][int]$c.Current.NativeWindowHandle
            $native = New-Object CodeQuestUiCheck.Native+RECT
            $null = [CodeQuestUiCheck.Native]::GetWindowRect($win, [ref]$native)
            "$($c.Current.ControlType.ProgrammaticName) '$($c.Current.Name)' hwnd=$win rect=$(($native.Right - $native.Left))x$(($native.Bottom - $native.Top)) iconic=$([CodeQuestUiCheck.Native]::IsIconic($win))"
        }
        throw "a janela não tem geometria para capturar ($($rect.Width)x$($rect.Height)): $($details -join ' | ')"
    }
    $bmp = New-Object System.Drawing.Bitmap([int]$rect.Width, [int]$rect.Height)
    $gfx = [System.Drawing.Graphics]::FromImage($bmp)
    $gfx.CopyFromScreen([int]$rect.X, [int]$rect.Y, 0, 0, $bmp.Size)
    $file = Join-Path $OutDir "$name.png"
    $bmp.Save($file, [System.Drawing.Imaging.ImageFormat]::Png)
    $gfx.Dispose(); $bmp.Dispose()
    [void][CodeQuestUiCheck.Native]::SetWindowPos($handle, [IntPtr](-2), 0, 0, 0, 0, 0x0003)
    Write-Host "  captura $name"
}

$warnings = New-Object System.Collections.Generic.List[string]
$process = $null
try {
    # Um segundo harness (outra sessão de agente) a limpar/capturar a mesma pasta
    # .ui-check e a matar os mesmos processos produz capturas trocadas e janelas
    # que "desaparecem". O mutex serializa as corridas deste script.
    $script:UiCheckMutex = New-Object System.Threading.Mutex($false, "Local\CodeQuestUiCheck")
    if (-not $script:UiCheckMutex.WaitOne(0)) {
        Write-Host "outro harness de UI está a correr; à espera que termine..."
        if (-not $script:UiCheckMutex.WaitOne([TimeSpan]::FromMinutes(15))) {
            throw "outro harness de UI não terminou em 15 minutos"
        }
    }

    $env:CODEQUEST_DATA_DIR = Join-Path $env:TEMP ("cq-ui-check-" + (Get-Random))
    # Uma instância de outra sessão (elevada, por exemplo) não pode ser fechada
    # daqui; nesse caso segue-se, porque a janela deste harness é encontrada
    # pelo pid e todas as pesquisas ficam dentro dela. Só se mata o processo do
    # executável que este harness lança: com -Exe a apontar para uma cópia (nome
    # diferente), as sondas de outra sessão não são interrompidas.
    $exeName = [System.IO.Path]::GetFileNameWithoutExtension($Exe)
    try {
        Get-Process -Name $exeName -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction Stop
    }
    catch {
        Write-Host "aviso: há uma instância de CodeQuest que não pode ser fechada; a corrida continua na própria janela"
    }
    $process = Start-Process -FilePath $Exe -PassThru
    $script:TargetPid = $process.Id

    $shell = Wait-MainWindow 90
    if (-not $shell) { throw "a janela não apareceu" }

    Place $shell $Width $Height
    Start-Sleep -Milliseconds 600

    Ensure-Mode $shell "Modo linguagens"
    Shot $shell "01-home"

    Nav $shell "*Aprender*"
    Shot $shell "02-learn-list"
    # $language colidiria com o parametro $Language (PowerShell nao distingue maiusculas)
    $languageCard = FindEl $shell { param($e) $e.Current.Name -ceq "Python" }
    if ($languageCard -and (ClickCard $shell $languageCard { param($e) $e.Current.Name -like "First Output*" })) {
        Shot $shell "03-learn-modules"
        $module = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -like "First Output*" }
        if ($module) {
            InvokeEl $module
            Start-Sleep -Seconds 2
            Shot $shell "04-learn-detail"
        } else { $warnings.Add("lição: linha do módulo não encontrada") }
    } else { $warnings.Add("aprender: cartão da linguagem não abriu") }

    Nav $shell "*Exerc*"
    Shot $shell "05-exercises-picker"
    $languageCard2 = FindEl $shell { param($e) $e.Current.Name -ceq "Python" }
    if ($languageCard2 -and (ClickCard $shell $languageCard2 { param($e) $e.Current.Name -like "*Hello, Coder!*" })) {
        Shot $shell "06-exercises-python"
        $row = FindEl $shell { param($e) $e.Current.ControlType -eq $Text -and $e.Current.Name -like "*Hello, Coder!*" }
        if ($row) {
            $opened = $false
            for ($attempt = 0; $attempt -lt 2 -and -not $opened; $attempt++) {
                # centro da linha: releitura a cada tentativa e clique no meio (o +12/+4
                # apontava ao canto e falhava quando a lista tinha rolado)
                $row = FindEl $shell { param($e) $e.Current.ControlType -eq $Text -and $e.Current.Name -like "*Hello, Coder!*" }
                $rect = $row.Current.BoundingRectangle
                ClickAt $shell ($rect.X + 20) ($rect.Y + $rect.Height / 2)
                # o WebView2 cria o perfil na primeira utilização e pode levar mais de
                # 7 s numa máquina carregada: espera-se por "PROBLEM.md" até 15 s
                $deadline = (Get-Date).AddSeconds(15)
                while ((Get-Date) -lt $deadline -and -not $opened) {
                    Start-Sleep -Milliseconds 700
                    $opened = [bool](FindEl $shell { param($e) $e.Current.Name -like "*PROBLEM.md*" })
                }
            }
            if ($opened) { Shot $shell "08-problem" }
            else { $warnings.Add("problema: a vista não abriu") }
        } else { $warnings.Add("problema: linha não encontrada") }
    } else { $warnings.Add("exercícios: cartão da linguagem não abriu") }

    Nav $shell "*Quizz*"
    Shot $shell "09-quizzes"

    # modo frameworks: as mesmas cinco entradas, outras paginas
    Ensure-Mode $shell "Modo frameworks"
    # a troca de modo mantém o separador ativo (aqui, Quizzes); a home é outra entrada
    Nav $shell "*In*cio*"
    Shot $shell "12-fw-home"

    Nav $shell "*Aprender*"
    # FW-4: a pagina abre na escolha da linguagem; so depois se escolhe a framework.
    # O cartao e relido a cada tentativa: um elemento apanhado antes da animacao da
    # pagina pode ser invocado sem efeito. Se a lista de frameworks ja estiver
    # aberta, a tentativa seguinte encontra Django diretamente.
    $fwOpened = $false
    for ($attempt = 0; $attempt -lt 3 -and -not $fwOpened; $attempt++) {
        if (FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -ceq "Django" }) {
            $fwOpened = $true
            break
        }
        $fwLanguage = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -ceq "Python" }
        if (-not $fwLanguage) { Start-Sleep -Milliseconds 700; continue }
        $fwOpened = ClickCard $shell $fwLanguage { param($e) $e.Current.Name -ceq "Django" } 12
    }
    if ($fwOpened) {
        $fwCard = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -ceq "Django" }
    } else { $fwCard = $null; $warnings.Add("frameworks: cartão da linguagem não abriu") }
    # O titulo do modulo acompanha o idioma do conteudo (ex.: "Modulo 1 - Do pedido
    # a resposta" em pt, "Module 1 - Request to response" em en), por isso procura-se
    # pela primeira linha de modulo e nao por um titulo concreto. O "M.dulo" evita
    # depender do acento: este ficheiro e lido como ANSI pelo PowerShell 5.1.
    $firstModule = { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -match '^(M.dulo|Module) 1\b' }
    if ($fwCard -and (ClickCard $shell $fwCard $firstModule)) {
        $fwModule = FindEl $shell $firstModule
        if ($fwModule) {
            InvokeEl $fwModule
            Start-Sleep -Seconds 2
            Shot $shell "13-fw-learn"
        } else { $warnings.Add("frameworks: módulo não encontrado") }
    } else { $warnings.Add("frameworks: cartão não abriu") }

    Nav $shell "*Quizz*"
    Start-Sleep -Milliseconds 600
    Shot $shell "14-fw-quizzes"

    Nav $shell "*Exerc*"
    Start-Sleep -Milliseconds 600
    Shot $shell "15-fw-exercises"

    Nav $shell "*Estat*"
    Start-Sleep -Seconds 2
    Shot $shell "11-stats"

    # Definições/Ambiente: a página nasceu depois deste harness e tem de entrar no
    # eixo como as outras (o rótulo muda com o idioma). A app arranca sempre em
    # português porque o perfil é descartável; a troca para inglês só acontece
    # mais abaixo, por isso aqui aceitam-se os dois rótulos.
    $settingsPattern = if ($Language -eq 'en') { "*Settings*" } else { "*Defini*" }
    $settingsNav = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -like $settingsPattern }
    if (-not $settingsNav) {
        $fallback = if ($Language -eq 'en') { "*Defini*" } else { "*Settings*" }
        $settingsNav = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -like $fallback }
    }
    if (-not $settingsNav) { throw "navegação: Definições/Settings não encontrado" }
    InvokeEl $settingsNav
    Start-Sleep -Milliseconds 800
    Shot $shell "16-settings"

    # troca de idioma a quente (opcional): prova que os bindings de tradução
    # refrescam. O seletor vive nas Definições; nas versões anteriores vivia nas
    # Estatísticas, por isso procura-se nos dois sítios (o segundo só se o
    # primeiro não tiver o botão).
    if ($Language -eq 'en') {
        $english = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -like "English*" }
        if ($english) {
            InvokeEl $english
            Start-Sleep -Milliseconds 900
            Shot $shell "22-settings-en"
        } else {
            Nav $shell "*Estat*"
            Start-Sleep -Milliseconds 600
            $english = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and $e.Current.Name -like "English*" }
            if ($english) { InvokeEl $english; Start-Sleep -Milliseconds 900 }
            else { $warnings.Add("idioma: botão English não encontrado") }
        }

        if ($english) {
            # em inglês o rótulo é "Statistics"; em português "Estatísticas"
            $statsNav = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and ($e.Current.Name -like "*Estat*" -or $e.Current.Name -like "*Stat*") }
            if ($statsNav) { InvokeEl $statsNav; Start-Sleep -Milliseconds 900; Shot $shell "12-stats-en" }
            else { $warnings.Add("idioma: navegação Estatísticas/Statistics não encontrada") }

            # $home é automática e só de leitura: usar outro nome
            $homeItem = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and ($e.Current.Name -like "Home*" -or $e.Current.Name -like "In*cio*") }
            if ($homeItem) { InvokeEl $homeItem; Start-Sleep -Milliseconds 1500; Shot $shell "13-home-en" }
            else { $warnings.Add("idioma: item de navegação inicial não encontrado") }

            # as vistas que ganharam chaves de tradução nesta iteração: se alguma
            # mostrasse o nome da chave, aparecia aqui. O separador Linguagens/
            # Frameworks continua com o rótulo em português, por isso procura-se
            # pelo nome que ele tem de facto.
            # AutomationProperties.Name ("Modo linguagens") sobrepõe-se ao Content,
            # por isso é por aí que se procura o separador.
            $languagesTab = FindEl $shell { param($e) $e.Current.ControlType -eq $Btn -and ($e.Current.Name -like "*linguagens*" -or $e.Current.Name -like "Languages*") }
            if ($languagesTab) { InvokeEl $languagesTab; Start-Sleep -Milliseconds 700 }
            else { $warnings.Add("idioma: separador Linguagens não encontrado") }

            Nav $shell "*Exercises*"
            Start-Sleep -Milliseconds 900
            Shot $shell "17-exercises-en"
            Nav $shell "*Quizzes*"
            Start-Sleep -Milliseconds 900
            Shot $shell "18-quizzes-en"
            Nav $shell "*Learn*"
            Start-Sleep -Milliseconds 900
            Shot $shell "19-learn-en"
            # Definições depois da troca: prova que a vista acompanha o idioma
            Nav $shell "*Settings*"
            Start-Sleep -Milliseconds 900
            Shot $shell "22-settings-en"
        }
    }

    Write-Host ""
    Write-Host "a medir o eixo do conteúdo..."
    $python = Get-Command python -ErrorAction SilentlyContinue
    if (-not $python) { throw "python não encontrado no PATH" }
    & $python.Source (Join-Path $PSScriptRoot "ui-edges.py") $OutDir
    $exit = $LASTEXITCODE

    if ($warnings.Count -gt 0) {
        Write-Host ""
        Write-Host "avisos:"
        foreach ($warning in $warnings) { Write-Host "  - $warning" }
    }
    exit $exit
}
catch {
    $line = $_.InvocationInfo.ScriptLineNumber
    Write-Host "FALHOU (linha $line): $($_.Exception.Message)"
    exit 1
}
finally {
    if (-not $KeepOpen -and $process -and -not $process.HasExited) {
        try { Stop-Process -Id $process.Id -Force -ErrorAction Stop } catch { }
    }
    if ($script:UiCheckMutex) {
        try { $script:UiCheckMutex.ReleaseMutex() } catch { }
        $script:UiCheckMutex.Dispose()
    }
}
