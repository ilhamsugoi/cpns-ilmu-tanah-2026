# Update Excel, CSV, and web dataset from spf.json
$ErrorActionPreference = "Stop"

if (-not (Test-Path ".\spf.json")) {
    Write-Error "File spf.json tidak ditemukan di folder ini. Simpan dulu dari https://api-rekrutmen.bkn.go.id/portal/api/spf"
    exit 1
}

Write-Host "[1/2] Menjalankan export_formasi_ilmu_tanah.py..." -ForegroundColor Cyan
python .\export_formasi_ilmu_tanah.py

Write-Host "[2/2] Menjalankan build_web_data.py..." -ForegroundColor Cyan
python .\build_web_data.py

Write-Host "`nSelesai! Cek perubahan Git di bawah ini:" -ForegroundColor Green
git status -s
