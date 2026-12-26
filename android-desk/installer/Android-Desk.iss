#define AppName "Tetherlume"
#define AppVersion "0.7.1"
[Setup]
AppId=Molitor.AndroidDesk
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Marcel Molitor
AppPublisherURL=https://marcelmolitor.github.io/
AppSupportURL=https://marcelmolitor.github.io/android-desk/
AppUpdatesURL=https://marcelmolitor.github.io/android-desk/
VersionInfoCompany=Marcel Molitor
VersionInfoDescription=Tetherlume by MOLITOR - Windows Setup
VersionInfoProductName=Tetherlume
VersionInfoCopyright=Marcel Molitor
DefaultDirName={localappdata}\Programs\Tetherlume
DefaultGroupName=Tetherlume
PrivilegesRequired=lowest
CloseApplications=yes
CloseApplicationsFilter=*.exe,*.dll
RestartApplications=no
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=output
OutputBaseFilename=Tetherlume-Setup
Compression=lzma2
SolidCompression=yes
UninstallDisplayIcon={app}\Android-Desk.exe
LicenseFile=..\LICENSE

[Code]
function InitializeSetup(): Boolean;
begin
  Result := True;
  if (not WizardSilent) and FileExists(ExpandConstant('{localappdata}\Programs\Tetherlume\scrcpy\adb.exe')) then
    Result := MsgBox('Please close Tetherlume, scrcpy and active Android debugging sessions before updating. / Bitte Tetherlume, scrcpy und laufende Android-Debugging-Sitzungen vor dem Update schließen.', mbInformation, MB_OKCANCEL) = IDOK;
end;

[Files]
Source: "payload\Android-Desk.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\LICENSE"; DestDir: "{app}"; DestName: "LICENSE-Android-Desk.txt"; Flags: ignoreversion
Source: "THIRD-PARTY.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "payload\scrcpy\*"; DestDir: "{app}\scrcpy"; Flags: recursesubdirs createallsubdirs ignoreversion restartreplace

Source: "..\PRIVACY.md"; DestDir: "{app}"; Flags: ignoreversion

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "german"; MessagesFile: "compiler:Languages\German.isl"

[Icons]
Name: "{group}\Tetherlume"; Filename: "{app}\Android-Desk.exe"
Name: "{group}\Uninstall Tetherlume"; Filename: "{uninstallexe}"


[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: none; ValueName: "TetherlumeDesktop"; Flags: dontcreatekey uninsdeletevalue

[UninstallDelete]
Type: files; Name: "{app}\PRIVACY.md"
