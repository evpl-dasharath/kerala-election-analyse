@echo off
SETLOCAL
echo ==========================================
echo   Kerala Election Analysis System 2025
echo ==========================================
echo.

:: Get the directory of this script
SET "BASE_DIR=%~dp0"
cd /d "%BASE_DIR%"

echo [1/2] Starting Backend (Flask)...
echo Conda Env: kerala_election
start "Kerala Election Backend" cmd /k "conda activate kerala_election && python flask_api_backend.py"

echo [2/2] Starting Frontend (Vite)...
cd frontend
start "Kerala Election Frontend" cmd /k "npm run dev"

echo.
echo ==========================================
echo   All servers launched in separate windows
echo   Backend: http://localhost:5000
echo   Frontend: check the Vite terminal for URL
echo ==========================================
echo.
pause
