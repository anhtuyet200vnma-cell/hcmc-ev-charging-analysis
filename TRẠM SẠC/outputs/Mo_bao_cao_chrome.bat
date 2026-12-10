@echo off
setlocal
set "PYTHON=C:\Users\NGHIA\AppData\Local\Programs\Python\Python313\python.exe"
if exist "%PYTHON%" (
  "%PYTHON%" "%~dp0open_report_server.py"
) else (
  py -3 "%~dp0open_report_server.py"
)
if errorlevel 1 pause
