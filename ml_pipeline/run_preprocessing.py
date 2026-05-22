"""
Run the complete preprocessing and feature extraction pipeline
"""

import os
import logging
from pathlib import Path
from preprocessing.audio_preprocessing import AudioPreprocessor
from features.feature_extraction import FeatureExtractor

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("pipeline.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def run_pipeline():
    """Run the complete preprocessing and feature extraction pipeline."""
    
    # Define paths
    base_dir = Path(__file__).parent
    data_dir = base_dir.parent / "corona_data"
    processed_dir = base_dir / "data" / "processed"
    features_dir = base_dir / "features"
    
    # Create directories if they don't exist
    os.makedirs(processed_dir, exist_ok=True)
    os.makedirs(features_dir, exist_ok=True)
    
    logger.info("Starting preprocessing pipeline")
    
    # Step 1: Preprocess audio files
    logger.info("Step 1: Preprocessing audio files")
    preprocessor = AudioPreprocessor(
        data_dir=data_dir,
        output_dir=processed_dir,
        sr=22050,
        frame_length=30,  # 30ms frames
        min_duration=1.0
    )
    
    processed_data = preprocessor.process_dataset()
    metadata_path = processed_dir / "processed_metadata.csv"
    
    # Step 2: Extract features
    logger.info("Step 2: Extracting features")
    extractor = FeatureExtractor(
        input_dir=processed_dir,
        output_dir=features_dir,
        sr=22050,
        n_mfcc=13,
        n_chroma=12
    )
    
    features_df = extractor.process_dataset(metadata_path)
    
    logger.info("Preprocessing pipeline completed")
    logger.info(f"Processed {len(processed_data)} audio samples")
    logger.info(f"Extracted features for {len(features_df)} samples")
    logger.info(f"Features saved to {features_dir / 'extracted_features.csv'}")
    
    return features_df

if __name__ == "__main__":
    run_pipeline()
