# Start HiSuite with the Frida TLS hook (tools_hook_ssl.js) and log to capture_hisuite.log.
# Needs: HiSuite installed, frida-tools (pip install frida-tools), administrator.
param(
    [string]$HiSuite = 'C:\Program Files (x86)\HiSuite\HiSuite.exe'
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$hook = Join-Path $root 'tools_hook_ssl.js'
$log = Join-Path $root 'capture_hisuite.log'

if (-not (Test-Path -LiteralPath $hook)) { throw "missing hook: $hook" }
if (-not (Test-Path -LiteralPath $HiSuite)) { throw "missing HiSuite: $HiSuite (pass -HiSuite <path>)" }

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    Write-Host 'Not elevated, relaunching as Administrator...'
    $a = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$PSCommandPath`"")
    Start-Process -FilePath 'powershell.exe' -ArgumentList $a -Verb RunAs | Out-Null
    exit 0
}

$frida = (Get-Command frida.exe -ErrorAction SilentlyContinue).Source
if (-not $frida) { $frida = (Get-Command frida -ErrorAction SilentlyContinue).Source }
if (-not $frida) { throw 'frida not found: pip install frida-tools' }

$p = Get-Process -Name HiSuite -ErrorAction SilentlyContinue | Select-Object -First 1
if ($p) { Write-Host "Killing HiSuite PID=$($p.Id)"; Stop-Process -Id $p.Id -Force; Start-Sleep -Seconds 2 }

Write-Host "HOOK=$hook"
Write-Host "LOG=$log"
& $frida -f $HiSuite -l $hook -o $log