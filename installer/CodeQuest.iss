; Instalador do CodeQuest (Inno Setup 6).
;
; Compilar:  iscc installer\CodeQuest.iss /DMyAppVersion=1.0.0
; ou:        powershell -File installer\build.ps1
;
; Decisões:
;  - Instalação POR UTILIZADOR (PrivilegesRequired=lowest): sem UAC, sem admin,
;    em %LOCALAPPDATA%\Programs\CodeQuest. É o que permite "qualquer pessoa"
;    instalar a partir das releases do GitHub. Quem for admin pode escolher
;    "para todos os utilizadores" no seletor (PrivilegesRequiredOverridesAllowed).
;  - AppId fixo: é o que faz uma versão nova substituir a anterior em vez de
;    ficar ao lado dela, mantendo o progresso (que vive em %APPDATA%, não aqui).
;  - Os dados do jogador NÃO são instalados nem removidos: vivem em
;    %APPDATA%\CodeQuest\progress.db. Desinstalar não apaga o progresso.
;  - Excludes: nada de .pdb, caches do WebView2, bases de dados ou logs.

#define MyAppName "CodeQuest"
#define MyAppExeName "CodeQuest.exe"
#define MyAppPublisher "PedroSousa-dev13"
#define MyAppUrl "https://gitlab.com/pedrosousa-dev13/pessoal/projeto-leetcode"

#ifndef MyAppVersion
  #define MyAppVersion "1.0.0"
#endif

[Setup]
AppId={{7E2A9C41-5B3D-4F86-9A0E-2C7B51D8F3A4}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppUrl}
AppSupportURL={#MyAppUrl}/issues
AppUpdatesURL={#MyAppUrl}/releases
VersionInfoVersion={#MyAppVersion}
VersionInfoDescription={#MyAppName} setup
VersionInfoProductName={#MyAppName}
VersionInfoProductVersion={#MyAppVersion}

DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0

OutputDir=Output
OutputBaseFilename=CodeQuest-{#MyAppVersion}-win-x64-setup
SetupIconFile=..\CodeQuest\Assets\app.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
UninstallDisplayName={#MyAppName} {#MyAppVersion}

Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ShowLanguageDialog=auto

CloseApplications=yes
RestartApplications=no
AllowNoIcons=yes

[Languages]
Name: "pt"; MessagesFile: "compiler:Languages\Portuguese.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "..\artifacts\publish\win-x64\*"; DestDir: "{app}"; \
    Flags: ignoreversion recursesubdirs createallsubdirs; \
    Excludes: "*.pdb,*.db,*.log,CodeQuest.exe.WebView2\*,*.vshost.*"

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\{cm:UninstallProgram,{#MyAppName}}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: nowait postinstall skipifsilent

; Versões anteriores (antes de a cache do WebView2 passar para %APPDATA%) deixavam
; esta pasta dentro da instalação. Limpar no desinstalador para não ficar lixo.
[UninstallDelete]
Type: filesandordirs; Name: "{app}\CodeQuest.exe.WebView2"
Type: filesandordirs; Name: "{app}\WebView2"

[Code]
const
  WebView2Client = '{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}';

function WebView2Installed(): Boolean;
var
  Version: String;
begin
  Result :=
    RegQueryStringValue(HKLM, 'SOFTWARE\WOW6432Node\Microsoft\EdgeUpdate\Clients\' + WebView2Client, 'pv', Version) or
    RegQueryStringValue(HKLM, 'SOFTWARE\Microsoft\EdgeUpdate\Clients\' + WebView2Client, 'pv', Version) or
    RegQueryStringValue(HKCU, 'Software\Microsoft\EdgeUpdate\Clients\' + WebView2Client, 'pv', Version);
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  ErrorCode: Integer;
begin
  if CurStep = ssPostInstall then
  begin
    if not WebView2Installed() then
    begin
      // O editor degrada para uma caixa de texto simples sem o runtime, por isso
      // isto é um aviso e não um bloqueio.
      if MsgBox('O runtime do WebView2 não foi encontrado.' + #13#10 + #13#10 +
                'O CodeQuest funciona, mas o editor de código fica numa versão simples. ' +
                'Instalar agora o WebView2?' + #13#10 + #13#10 +
                'https://go.microsoft.com/fwlink/p/?LinkId=2124703',
                mbConfirmation, MB_YESNO) = IDYES then
        ShellExec('open', 'https://go.microsoft.com/fwlink/p/?LinkId=2124703', '', '', SW_SHOWNORMAL, ewNoWait, ErrorCode);
    end;
  end;
end;
