@echo off
title Install Project Dependencies
color 0A
echo ======================================================================
echo   SMART TOURIST SAFETY MONITORING & INCIDENT RESPONSE SYSTEM
echo   Installing Backend Dependencies (FastAPI, Scikit-Learn, ReportLab)...
echo ======================================================================
echo.
pip install -r requirements.txt
echo.
echo ======================================================================
echo   Installation Complete! You can now run START_SYSTEM.bat
echo ======================================================================
pause
