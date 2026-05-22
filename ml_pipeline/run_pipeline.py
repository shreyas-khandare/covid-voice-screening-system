"""
Run the complete ML pipeline from preprocessing to model training
"""

import os
import logging
from pathlib import Path
import argparse

from preprocessing.audio_preprocessing import AudioPreprocessor
from features.feature_extraction import FeatureExtractor
from models.model_training import ModelTrainer

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("full_pipeline.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def run_pipeline(skip_preprocessing=False, skip_feature_extraction=False):
    """
    Run the complete ML pipeline.
    
    Args:
        skip_preprocessing (bool): Skip the preprocessing step
        skip_feature_extraction (bool): Skip the feature extraction step
    """
    # Define paths
    base_dir = Path(__file__).parent
    data_dir = base_dir.parent / "corona_data"
    processed_dir = base_dir / "data" / "processed"
    features_dir = base_dir / "features"
    models_dir = base_dir / "models"
    
    # Create directories if they don't exist
    os.makedirs(processed_dir, exist_ok=True)
    os.makedirs(features_dir, exist_ok=True)
    os.makedirs(models_dir, exist_ok=True)
    
    metadata_path = processed_dir / "processed_metadata.csv"
    features_path = features_dir / "extracted_features.csv"
    
    logger.info("Starting ML pipeline")
    
    # Step 1: Preprocess audio files
    if not skip_preprocessing:
        logger.info("Step 1: Preprocessing audio files")
        preprocessor = AudioPreprocessor(
            data_dir=data_dir,
            output_dir=processed_dir,
            sr=22050,
            frame_length=30,  # 30ms frames
            min_duration=1.0
        )
        
        processed_data = preprocessor.process_dataset()
        logger.info(f"Processed {len(processed_data)} audio samples")
    else:
        logger.info("Skipping preprocessing step")
    
    # Step 2: Extract features
    if not skip_feature_extraction:
        logger.info("Step 2: Extracting features")
        extractor = FeatureExtractor(
            input_dir=processed_dir,
            output_dir=features_dir,
            sr=22050,
            n_mfcc=13,
            n_chroma=12
        )
        
        features_df = extractor.process_dataset(metadata_path)
        logger.info(f"Extracted features for {len(features_df)} samples")
    else:
        logger.info("Skipping feature extraction step")
    
    # Step 3: Train and evaluate models
    logger.info("Step 3: Training and evaluating models")
    trainer = ModelTrainer(
        features_path=features_path,
        models_dir=models_dir,
        random_state=42,
        test_size=0.2,
        val_size=0.2
    )
    
    best_model, best_model_path, best_model_name = trainer.train_and_evaluate()
    
    logger.info("ML pipeline completed")
    logger.info(f"Best model: {best_model_name}")
    logger.info(f"Best model path: {best_model_path}")
    
    return best_model_path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the complete ML pipeline")
    parser.add_argument("--skip-preprocessing", action="store_true", help="Skip preprocessing step")
    parser.add_argument("--skip-feature-extraction", action="store_true", help="Skip feature extraction step")
    
    args = parser.parse_args()
    
    run_pipeline(
        skip_preprocessing=args.skip_preprocessing,
        skip_feature_extraction=args.skip_feature_extraction
    )
