#!/usr/bin/env python3
"""
Startup script for the COVID Voice Detection Web Application

This script initializes and runs the Flask web application with proper error handling.
"""

import os
import sys
import logging
from pathlib import Path

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app, initialize_detector

def main():
    """Main function to start the web application."""
    
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("web_app.log"),
            logging.StreamHandler()
        ]
    )
    logger = logging.getLogger(__name__)
    
    logger.info("Starting COVID Voice Detection Web Application")
    
    # Check if model directory exists
    models_dir = Path("models")
    if not models_dir.exists():
        logger.error("Models directory not found. Please run the training pipeline first.")
        sys.exit(1)
    
    # Check if there are any trained models
    model_dirs = [d for d in models_dir.iterdir() if d.is_dir() and "random_forest" in d.name]
    if not model_dirs:
        logger.error("No trained models found. Please run the training pipeline first.")
        sys.exit(1)
    
    # Initialize the detector
    logger.info("Initializing COVID voice detector...")
    if not initialize_detector():
        logger.error("Failed to initialize COVID voice detector.")
        logger.error("Please ensure you have:")
        logger.error("1. Run the training pipeline (python run_pipeline.py)")
        logger.error("2. Have the required model files in the models directory")
        sys.exit(1)
    
    logger.info("COVID voice detector initialized successfully")
    logger.info("Starting web server...")
    logger.info("Access the application at: http://localhost:5000")
    
    # Run the Flask app
    try:
        app.run(debug=False, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        logger.info("Shutting down web application...")
    except Exception as e:
        logger.error(f"Error running web application: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
