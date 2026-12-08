<#
    Publica a app e compila o instalador.

    Uso:
        powershell -File installer\build.ps1                 # versão 1.0.0
        powershell -File installer\build.ps1 -Version 1.2.0
        powershell -File installer\build.ps1 -SkipPublish    # só recompilar o .iss

    Requer: .NET SDK 8+ e Inno Setup 6 (iscc no PATH ou em Program Files).
#>
[CmdletBinding()]
param(
    [string]$Version = "1.0.0",
    [switch]$SkipPublish
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$publishDir = Join-Path $root "artifacts\publish\win-x64"
$iss = Join-Path $PSScriptRoot "CodeQuest.iss"

function Find-Iscc {
    $onPath = Get-Command iscc.exe -ErrorAction SilentlyContinue
    if ($onPath) { return $onPath.Source }
    foreach ($candidate in @(
            "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe",
            "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe",
            "$env:ProgramFiles\Inno Setup 6\ISCC.exe")) {
        if (Test-Path $candidate) { return $candidate }
    }
    throw "ISCC.exe não encontrado. Instala o Inno Setup 6: winget install JRSoftware.InnoSetup"
}

if (-not $SkipPublish) {
    Write-Host "== limpar publicacao anterior" -ForegroundColor Cyan
    if (Test-Path $publishDir) { Remove-Item $publishDir -Recurse -Force }

    Write-Host "== publicar $Version (self-contained win-x64)" -ForegroundColor Cyan
    & dotnet publish (Join-Path $root "CodeQuest\CodeQuest.csproj") `
        -p:PublishProfile=win-x64 -p:Version=$Version -v q --nologo
    if ($LASTEXITCODE -ne 0) { throw "dotnet publish falhou ($LASTEXITCODE)" }

    # nada de cache local do WebView2 no pacote
    Get-ChildItem $publishDir -Directory -Filter "*.WebView2" -ErrorAction SilentlyContinue |
        Remove-Item -Recurse -Force
}

if (-not (Test-Path (Join-Path $publishDir "CodeQuest.exe"))) {
    throw "publicacao em falta: $publishDir"
}

$iscc = Find-Iscc
Write-Host "== compilar instalador com $iscc" -ForegroundColor Cyan
& $iscc "/DMyAppVersion=$Version" $iss
if ($LASTEXITCODE -ne 0) { throw "ISCC falhou ($LASTEXITCODE)" }

$setup = Join-Path $PSScriptRoot "Output\CodeQuest-$Version-win-x64-setup.exe"
if (-not (Test-Path $setup)) { throw "instalador nao gerado: $setup" }

$sizeMb = [math]::Round((Get-Item $setup).Length / 1MB, 1)
Write-Host ""
Write-Host "OK: $setup ($sizeMb MB)" -ForegroundColor Green
