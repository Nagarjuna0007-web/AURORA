@echo off
title AURORA
cd /d "%~dp0"

rem Start Ollama if it is not already answering
curl -s http://127.0.0.1:11434 >nul 2>&1 || start "" /min ollama serve

rem Open the browser after the server has had time to load
start "" /min cmd /c "ping -n 11 127.0.0.1 >nul & start http://127.0.0.1:8000"

echo Starting AURORA on http://127.0.0.1:8000 ...
".venv\Scripts\python.exe" -m backend.api
echo.
echo AURORA stopped. Press any key to close.
pause >nul