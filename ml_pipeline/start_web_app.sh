#!/bin/bash

echo "Starting COVID Voice Detection Web Application..."
echo

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 is not installed or not in PATH"
    echo "Please install Python3 and try again"
    exit 1
fi

# Check if required files exist
if [ ! -f "app.py" ]; then
    echo "Error: app.py not found"
    echo "Please run this script from the ml_pipeline directory"
    exit 1
fi

if [ ! -d "models" ]; then
    echo "Error: models directory not found"
    echo "Please run the training pipeline first: python3 run_pipeline.py"
    exit 1
fi

# Install dependencies if needed
echo "Checking dependencies..."
pip3 install -r requirements.txt

# Start the web application
echo
echo "Starting web server..."
echo "Access the application at: http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo

python3 run_web_app.py
