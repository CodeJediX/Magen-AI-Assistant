@echo off
title Magen AI Core
color 0b

echo ==================================================
echo        INITIALIZING MAGEN AI SYSTEM...
echo ==================================================
echo.
echo [1/3] Loading Python Modules...
echo [2/3] Connecting to Camera and Audio...
echo [3/3] Launching Holographic Interface...
echo.

:: This runs your app and keeps the window open if there is an error
python app.py

pause