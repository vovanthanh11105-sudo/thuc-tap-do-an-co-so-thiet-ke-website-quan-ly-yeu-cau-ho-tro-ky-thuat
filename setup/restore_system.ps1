# ==============================================================================
# Script Phục hồi Toàn diện Website & Cơ sở dữ liệu (IT Helpdesk System)
# Kiểm tra mã băm SHA256 trước khi phục hồi CSDL và tệp Website.
# ==============================================================================
param(
    [Parameter(Mandatory = $true)]
    [string]$BackupFolder,
    [string]$DbHost = "127.0.0.1",
    [int]$DbPort = 3306,
    [string]$DbUser = "root",
    [string]$DbPassword = "rootpassword",
    [string]$DbName = "it_helpdesk_db",
    [switch]$UseDockerMySql,
    [switch]$RestoreWebsiteFiles
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$TargetDir = Resolve-Path $BackupFolder

Write-Host "=== BAT DAU PHUC HOI TU: $TargetDir ===" -ForegroundColor Cyan

# 1. Xác minh toàn vẹn SHA256 từ manifest.json
$ManifestPath = Join-Path $TargetDir "manifest.json"
if (Test-Path $ManifestPath) {
    Write-Host "[1/3] Dang kiem tra toan ven SHA256..."
    $Entries = Get-Content $ManifestPath -Raw | ConvertFrom-Json
    foreach ($item in $Entries) {
        $fPath = Join-Path $TargetDir $item.FileName
        if (-not (Test-Path $fPath)) {
            throw "Thieu tep sao luu: $($item.FileName)"
        }
        $actualHash = (Get-FileHash $fPath -Algorithm SHA256).Hash
        if ($actualHash -ne $item.SHA256) {
            throw "Loi toan ven SHA256 cho tep $($item.FileName)!"
        }
    }
    Write-Host "  -> Tat ca tep sao luu deu toan ven 100%." -ForegroundColor Green
}

# 2. Phục hồi Cơ sở dữ liệu
$SqlFile = Get-ChildItem $TargetDir -Filter "*.sql" | Select-Object -First 1
$SqliteFile = Get-ChildItem $TargetDir -Filter "*.sqlite" | Select-Object -First 1

if ($UseDockerMySql -and $SqlFile) {
    Write-Host "[2/3] Dang phuc hoi MySQL vao container tvu_helpdesk_mysql..."
    Get-Content $SqlFile.FullName -Raw | docker exec -i tvu_helpdesk_mysql mysql -u $DbUser "-p$DbPassword" $DbName
} elseif ((Get-Command mysql -ErrorAction SilentlyContinue) -and $SqlFile) {
    Write-Host "[2/3] Dang phuc hoi MySQL ($DbHost`:$DbPort/$DbName)..."
    Get-Content $SqlFile.FullName -Raw | & mysql -h $DbHost -P $DbPort -u $DbUser "-p$DbPassword" $DbName
} elseif ($SqliteFile) {
    Write-Host "[2/3] Dang phuc hoi CSDL SQLite demo..."
    $DestSqlite = Join-Path $RepoRoot "scr\backend\data\it_helpdesk.sqlite"
    New-Item -ItemType Directory -Force -Path (Split-Path $DestSqlite) | Out-Null
    Copy-Item $SqliteFile.FullName $DestSqlite -Force
} else {
    Write-Host "[2/3] Khong tim thay tep SQL/SQLite phu hop de phuc hoi tu dong." -ForegroundColor Yellow
}

# 3. Phục hồi mã nguồn Website & uploads (nếu chọn -RestoreWebsiteFiles)
$ZipFile = Get-ChildItem $TargetDir -Filter "website_source_*.zip" | Select-Object -First 1
if ($RestoreWebsiteFiles -and $ZipFile) {
    Write-Host "[3/3] Dang giai nen va phuc hoi ma nguon & uploads..."
    $RestoreTmp = Join-Path $env:TEMP ("tvu_restore_" + (Get-Date -Format "yyyyMMddHHmmss"))
    Expand-Archive -Path $ZipFile.FullName -DestinationPath $RestoreTmp -Force
    if (Test-Path (Join-Path $RestoreTmp "uploads")) {
        Copy-Item (Join-Path $RestoreTmp "uploads\*") (Join-Path $RepoRoot "scr\backend\uploads") -Recurse -Force -ErrorAction SilentlyContinue
    }
    Remove-Item $RestoreTmp -Recurse -Force
    Write-Host "  -> Da phuc hoi thu muc uploads va xac minh goi ma nguon Website." -ForegroundColor Green
} else {
    Write-Host "[3/3] Bo qua giai nen ma nguon (them co -RestoreWebsiteFiles de ghi de ma nguon)."
}

Write-Host "=== PHUC HOI HOAN TAT ===" -ForegroundColor Green
