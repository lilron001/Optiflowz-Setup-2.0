#define AppName "OptiFlow 2.0"
#define AppVersion "2.0.1"

[Setup]
AppId={{F8E1B62C-4D14-42CB-8F8F-0204C462C942}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=OptiFlow
DefaultDirName={localappdata}\Programs\OptiFlow
DefaultGroupName=OptiFlow
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
SetupIconFile=..\assets\optiflow.ico
UninstallDisplayIcon={app}\SystemOptiflow.exe
OutputDir=..\dist\installer
OutputBaseFilename=Optiflowz-Setup-2.0
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Create a Desktop shortcut to run OptiFlow 2.0"; GroupDescription: "Shortcuts:"; Flags: checkedonce

[Files]
Source: "..\dist\SystemOptiflow_Release\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\.env.example"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\OptiFlow 2.0"; Filename: "{app}\SystemOptiflow.exe"; WorkingDir: "{app}"
Name: "{autodesktop}\OptiFlow 2.0"; Filename: "{app}\SystemOptiflow.exe"; WorkingDir: "{app}"; Tasks: desktopicon

[Run]
Filename: "{app}\SystemOptiflow.exe"; Description: "Launch OptiFlow 2.0 now"; Flags: postinstall nowait skipifsilent
