# start_servers.ps1
Write-Host "==========================================" -ForegroundColor Yellow
Write-Host "   Kerala Election Analysis System 2025   " -ForegroundColor Yellow
Write-Host "==========================================" -ForegroundColor Yellow
Write-Host ""

$BASE_DIR = $PSScriptRoot

# Start Backend
Write-Host "[1/2] Starting Backend (Flask)..." -ForegroundColor Cyan
Write-Host "Conda Env: kerala_election" -ForegroundColor Gray
Start-Process powershell -ArgumentList "-NoExit", "-Command", "conda activate kerala_election; Set-Location '$BASE_DIR'; python flask_api_backend.py"

# Start Frontend
Write-Host "[2/2] Starting Frontend (Vite)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location '$BASE_DIR\frontend'; npm run dev"

Write-Host ""
Write-Host "==========================================" -ForegroundColor Green
Write-Host "   All servers launched in separate windows" -ForegroundColor Green
Write-Host "   Backend: http://localhost:5000" -ForegroundColor Green
Write-Host "   Frontend: check the terminal for the URL" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green
Write-Host ""
pause
