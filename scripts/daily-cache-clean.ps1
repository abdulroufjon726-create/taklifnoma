# =============================================================================
#  Kunlik kesh tozalash (Windows / PowerShell)
#
#  Faqat KESHLARNI tozalaydi. Ma'lumotlarga (taklifnomalar, baza, rasmlar,
#  db.sqlite3, migrations) tegmaydi.
#
#  Ishlatish:
#    powershell -NoProfile -ExecutionPolicy Bypass -File scripts\daily-cache-clean.ps1
#    powershell -NoProfile -ExecutionPolicy Bypass -File scripts\daily-cache-clean.ps1 -DryRun
#
#  Har kuni avtomatik (Task Scheduler, 03:00):
#    schtasks /Create /TN "Taklifnoma kesh tozalash" /SC DAILY /ST 03:00 ^
#      /TR "powershell -NoProfile -ExecutionPolicy Bypass -File \"C:\yo'l\taklifnoma\scripts\daily-cache-clean.ps1\""
# =============================================================================
[CmdletBinding()]
param([switch]$DryRun)

$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$Log = Join-Path $Root 'cache-clean.log'

# Himoya: faqat quyidagi kesh papkalari o'chiriladi.
$CacheNames = @('__pycache__', '.vite', '.cache')
$SkipSegments = @('node_modules', '.venv', 'venv')

function Write-Log([string]$Line) {
  $stamp = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
  Add-Content -LiteralPath $Log -Value "$stamp  $Line" -Encoding UTF8
}

# Log 200 KB dan oshsa qisqartiriladi (bu kesh emas, faqat jurnal).
if (Test-Path -LiteralPath $Log) {
  if ((Get-Item -LiteralPath $Log).Length -gt 204800) {
    Get-Content -LiteralPath $Log -Tail 400 | Set-Content -LiteralPath $Log -Encoding UTF8
  }
}

$removedDirs = 0
$removedFiles = 0

# ---- 1) __pycache__ papkalari va *.pyc ---------------------------------------
$dirs = Get-ChildItem -LiteralPath $Root -Directory -Recurse -Force -ErrorAction SilentlyContinue |
  Where-Object {
    $_.Name -eq '__pycache__' -and
    -not ($_.FullName -split '[\\/]' | Where-Object { $SkipSegments -contains $_ })
  }

foreach ($dir in $dirs) {
  if ($DryRun) {
    Write-Host "[dry] papka: $($dir.FullName.Substring($Root.Length + 1))"
  } else {
    Remove-Item -LiteralPath $dir.FullName -Recurse -Force -ErrorAction SilentlyContinue
  }
  $removedDirs++
}

$pyc = Get-ChildItem -LiteralPath $Root -Recurse -Force -Filter '*.pyc' -File -ErrorAction SilentlyContinue |
  Where-Object { -not ($_.FullName -split '[\\/]' | Where-Object { $SkipSegments -contains $_ }) }

foreach ($file in $pyc) {
  if ($DryRun) {
    Write-Host "[dry] fayl: $($file.FullName.Substring($Root.Length + 1))"
  } else {
    Remove-Item -LiteralPath $file.FullName -Force -ErrorAction SilentlyContinue
  }
  $removedFiles++
}

# ---- 2) Vite / Node kesh papkalari ------------------------------------------
$viteCaches = @(
  (Join-Path $Root 'frontend\node_modules\.vite'),
  (Join-Path $Root 'frontend\node_modules\.cache'),
  (Join-Path $Root 'frontend\.vite')
)
foreach ($path in $viteCaches) {
  if (-not (Test-Path -LiteralPath $path)) { continue }
  if ($DryRun) {
    Write-Host "[dry] papka: $($path.Substring($Root.Length + 1))"
  } else {
    Remove-Item -LiteralPath $path -Recurse -Force -ErrorAction SilentlyContinue
  }
  $removedDirs++
}

# ---- 3) Django kesh + muddati o'tgan sessiyalar -----------------------------
$manage = Join-Path $Root 'backend\manage.py'
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) { $python = Get-Command py -ErrorAction SilentlyContinue }

if ($python -and (Test-Path -LiteralPath $manage)) {
  Push-Location (Join-Path $Root 'backend')
  try {
    $env:PYTHONUTF8 = '1'
    $env:PYTHONIOENCODING = 'utf-8'
    if ($DryRun) {
      Write-Host '[dry] Django: cache.clear() + clearsessions'
    } else {
      & $python.Source manage.py shell -c "from django.core.cache import cache; cache.clear()" 2>$null | Out-Null
      # clearsessions faqat muddati o'tgan sessiyalarni o'chiradi.
      & $python.Source manage.py clearsessions 2>$null | Out-Null
    }
  } finally {
    Pop-Location
  }
}

$summary = "papka: $removedDirs, fayl: $removedFiles"
if ($DryRun) {
  Write-Host "Sinov rejimi (hech narsa o'chirilmadi) - $summary"
} else {
  Write-Host "Kesh tozalandi - $summary"
  Write-Log "kesh tozalandi - $summary"
}
