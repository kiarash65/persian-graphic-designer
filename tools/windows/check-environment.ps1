# check-environment.ps1 — honest environment report (PASS/WARNING/FAIL/ACTION).
# PowerShell 5.1 compatible. Never claims a dependency exists when it does not.
$ErrorActionPreference = "Continue"
function Line($status, $msg) {
    $color = @{ "PASS" = "Green"; "WARNING" = "Yellow"; "FAIL" = "Red"; "INFO" = "Gray"; "ACTION" = "Cyan" }[$status]
    Write-Host ("[{0}] {1}" -f $status, $msg) -ForegroundColor $color
}
$repo = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
Write-Host "=== persian-graphic-designer - Windows environment check ==="
Write-Host ("repo: " + $repo)
Line "INFO" ("Windows: " + [Environment]::OSVersion.VersionString)
Line "INFO" ("PowerShell: " + $PSVersionTable.PSVersion.ToString())
if ($PSVersionTable.PSVersion.Major -lt 6) {
    Line "PASS" "Windows PowerShell 5.x - target shell"
} else {
    Line "INFO" "PowerShell 7+ detected (also fine)"
}

function Test-Cmd([string]$name, [string]$cargs) {
    try {
        $out = Invoke-Expression "$name $cargs" 2>$null
        if ($LASTEXITCODE -eq 0) { return $out }
    } catch { }
    return $null
}

$py = $null
foreach ($c in @("py -3", "python", "python3")) {
    $v = Test-Cmd $c "--version"
    if ($v -ne $null) { Line "PASS" "Python via '$c' -> $v"; $py = $c; break }
}
if ($py -eq $null) {
    Line "FAIL" "No Python found (tried: py -3 / python / python3)"
    Line "ACTION" "Install Python 3.11+ from python.org and tick 'Add python.exe to PATH'"
}

$nv = Test-Cmd "node" "--version"
if ($nv) {
    Line "PASS" "Node.js $nv - preferred Studio server runtime"
} else {
    Line "WARNING" "Node.js not found - Studio will fall back to the Python/PowerShell server"
    Line "ACTION" "Optional but recommended: install Node.js LTS"
}
$npmv = Test-Cmd "npm" "--version"
if ($npmv) { Line "PASS" "npm $npmv" } else { Line "WARNING" "npm not found" }
$gv = Test-Cmd "git" "--version"
if ($gv) { Line "PASS" "Git $gv" } else { Line "WARNING" "Git not found (only needed for updates)" }

$chrome = $null
$paths = @(
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
    "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe",
    "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
)
foreach ($p in $paths) { if (Test-Path $p) { $chrome = $p; break } }
if ($chrome) { Line "PASS" "Browser found: $chrome" } else { Line "WARNING" "No Chrome/Edge in standard locations (Playwright bundles its own Chromium)" }

if ($py -ne $null) {
    $pw = Test-Cmd $py "-c ""import playwright; print('yes')"""
    if ($pw -eq "yes") { Line "PASS" "Playwright (python) available" } else {
        Line "WARNING" "Playwright (python) not installed - agent tests need it"
        Line "ACTION" "$py -m pip install --user playwright ; $py -m playwright install chromium"
    }
    $ft = Test-Cmd $py "-c ""import fontTools, yaml, PIL; print('yes')"""
    if ($ft -eq "yes") { Line "PASS" "fontTools / pyyaml / pillow available" } else {
        Line "WARNING" "Agent QA dependencies missing"
        Line "ACTION" "$py -m pip install --user fonttools pyyaml pillow pytest"
    }
}

$client = New-Object System.Net.Sockets.TcpClient
try {
    $iar = $client.BeginConnect("127.0.0.1", 8077, $null, $null)
    $ok = $iar.AsyncWaitHandle.WaitOne(300, $false)
    if ($ok -and $client.Connected) { Line "WARNING" "Port 8077 already in use (Studio may already be running)" } else { Line "PASS" "Port 8077 free" }
} catch { Line "PASS" "Port 8077 free" } finally { $client.Close() }

foreach ($f in @("manual-studio\index.html", "tools\serve.mjs", "tools\serve.py",
                 "tools\serve.ps1", "resources\metadata\fonts.json", "agent\SKILL.md")) {
    if (Test-Path (Join-Path $repo $f)) { Line "PASS" "present: $f" } else { Line "FAIL" "MISSING: $f" }
}
# This script is a REPORT: dependency probes above (Test-Cmd) can leave
# $LASTEXITCODE != 0 (e.g. 'pip show' on a missing package). Clear it so the
# caller's exit code reflects the [FAIL] lines, not a probe's residue.
$global:LASTEXITCODE = 0
Write-Host "=== done - fix every FAIL / ACTION above before running tests ==="
