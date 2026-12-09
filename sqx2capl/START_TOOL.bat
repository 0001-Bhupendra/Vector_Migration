@echo off
rem Starts sqx2capl (window). Needs Python 3.10 or newer, no extra packages.
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (py -3 sqx2capl.py %*) else (python sqx2capl.py %*)
if errorlevel 1 pause
