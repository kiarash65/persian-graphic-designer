# Start-Studio.ps1 - launch the Manual Studio on Windows (PowerShell 5.1+).
# Works from the repository root OR from manual-studio/. No admin required.
#
#   .\Start-Studio.ps1                 (from root)
#   .\Start-Studio.ps1                 (from manual-studio/)
#   .\Start-Studio.ps1 -Port 8078      (alternate port)
#   powershell -NoProfile -ExecutionPolicy Bypass -File .\Start-Studio.ps1
#
# Server priority: Node.js (serve.mjs) -> Python (py -3 / python) -> built-in
# PowerShell HttpListener (tools/serve.ps1). Loopback-only. Local, no AI.

param(
    [int]$Port = 8077,
    [switch]$NoBrowser
)

$ErrorActionPreference = "Stop"

# ---- locate repository root regardless of current directory ----
$root = $null
if (Test-Path (Join-Path $PSScriptRoot "manual-studio\index.html")) {
    $root = $PSScriptRoot
} elseif (Test-Path (Join-Path $PSScriptRoot "..\manual-studio\index.html")) {
    $root = (Split-Path $PSScriptRoot -Parent)
} else {
    Write-Host "ERROR: could not locate the repository (manual-studio/index.html not found)." -ForegroundColor Red
    Write-Host "Run this script from the repository root or from manual-studio/."
    exit 1
}

$studioIndex = Join-Path $root "manual-studio\index.html"
if (-not (Test-Path $studioIndex)) {
    Write-Host "ERROR: missing file: $studioIndex" -ForegroundColor Red
    exit 1
}

# ---- port availability ----
function Test-PortInUse([int]$p) {
    $client = New-Object System.Net.Sockets.TcpClient
    try {
        $iar = $client.BeginConnect("127.0.0.1", $p, $null, $null)
        $ok = $iar.AsyncWaitHandle.WaitOne(300, $false)
        if ($ok -and $client.Connected) { return $true } else { return $false }
    } catch {
        return $false
    } finally {
        $client.Close()
    }
}

if (Test-PortInUse $Port) {
    Write-Host "WARNING: port $Port is already in use." -ForegroundColor Yellow
    $owner = ""
    try {
        $conns = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
        if ($conns) {
            $procId = ($conns | Select-Object -First 1).OwningProcess
            $proc = Get-Process -Id $procId -ErrorAction SilentlyContinue
            if ($proc) { $owner = "$($proc.ProcessName) (PID $procId)" }
        }
    } catch { }
    if ($owner -ne "") {
        Write-Host "  Occupied by: $owner" -ForegroundColor Yellow
    }
    Write-Host "  Try: .\Start-Studio.ps1 -Port 8078" -ForegroundColor Yellow
    exit 1
}

# ---- choose the available server runtime ----
function Get-PythonCommand {
    # Order per brief: py -3, python, python3 (never hardcode python3)
    foreach ($cmd in @("py -3", "python", "python3")) {
        try {
            $out = Invoke-Expression "$cmd --version" 2>$null
            if ($LASTEXITCODE -eq 0) { return $cmd }
        } catch { }
    }
    return $null
}

$nodeCmd = Get-Command node -ErrorAction SilentlyContinue
$pyCmd = Get-PythonCommand

$url = "http://127.0.0.1:$Port/manual-studio/"
$serverProc = $null

Write-Host ""
Write-Host "persian-graphic-designer - Manual Studio" -ForegroundColor Cyan
Write-Host "Repository root: $root"
Write-Host "Offline and non-AI: no LLM, no API keys, no telemetry." -ForegroundColor DarkGray
Write-Host ""

try {
    if ($nodeCmd) {
        Write-Host "Starting server: node tools/serve.mjs (port $Port)" -ForegroundColor Gray
        $serverProc = Start-Process -FilePath $nodeCmd.Source `
            -ArgumentList "`"$(Join-Path $root 'tools\serve.mjs')`" --port $Port --root `"$root`"" `
            -PassThru -WindowStyle Hidden -WorkingDirectory $root
    } elseif ($pyCmd -ne $null) {
        Write-Host "Starting server: $pyCmd tools/serve.py (port $Port)" -ForegroundColor Gray
        $parts = $pyCmd.Split(" ")
        $exe = $parts[0]
        $argList = @()
        if ($parts.Count -gt 1) { $argList += $parts[1] }
        $argList += @("-u", "`"$(Join-Path $root 'tools\serve.py')`"", "--port", "$Port")
        $serverProc = Start-Process -FilePath $exe -ArgumentList $argList `
            -PassThru -WindowStyle Hidden -WorkingDirectory $root
    } else {
        Write-Host "Node.js and Python were not found." -ForegroundColor Yellow
        Write-Host "Falling back to the built-in PowerShell server (tools/serve.ps1)." -ForegroundColor Gray
        Write-Host "NOTE: HttpListener may require a URL reservation; if it fails, install Node.js or Python." -ForegroundColor Yellow
        & (Join-Path $root "tools\serve.ps1") -Port $Port -Root $root -OpenBrowser:(-not $NoBrowser)
        return
    }

    # ---- wait for the server to answer ----
    $ready = $false
    for ($i = 0; $i -lt 40; $i++) {
        try {
            $resp = Invoke-WebRequest -Uri $url -UseBasicParsing -TimeoutSec 2
            if ($resp.StatusCode -eq 200) { $ready = $true; break }
        } catch { Start-Sleep -Milliseconds 250 }
    }
    if (-not $ready) {
        Write-Host "ERROR: server did not answer on $url" -ForegroundColor Red
        if ($serverProc) { Stop-Process -Id $serverProc.Id -Force -ErrorAction SilentlyContinue }
        exit 1
    }

    Write-Host ""
    Write-Host "Manual Studio is running:" -ForegroundColor Green
    Write-Host "  $url" -ForegroundColor Green
    Write-Host ""
    Write-Host "Press Ctrl+C (or close this window) to stop the server."

    if (-not $NoBrowser) {
        Start-Process $url
    }

    # keep running until the user stops us; clean shutdown afterwards
    try {
        Wait-Process -Id $serverProc.Id -ErrorAction SilentlyContinue
    } finally {
        if ($serverProc -and -not $serverProc.HasExited) {
            Stop-Process -Id $serverProc.Id -Force -ErrorAction SilentlyContinue
            Write-Host "Server stopped." -ForegroundColor DarkGray
        }
    }
} catch {
    Write-Host "ERROR: $($_.Exception.Message)" -ForegroundColor Red
    if ($serverProc -and -not $serverProc.HasExited) {
        Stop-Process -Id $serverProc.Id -Force -ErrorAction SilentlyContinue
    }
    exit 1
}
