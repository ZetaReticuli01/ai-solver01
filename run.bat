@echo off
title AI Solver Auto-Runner
color 0A

echo ==========================================
echo       🚀 STARTING AI SOLVER SETUP 🚀
echo ==========================================

:: 1. Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [X] Python is missing!
    echo Please install Python from python.org and check the box "Add Python.exe to PATH".
    pause
    exit
)

:: 2. Install dependencies automatically
echo [*] Installing required packages (Please wait)...
python -m pip install --upgrade pip >nul 2>&1
pip install pyautogui keyboard pillow opencv-python google-generativeai numpy groq >nul 2>&1
echo [*] All dependencies are ready!

:: 3. Setup API Key
echo.
echo 🔑 We need your API Key to run the AI.
set /p GROQ_API_KEY="Paste your Groq API Key here and press Enter: "

:: 4. Run the project
echo.
echo 🟢 Launching AI Solver...
python -m ai_solver.cli

pause