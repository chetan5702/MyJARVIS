@echo off
title Voice Control System - Installer
color 0A

echo.
echo  =====================================================
echo   WINDOWS VOICE CONTROL SYSTEM - INSTALLER
echo  =====================================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo  [ERROR] Python is not installed!
    echo.
    echo  Please download and install Python from:
    echo  https://www.python.org/downloads/
    echo  (Check "Add Python to PATH" during install)
    echo.
    pause
    exit /b 1
)

echo  [OK] Python found
echo.

:: Upgrade pip
echo  [1/3] Upgrading pip...
python -m pip install --upgrade pip --quiet
echo  Done.
echo.

:: Install PyAudio (requires special wheel on Windows)
echo  [2/3] Installing PyAudio (microphone support)...
pip install pipwin --quiet
pipwin install pyaudio --quiet
if %errorlevel% neq 0 (
    echo  Trying alternate PyAudio install...
    pip install pyaudio --quiet
)
echo  Done.
echo.

:: Install all other requirements
echo  [3/3] Installing remaining libraries...
pip install SpeechRecognition pyttsx3 pyautogui psutil pyperclip Pillow --quiet
echo  Done.
echo.

echo  =====================================================
echo   INSTALLATION COMPLETE!
echo  =====================================================
echo.
echo  Double-click RUN.bat to start the voice assistant.
echo.
pause