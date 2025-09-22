param(
    [string]$Launcher = "$PSScriptRoot\..\start-desktop.vbs",
    [string]$Name = "Streamlit Desktop",
    [switch]$UseWScript # when set, create shortcut to wscript.exe with vbs as argument
)

<#
Creates a .lnk shortcut for the launcher and copies it to the
TaskBar pinned folder. This often results in the item being shown
on the taskbar. If it does not appear immediately, restart Explorer
or log out/in.

Usage (from project root PowerShell):
    .\scripts\pin-start-desktop.ps1
    .\scripts\pin-start-desktop.ps1 -Launcher ".\start-desktop.exe" -UseWScript:$false

Notes:
- The script places a shortcut in the user's Start Menu Programs and
  also copies that .lnk into the TaskBar pinned folder.
- If Windows prevents pinning programmatically, manually right-click
  the Start Menu shortcut and choose "Pin to taskbar".
#>

function Resolve-PathFull([string]$p){
    return (Resolve-Path -Path $p).ProviderPath
}

try{
    $launcherPath = Resolve-PathFull $Launcher
} catch {
    Write-Error "Launcher not found: $Launcher"
    exit 1
}

$useWScript = $UseWScript.IsPresent -or ($launcherPath -like "*.vbs")

$shell = New-Object -ComObject WScript.Shell

$startMenuPrograms = Join-Path $env:APPDATA "Microsoft\Windows\Start Menu\Programs"
if (-not (Test-Path $startMenuPrograms)){
    New-Item -ItemType Directory -Path $startMenuPrograms -Force | Out-Null
}

$lnkPath = Join-Path $startMenuPrograms ($Name + ".lnk")

if ($useWScript){
    $target = Join-Path $env:windir "System32\wscript.exe"
    $arguments = '"' + $launcherPath + '"'
} else {
    # default: if launcher is an exe, point directly; otherwise use wscript
    if ($launcherPath -like "*.exe"){
        $target = $launcherPath
        $arguments = ""
    } else {
        $target = Join-Path $env:windir "System32\wscript.exe"
        $arguments = '"' + $launcherPath + '"'
    }
}

$shortcut = $shell.CreateShortcut($lnkPath)
$shortcut.TargetPath = $target
$shortcut.Arguments = $arguments
$shortcut.WorkingDirectory = Split-Path -Path $launcherPath -Parent
$shortcut.WindowStyle = 1
$shortcut.Description = $Name
# Optionally set an icon if you have one next to the launcher
$iconCandidate = Join-Path (Split-Path -Parent $launcherPath) "app.ico"
if (Test-Path $iconCandidate){ $shortcut.IconLocation = $iconCandidate }
$shortcut.Save()

Write-Output "Shortcut created: $lnkPath"

$taskbarPinned = Join-Path $env:APPDATA "Microsoft\Internet Explorer\Quick Launch\User Pinned\TaskBar"
if (-not (Test-Path $taskbarPinned)){
    New-Item -ItemType Directory -Path $taskbarPinned -Force | Out-Null
}

$dest = Join-Path $taskbarPinned (Split-Path $lnkPath -Leaf)
Copy-Item -Path $lnkPath -Destination $dest -Force

Write-Output "Copied shortcut to TaskBar pinned folder: $dest"

Write-Output "If the icon does not appear on the taskbar immediately, restart Explorer or log out/in."
