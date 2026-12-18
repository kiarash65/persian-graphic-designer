# serve.ps1 - built-in PowerShell 5.1 static server (fallback when neither
# Node.js nor Python is installed). Loopback-only, UTF-8, traversal-safe.
#
#   .\tools\serve.ps1 [-Port 8077] [-Root <repo>] [-OpenBrowser]
#
# NOTE (Windows): HttpListener may require a URL ACL reservation for the
# current user. If it fails with an access error, prefer:
#   node tools/serve.mjs            (or)    py -3 tools/serve.py
# Start-Studio.ps1 picks that order automatically.
param(
    [int]$Port = 8077,
    [string]$Root = "",
    [switch]$OpenBrowser
)

$ErrorActionPreference = "Stop"

if ($Root -eq "") {
    if (Test-Path (Join-Path $PSScriptRoot "..\manual-studio\index.html")) {
        $Root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
    } else {
        Write-Host "ERROR: pass -Root <repository path>" -ForegroundColor Red
        exit 1
    }
}

$mime = @{
    ".html" = "text/html; charset=utf-8"; ".css" = "text/css; charset=utf-8"
    ".js"   = "text/javascript; charset=utf-8"; ".mjs" = "text/javascript; charset=utf-8"
    ".json" = "application/json; charset=utf-8"; ".svg" = "image/svg+xml"
    ".png"  = "image/png"; ".jpg" = "image/jpeg"; ".jpeg" = "image/jpeg"
    ".webp" = "image/webp"; ".gif" = "image/gif"; ".ico" = "image/x-icon"
    ".woff" = "font/woff"; ".woff2" = "font/woff2"; ".ttf" = "font/ttf"
    ".otf"  = "font/otf"; ".pdf" = "application/pdf"; ".wasm" = "application/wasm"
    ".yaml" = "text/yaml; charset=utf-8"; ".md" = "text/markdown; charset=utf-8"
}

$rootFull = [System.IO.Path]::GetFullPath($Root)
$listener = $null
try {
    $listener = New-Object System.Net.HttpListener
    $listener.Prefixes.Add("http://127.0.0.1:$Port/")
    $listener.Start()
} catch {
    Write-Host "ERROR: could not start HttpListener on port $Port" -ForegroundColor Red
    Write-Host "  $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "  On Windows this often needs a URL reservation. Use instead:" -ForegroundColor Yellow
    Write-Host "    node tools\serve.mjs   (or)   py -3 tools\serve.py" -ForegroundColor Yellow
    exit 1
}

Write-Host "persian-graphic-designer local server (PowerShell HttpListener)"
Write-Host "  root:   $rootFull"
Write-Host "  studio: http://127.0.0.1:$Port/manual-studio/"
Write-Host "  Press Ctrl+C to stop."

if ($OpenBrowser) { Start-Process "http://127.0.0.1:$Port/manual-studio/" }

try {
    while ($listener.IsListening) {
        $ctx = $listener.GetContext()
        $raw = $ctx.Request.Url.AbsolutePath
        try {
            $rel = [Uri]::UnescapeDataString($raw)
        } catch { $rel = "/" }
        if ($rel -like "*..*" -or $rel.Contains("\0")) {
            $ctx.Response.StatusCode = 403
            $ctx.Response.Close()
            continue
        }
        $full = [System.IO.Path]::GetFullPath((Join-Path $rootFull ("." + ($rel -replace "/", "\"))))
        if (-not $full.StartsWith($rootFull)) {
            $ctx.Response.StatusCode = 403
            $ctx.Response.Close()
            continue
        }
        if ([System.IO.Directory]::Exists($full)) {
            $full = Join-Path $full "index.html"
        }
        if ([System.IO.File]::Exists($full)) {
            $ext = [System.IO.Path]::GetExtension($full).ToLowerInvariant()
            $ctx.Response.ContentType = if ($mime.ContainsKey($ext)) { $mime[$ext] } else { "application/octet-stream" }
            $bytes = [System.IO.File]::ReadAllBytes($full)
            $ctx.Response.ContentLength64 = $bytes.Length
            $ctx.Response.OutputStream.Write($bytes, 0, $bytes.Length)
        } else {
            $ctx.Response.StatusCode = 404
            $msg = [System.Text.Encoding]::UTF8.GetBytes("404 Not Found")
            $ctx.Response.OutputStream.Write($msg, 0, $msg.Length)
        }
        $ctx.Response.Close()
    }
} finally {
    if ($listener) { $listener.Stop() }
    Write-Host "Server stopped."
}
