
@echo off
cd /d "%~dp0"

echo =================================
echo       VLSMCLI SETUP
echo =================================

if not exist ".venv\Scripts\python.exe" (
    echo Creating virtual environment...
    py -m venv .venv
    if errorlevel 1 goto error
)

echo Installing dependencies...
".venv\Scripts\python.exe" -m pip install -r requirements.txt

if errorlevel 1 goto error

echo.
echo Setup completed successfully!
echo You can now run run.bat
pause
exit /b 0

:error
echo.
echo Setup failed. Please check Python installation.
pause
exit /b 1
