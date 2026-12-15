# GEO Toolkit — optional CLI installer for Windows (PowerShell).
# Creates a `geo.cmd` shim in $HOME\.local\bin so you can type `geo`
# from anywhere. No admin rights, no network, does not modify PATH.
# Safe to re-run (idempotent). Undo: delete $HOME\.local\bin\geo.cmd
#
# Run from the bundle folder:  powershell -ExecutionPolicy Bypass -File .\install.ps1

$ErrorActionPreference = "Stop"

$bundle = Split-Path -Parent $MyInvocation.MyCommand.Path
$geoPy = Join-Path $bundle "geo.py"
if (-not (Test-Path $geoPy)) {
    Write-Host "geo.py not found next to this installer: $geoPy"
    Write-Host "Run install.ps1 from inside the GEO Toolkit bundle folder."
    exit 1
}

$binDir = Join-Path $HOME ".local\bin"
New-Item -ItemType Directory -Force -Path $binDir | Out-Null

$shim = Join-Path $binDir "geo.cmd"
$shimContent = "@echo off`r`npy -3 `"$geoPy`" %*`r`n"
Set-Content -Path $shim -Value $shimContent -Encoding Ascii -NoNewline

Write-Host "Installed: $shim"
Write-Host "It runs:   py -3 `"$geoPy`" ..."

$onPath = ($env:Path -split ";") -contains $binDir
if ($onPath) {
    Write-Host ""
    Write-Host "Done. Open a new terminal and try:  geo --help"
} else {
    Write-Host ""
    Write-Host "$binDir is not on your PATH yet, so bare 'geo' will not resolve."
    Write-Host "Add it for your user account (no admin needed) by running:"
    Write-Host ""
    Write-Host "  [Environment]::SetEnvironmentVariable('Path', `"$binDir;`" + [Environment]::GetEnvironmentVariable('Path', 'User'), 'User')"
    Write-Host ""
    Write-Host "Then open a new terminal and try:  geo --help"
    Write-Host "(This installer deliberately does not change PATH for you.)"
}
