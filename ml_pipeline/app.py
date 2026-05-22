"""
Flask Web Application for COVID Voice Detection

This application provides a web interface for users to upload voice samples
and get COVID-19 analysis results using the trained machine learning model.
"""

import os
import logging
from pathlib import Path
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import tempfile
import json

from inference import CovidVoiceDetector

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

# Initialize Flask app
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
app.secret_key = 'covid_voice_detection_secret_key'

# Create upload directory
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize the COVID voice detector
covid_detector = None

def initialize_detector():
    """Initialize the COVID voice detector with the trained model."""
    global covid_detector
    
    try:
        # Find the latest model directory
        models_dir = Path("models")
        model_dirs = [d for d in models_dir.iterdir() if d.is_dir() and "random_forest" in d.name]
        
        if not model_dirs:
            logger.error("No trained model found in models directory")
            return False
        
        # Get the most recent model
        latest_model = max(model_dirs, key=lambda x: x.stat().st_mtime)
        logger.info(f"Loading model from: {latest_model}")
        
        covid_detector = CovidVoiceDetector(str(latest_model))
        
        if covid_detector.model is None:
            logger.error("Failed to load the model")
            return False
        
        logger.info("COVID voice detector initialized successfully")
        return True
        
    except Exception as e:
        logger.error(f"Error initializing detector: {str(e)}")
        return False

@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """Render the dashboard page."""
    return render_template('dashboard.html')

@app.route('/results')
def results():
    """Render the results page."""
    return render_template('results.html')

@app.route('/analyze', methods=['POST'])
def analyze_audio():
    """
    Analyze uploaded audio file for COVID-19 symptoms.
    
    Returns:
        JSON response with analysis results
    """
    if covid_detector is None:
        return jsonify({"error": "Model not loaded. Please contact administrator."}), 500
    
    if 'audio' not in request.files:
        return jsonify({"error": "No audio file provided"}), 400
    
    file = request.files['audio']
    
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if not file.filename.lower().endswith(('.wav', '.mp3', '.m4a', '.flac', '.ogg')):
        return jsonify({"error": "Unsupported audio format. Please use WAV, MP3, M4A, FLAC, or OGG."}), 400
    
    try:
        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        temp_path = os.path.join(app.config['UPLOAD_FOLDER'], f"temp_{filename}")
        file.save(temp_path)
        
        logger.info(f"Processing audio file: {filename}")
        
        # Analyze the audio
        result = covid_detector.predict_from_file(temp_path)
        
        # Clean up temporary file
        os.remove(temp_path)
        
        if "error" in result:
            logger.error(f"Analysis error: {result['error']}")
            return jsonify({"error": f"Analysis failed: {result['error']}"}), 500
        
        logger.info(f"Analysis completed: {result['label']} (confidence: {result.get('probability', 'N/A')})")
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"Error processing audio: {str(e)}")
        return jsonify({"error": f"Processing error: {str(e)}"}), 500

@app.route('/health')
def health_check():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "model_loaded": covid_detector is not None and covid_detector.model is not None
    })

@app.route('/model_info')
def model_info():
    """Get information about the loaded model."""
    if covid_detector is None or covid_detector.model is None:
        return jsonify({"error": "Model not loaded"}), 500
    
    try:
        # Try to get model information
        model_info = {
            "model_type": type(covid_detector.model).__name__,
            "feature_count": len(covid_detector.feature_names) if covid_detector.feature_names else "Unknown"
        }
        
        # Try to load metrics if available
        try:
            models_dir = Path("models")
            model_dirs = [d for d in models_dir.iterdir() if d.is_dir() and "random_forest" in d.name]
            if model_dirs:
                latest_model = max(model_dirs, key=lambda x: x.stat().st_mtime)
                metrics_path = latest_model / "metrics.json"
                if metrics_path.exists():
                    with open(metrics_path, 'r') as f:
                        metrics = json.load(f)
                        model_info["metrics"] = metrics
        except Exception as e:
            logger.warning(f"Could not load model metrics: {e}")
        
        return jsonify(model_info)
        
    except Exception as e:
        logger.error(f"Error getting model info: {str(e)}")
        return jsonify({"error": f"Could not retrieve model information: {str(e)}"}), 500

@app.route('/api/dashboard')
def api_dashboard():
    """Get dashboard statistics."""
    try:
        # In a real application, these would come from a database
        # For now, return mock data
        dashboard_data = {
            "success": True,
            "totalAnalyses": 127,
            "healthyResults": 89,
            "covidIndications": 38,
            "avgAnalysisTime": "3.2s"
        }
        return jsonify(dashboard_data)
    except Exception as e:
        logger.error(f"Error getting dashboard data: {str(e)}")
        return jsonify({"error": "Could not retrieve dashboard data"}), 500

@app.route('/api/activity')
def api_activity():
    """Get recent activity data."""
    try:
        # In a real application, these would come from a database
        # For now, return mock data
        activities = [
            {
                "type": "upload",
                "icon": "upload",
                "title": "Audio file uploaded",
                "description": "voice_sample_001.wav (2.3 MB)",
                "time": "2 minutes ago"
            },
            {
                "type": "analysis",
                "icon": "brain",
                "title": "Analysis completed",
                "description": "Result: Healthy voice pattern (85% confidence)",
                "time": "5 minutes ago"
            },
            {
                "type": "recording",
                "icon": "microphone",
                "title": "Voice recording started",
                "description": "Recording duration: 8 seconds",
                "time": "12 minutes ago"
            }
        ]
        
        return jsonify({
            "success": True,
            "activities": activities
        })
    except Exception as e:
        logger.error(f"Error getting activity data: {str(e)}")
        return jsonify({"error": "Could not retrieve activity data"}), 500

@app.errorhandler(413)
def too_large(e):
    """Handle file too large error."""
    return jsonify({"error": "File too large. Maximum size is 10MB."}), 413

@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors."""
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle internal server errors."""
    logger.error(f"Internal server error: {str(e)}")
    return jsonify({"error": "Internal server error. Please try again."}), 500

if __name__ == '__main__':
    # Initialize the detector
    if not initialize_detector():
        logger.error("Failed to initialize COVID voice detector. Please check model files.")
        exit(1)
    
    # Run the Flask app
    logger.info("Starting COVID Voice Detection Web Application")
    app.run(debug=True, host='0.0.0.0', port=5000)
