# ==============================================================================
# Script Cài đặt và Khởi chạy nhanh Website Quản lý Yêu cầu Hỗ trợ Kỹ thuật
# ==============================================================================
$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..")

Write-Host "=== CAI DAT & KHOI CHAY HE THONG TVU IT HELPDESK ===" -ForegroundColor Cyan

# 1. Cài đặt Backend
Write-Host "[1/3] Kiem tra & cai dat thu vien Backend (Node.js + Express)..."
Set-Location (Join-Path $RepoRoot "scr\backend")
if (-not (Test-Path "node_modules")) {
    npm.cmd install
}
if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
}

# 2. Cài đặt & Build Frontend Angular
Write-Host "[2/3] Kiem tra & bien dich Frontend (Angular)..."
Set-Location (Join-Path $RepoRoot "scr\frontend")
if (-not (Test-Path "node_modules")) {
    npm.cmd install
}
if (-not (Test-Path "dist\it-helpdesk\browser\index.html")) {
    npm.cmd run build
}

# 3. Khởi chạy Server hợp nhất (API + Angular SPA trên cổng 3000)
Write-Host "[3/3] Khoi chay may chu tai http://localhost:3000 ..." -ForegroundColor Green
Set-Location (Join-Path $RepoRoot "scr\backend")
node src/server.js
