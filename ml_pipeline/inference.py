"""
Inference Module for COVID Voice Detection

This module provides functionality for making predictions on new audio samples
using the trained model. It can be integrated with the FastAPI backend.
"""

import os
import numpy as np
import librosa
import joblib
import json
import logging
from pathlib import Path
import tempfile
from features.feature_extraction import FeatureExtractor

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("inference.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class CovidVoiceDetector:
    """Class for COVID voice detection using a trained model."""
    
    def __init__(self, model_dir=None):
        """
        Initialize the COVID voice detector.
        
        Args:
            model_dir (str): Path to the directory containing the model and metadata
        """
        self.model = None
        self.feature_extractor = None
        self.feature_names = None
        
        if model_dir:
            self.load_model(model_dir)
    
    def load_model(self, model_dir):
        """
        Load a trained model and its metadata.
        
        Args:
            model_dir (str): Path to the directory containing the model and metadata
            
        Returns:
            bool: True if model was loaded successfully, False otherwise
        """
        model_dir = Path(model_dir)
        
        try:
            # Find model file (assuming there's only one .joblib file)
            model_files = list(model_dir.glob("*_model.joblib"))
            if not model_files:
                logger.error(f"No model file found in {model_dir}")
                return False
            
            model_path = model_files[0]
            
            # Load model
            self.model = joblib.load(model_path)
            
            # Load feature names
            feature_names_path = model_dir / "feature_names.json"
            if feature_names_path.exists():
                with open(feature_names_path, "r") as f:
                    self.feature_names = json.load(f)
            
            # Load feature extractor
            feature_extractor_path = Path(model_dir).parent.parent / "features" / "feature_extractor.joblib"
            if feature_extractor_path.exists():
                self.feature_extractor = joblib.load(feature_extractor_path)
            else:
                logger.warning(f"Feature extractor not found at {feature_extractor_path}")
                # Create a default feature extractor
                self.feature_extractor = FeatureExtractor(
                    input_dir="",
                    output_dir="",
                    sr=22050,
                    n_mfcc=13,
                    n_chroma=12
                )
            
            logger.info(f"Model loaded from {model_path}")
            return True
            
        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            return False
    
    def predict_from_file(self, file_path):
        """
        Make a prediction from an audio file.
        
        Args:
            file_path (str): Path to the audio file
            
        Returns:
            dict: Prediction results
        """
        if self.model is None:
            logger.error("Model not loaded")
            return {"error": "Model not loaded"}
        
        try:
            # Extract features
            features = self.feature_extractor.extract_features_from_file(file_path)
            
            if features is None:
                return {"error": "Failed to extract features from audio file"}
            
            # Prepare feature vector
            feature_vector = []
            for feature_name in self.feature_names:
                if feature_name in features:
                    feature_vector.append(features[feature_name])
                else:
                    logger.warning(f"Feature {feature_name} not found")
                    feature_vector.append(0.0)  # Default value
            
            feature_vector = np.array(feature_vector).reshape(1, -1)
            
            # Make prediction
            prediction = self.model.predict(feature_vector)[0]
            
            # Get probability if available
            try:
                probability = self.model.predict_proba(feature_vector)[0][1]
            except:
                probability = None
            
            result = {
                "prediction": int(prediction),
                "label": "COVID Positive" if prediction == 1 else "Healthy",
                "probability": probability
            }
            
            return result
            
        except Exception as e:
            logger.error(f"Error making prediction: {str(e)}")
            return {"error": str(e)}
    
    def predict_from_bytes(self, audio_bytes):
        """
        Make a prediction from audio bytes.
        
        Args:
            audio_bytes (bytes): Audio data as bytes
            
        Returns:
            dict: Prediction results
        """
        if self.model is None:
            logger.error("Model not loaded")
            return {"error": "Model not loaded"}
        
        try:
            # Save bytes to a temporary file
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_file:
                temp_file.write(audio_bytes)
                temp_path = temp_file.name
            
            # Make prediction from the temporary file
            result = self.predict_from_file(temp_path)
            
            # Clean up
            os.unlink(temp_path)
            
            return result
            
        except Exception as e:
            logger.error(f"Error making prediction from bytes: {str(e)}")
            return {"error": str(e)}


# Singleton instance for use in FastAPI
_covid_detector = None

def get_covid_detector(model_dir=None):
    """
    Get or create a singleton instance of CovidVoiceDetector.
    
    Args:
        model_dir (str): Path to the model directory
        
    Returns:
        CovidVoiceDetector: Instance of CovidVoiceDetector
    """
    global _covid_detector
    
    if _covid_detector is None:
        _covid_detector = CovidVoiceDetector(model_dir)
    elif model_dir is not None:
        _covid_detector.load_model(model_dir)
        
    return _covid_detector


if __name__ == "__main__":
    # Example usage
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python inference.py <model_dir> <audio_file>")
        sys.exit(1)
    
    model_dir = sys.argv[1]
    audio_file = sys.argv[2]
    
    detector = CovidVoiceDetector(model_dir)
    result = detector.predict_from_file(audio_file)
    
    print(json.dumps(result, indent=2))
