# start_new_servers.ps1
Write-Host "==========================================" -ForegroundColor Yellow
Write-Host "   Kerala Election Django/Angular System   " -ForegroundColor Yellow
Write-Host "==========================================" -ForegroundColor Yellow
Write-Host ""

$BASE_DIR = $PSScriptRoot

# Start Backend (Django)
Write-Host "[1/2] Starting Backend (Django)..." -ForegroundColor Cyan
Write-Host "Conda Env: kerala-django" -ForegroundColor Gray
Start-Process powershell -ArgumentList "-NoExit", "-Command", "conda activate kerala-django; Set-Location '$BASE_DIR\backend-django'; python manage.py runserver"

# Start Frontend (Angular)
Write-Host "[2/2] Starting Frontend (Angular)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location '$BASE_DIR\frontend-angular'; ng serve"

Write-Host ""
Write-Host "==========================================" -ForegroundColor Green
Write-Host "   All servers launched in separate windows" -ForegroundColor Green
Write-Host "   Backend: http://localhost:8000" -ForegroundColor Green
Write-Host "   Frontend: http://localhost:4200" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green
Write-Host ""
pause
