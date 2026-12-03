# ==============================================================================
# Script Sao lưu Toàn diện Website & Cơ sở dữ liệu (IT Helpdesk System)
# Hỗ trợ:
#   1) Sao lưu CSDL MySQL bằng mysqldump (hoặc container Docker MySQL)
#   2) Sao lưu CSDL SQLite cục bộ (khi chạy chế độ demo)
#   3) Đóng gói toàn bộ mã nguồn Website, tệp cấu hình và thư mục uploads (.zip)
# ==============================================================================
param(
    [string]$OutputRoot = ".\backups",
    [string]$DbHost = "127.0.0.1",
    [int]$DbPort = 3306,
    [string]$DbUser = "root",
    [string]$DbPassword = "rootpassword",
    [string]$DbName = "it_helpdesk_db",
    [switch]$UseDockerMySql
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")
$Stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$BackupDir = Join-Path (Join-Path $RepoRoot $OutputRoot) "full_backup_$Stamp"
New-Item -ItemType Directory -Force -Path $BackupDir | Out-Null

Write-Host "=== BAT DAU SAO LUU WEBSITE VA CO SO DU LIEU ($Stamp) ===" -ForegroundColor Cyan

# 1. Sao lưu Cơ sở dữ liệu
$SqlDumpPath = Join-Path $BackupDir "${DbName}_${Stamp}.sql"
$DbBackedUp = $false

if ($UseDockerMySql) {
    Write-Host "[1/3] Dang sao luu MySQL tu container Docker tvu_helpdesk_mysql..."
    docker exec tvu_helpdesk_mysql mysqldump -u $DbUser "-p$DbPassword" --routines --triggers $DbName | Out-File -FilePath $SqlDumpPath -Encoding utf8
    $DbBackedUp = $true
} elseif (Get-Command mysqldump -ErrorAction SilentlyContinue) {
    Write-Host "[1/3] Dang sao luu MySQL ($DbHost`:$DbPort/$DbName) bang mysqldump..."
    & mysqldump -h $DbHost -P $DbPort -u $DbUser "-p$DbPassword" --routines --triggers $DbName | Out-File -FilePath $SqlDumpPath -Encoding utf8
    $DbBackedUp = $true
}

$SqliteFile = Join-Path $RepoRoot "scr\backend\data\it_helpdesk.sqlite"
if (Test-Path $SqliteFile) {
    Write-Host "[1/3] Phat hien CSDL SQLite demo -> Sao chep it_helpdesk.sqlite..."
    Copy-Item $SqliteFile (Join-Path $BackupDir "it_helpdesk_${Stamp}.sqlite") -Force
    $DbBackedUp = $true
}

if (-not $DbBackedUp) {
    Write-Host "[1/3] Khong tim thay mysqldump/SQLite dang chay -> Sao luu schema_and_seed.sql chuan..." -ForegroundColor Yellow
    Copy-Item (Join-Path $RepoRoot "setup\schema_and_seed.sql") $SqlDumpPath -Force
}

# 2. Sao lưu mã nguồn Website & tệp tải lên
Write-Host "[2/3] Dang dong goi ma nguon Website (Backend + Frontend + Uploads)..."
$TempStage = Join-Path $env:TEMP "tvu_helpdesk_stage_$Stamp"
New-Item -ItemType Directory -Force -Path $TempStage | Out-Null

Copy-Item (Join-Path $RepoRoot "scr\backend\src") (Join-Path $TempStage "backend_src") -Recurse -Force
Copy-Item (Join-Path $RepoRoot "scr\backend\package.json") (Join-Path $TempStage "backend_package.json") -Force
Copy-Item (Join-Path $RepoRoot "scr\frontend\src") (Join-Path $TempStage "frontend_src") -Recurse -Force
Copy-Item (Join-Path $RepoRoot "scr\frontend\package.json") (Join-Path $TempStage "frontend_package.json") -Force
Copy-Item (Join-Path $RepoRoot "scr\database") (Join-Path $TempStage "database") -Recurse -Force
if (Test-Path (Join-Path $RepoRoot "scr\backend\uploads")) {
    Copy-Item (Join-Path $RepoRoot "scr\backend\uploads") (Join-Path $TempStage "uploads") -Recurse -Force
}

$WebsiteZip = Join-Path $BackupDir "website_source_${Stamp}.zip"
Compress-Archive -Path "$TempStage\*" -DestinationPath $WebsiteZip -Force
Remove-Item $TempStage -Recurse -Force

# 3. Tạo biên bản kiểm tra toàn vẹn (SHA256 Manifest)
Write-Host "[3/3] Dang tao manifest kiem tra toan ven SHA256..."
$Manifest = Get-ChildItem $BackupDir -File | ForEach-Object {
    $hash = (Get-FileHash $_.FullName -Algorithm SHA256).Hash
    [PSCustomObject]@{
        FileName = $_.Name
        SizeBytes = $_.Length
        SHA256 = $hash
        CreatedAt = $Stamp
    }
}
$Manifest | ConvertTo-Json -Depth 3 | Out-File -FilePath (Join-Path $BackupDir "manifest.json") -Encoding utf8

Write-Host "=== SAO LUU HOAN TAT TAI: $BackupDir ===" -ForegroundColor Green
Get-ChildItem $BackupDir | Format-Table Name, Length, LastWriteTime
