@echo off
setlocal

cd /d "%~dp0"

set "PORT=8797"
set "URL=http://127.0.0.1:%PORT%/index.html"

where py >nul 2>&1
if %ERRORLEVEL%==0 (
    set "PYTHON_CMD=py -3"
) else (
    where python >nul 2>&1
    if %ERRORLEVEL%==0 (
        set "PYTHON_CMD=python"
    ) else (
        echo [ERROR] Python 3 was not found in PATH. Please install Python 3 and try again.
        pause
        exit /b 1
    )
)

echo Starting Board Exam Study Hub on %URL% ...
start "" cmd /c "timeout /t 2 /nobreak >nul && start \"\" \"%URL%\""
%PYTHON_CMD% "%~dp0serve.py" --port %PORT%

endlocal
