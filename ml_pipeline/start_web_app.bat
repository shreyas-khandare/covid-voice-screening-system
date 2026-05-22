@echo off
echo Starting COVID Voice Detection Web Application...
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

REM Check if required files exist
if not exist "app.py" (
    echo Error: app.py not found
    echo Please run this script from the ml_pipeline directory
    pause
    exit /b 1
)

if not exist "models" (
    echo Error: models directory not found
    echo Please run the training pipeline first: python run_pipeline.py
    pause
    exit /b 1
)

REM Install dependencies if needed
echo Checking dependencies...
pip install -r requirements.txt

REM Start the web application
echo.
echo Starting web server...
echo Access the application at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python run_web_app.py

pause
