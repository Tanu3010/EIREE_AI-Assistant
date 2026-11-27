@echo off
title EIREE - Intelligent AI Assistant
color 0D

echo ==========================================
echo              E I R E E
echo       Intelligent AI Voice Assistant
echo ==========================================
echo.
echo Initializing EIREE...

cd /d "%~dp0"

call "%USERPROFILE%\anaconda3\Scripts\activate.bat" eiree_ai

if errorlevel 1 (
    echo Unable to activate EIREE environment.
    pause
    exit /b 1
)

python app.py

if errorlevel 1 (
    echo EIREE encountered an error.
    pause
)