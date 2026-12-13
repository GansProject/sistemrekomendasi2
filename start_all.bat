@echo off
echo Starting Music Recommendation Dashboard...
echo.
echo [1/2] Starting Backend API...
start "Backend API" cmd /k "cd /d "C:\Users\AR\Downloads\tugas big data" && python backend_api.py"
timeout /t 3 /nobreak >nul
echo [2/2] Starting Frontend...
start "React Frontend" cmd /k "cd /d "C:\Users\AR\Downloads\tugas big data\music-dashboard-frontend" && npm start"
echo.
echo Dashboard is starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
pause
