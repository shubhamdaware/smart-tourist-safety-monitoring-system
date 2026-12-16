@echo off
title Smart Tourist Safety Monitoring & Incident Response System
color 0B
echo ======================================================================
echo   SMART TOURIST SAFETY MONITORING & INCIDENT RESPONSE SYSTEM
echo   JSPM University Pune - Final Year B.Tech CSE Project
echo ======================================================================
echo.

echo [*] Attempting USB Android device bridge (ADB reverse)...
where adb >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    adb reverse tcp:8000 tcp:8000 >nul 2>&1
    echo [+] USB Bridge established via system ADB.
) else (
    if exist "%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe" (
        "%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe" reverse tcp:8000 tcp:8000 >nul 2>&1
        echo [+] USB Bridge established via Android SDK ADB.
    ) else (
        echo [i] Note: USB ADB not found. Wi-Fi Auto-Discovery will be used.
    )
)

echo.
echo [*] Starting FastAPI Backend + WebSocket Server + Zero-Config Beacon...
python run_server.py

pause
