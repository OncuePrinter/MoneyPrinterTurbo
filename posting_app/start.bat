@echo off
title Posting app
set "APP=%~dp0__main__.py"
py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>nul
if not errorlevel 1 goto run
echo This app needs Python, a free program from python.org.
choice /m "Install it now"
if errorlevel 2 goto end
winget install --id Python.Python.3.13 --exact --scope user
set "PATH=%LOCALAPPDATA%\Programs\Python\Launcher;%PATH%"
py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>nul
if not errorlevel 1 goto run
echo.
echo Python is not ready yet. Close this window and open start.bat again.
goto end
:run
py -3 "%APP%"
:end
pause
