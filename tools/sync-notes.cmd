@echo off
chcp 65001 >nul
setlocal
set "PY=C:\Users\pamphile\AppData\Local\Programs\Python\Python311\python.exe"
if not exist "%PY%" set "PY=python"

if /i "%~1"=="publish" goto :publish

echo [genlab] ingest + register + rebuild ai-notes.html ...
"%PY%" "%~dp0notes_sync.py" all
echo.
echo [ok] done. to publish: tools\sync-notes.cmd publish "your message"
pause
goto :eof

:publish
echo [genlab] git add / commit / push ...
"%PY%" "%~dp0notes_sync.py" publish --message "%~2"
pause
