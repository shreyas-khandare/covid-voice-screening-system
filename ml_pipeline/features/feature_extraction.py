"""
Feature Extraction Module for COVID Voice Detection

This module extracts acoustic features from preprocessed audio files:
- MFCCs (Mel-frequency cepstral coefficients)
- Spectral Centroid
- Chroma Features
- Zero Crossing Rate
- RMS Energy
- Pitch and Tonal features
"""

import os
import numpy as np
import pandas as pd
import librosa
import soundfile as sf
from tqdm import tqdm
import logging
from pathlib import Path
import joblib

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("feature_extraction.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class FeatureExtractor:
    """Class for extracting acoustic features from audio files."""
    
    def __init__(self, 
                 input_dir, 
                 output_dir,
                 sr=22050,
                 n_mfcc=13,
                 n_chroma=12,
                 n_fft=2048,
                 hop_length=512):
        """
        Initialize the FeatureExtractor.
        
        Args:
            input_dir (str): Path to directory containing processed audio files
            output_dir (str): Path to save extracted features
            sr (int): Sample rate
            n_mfcc (int): Number of MFCCs to extract
            n_chroma (int): Number of chroma features
            n_fft (int): FFT window size
            hop_length (int): Hop length for feature extraction
        """
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.sr = sr
        self.n_mfcc = n_mfcc
        self.n_chroma = n_chroma
        self.n_fft = n_fft
        self.hop_length = hop_length
        
        # Create output directory if it doesn't exist
        os.makedirs(self.output_dir, exist_ok=True)
        
    def extract_features(self, audio):
        """
        Extract acoustic features from an audio signal.
        
        Args:
            audio (numpy.ndarray): Audio signal
            
        Returns:
            dict: Dictionary of extracted features
        """
        features = {}
        
        # Extract MFCCs
        mfccs = librosa.feature.mfcc(y=audio, sr=self.sr, n_mfcc=self.n_mfcc)
        mfcc_means = np.mean(mfccs, axis=1)
        mfcc_vars = np.var(mfccs, axis=1)
        
        for i, (mean, var) in enumerate(zip(mfcc_means, mfcc_vars)):
            features[f'mfcc_{i+1}_mean'] = mean
            features[f'mfcc_{i+1}_var'] = var
        
        # Extract spectral centroid
        spectral_centroid = librosa.feature.spectral_centroid(y=audio, sr=self.sr)[0]
        features['spectral_centroid_mean'] = np.mean(spectral_centroid)
        features['spectral_centroid_var'] = np.var(spectral_centroid)
        
        # Extract chroma features
        chroma = librosa.feature.chroma_stft(y=audio, sr=self.sr, n_chroma=self.n_chroma)
        features['chroma_mean'] = np.mean(chroma)
        features['chroma_var'] = np.var(chroma)
        
        # Extract zero crossing rate
        zcr = librosa.feature.zero_crossing_rate(audio)[0]
        features['zcr_mean'] = np.mean(zcr)
        features['zcr_var'] = np.var(zcr)
        
        # Extract RMS energy
        rms = librosa.feature.rms(y=audio)[0]
        features['rms_mean'] = np.mean(rms)
        features['rms_var'] = np.var(rms)
        
        # Extract spectral rolloff
        rolloff = librosa.feature.spectral_rolloff(y=audio, sr=self.sr)[0]
        features['rolloff_mean'] = np.mean(rolloff)
        features['rolloff_var'] = np.var(rolloff)
        
        # Extract spectral bandwidth
        bandwidth = librosa.feature.spectral_bandwidth(y=audio, sr=self.sr)[0]
        features['bandwidth_mean'] = np.mean(bandwidth)
        features['bandwidth_var'] = np.var(bandwidth)
        
        # Extract spectral contrast
        contrast = librosa.feature.spectral_contrast(y=audio, sr=self.sr)
        features['contrast_mean'] = np.mean(contrast)
        features['contrast_var'] = np.var(contrast)
        
        # Extract tempo and beat features
        tempo, _ = librosa.beat.beat_track(y=audio, sr=self.sr)
        features['tempo'] = tempo
        
        return features
    
    def extract_features_from_file(self, file_path):
        """
        Extract features from an audio file.
        
        Args:
            file_path (str): Path to the audio file
            
        Returns:
            dict: Dictionary of extracted features or None if extraction fails
        """
        try:
            audio, sr = librosa.load(file_path, sr=self.sr)
            features = self.extract_features(audio)
            return features
        except Exception as e:
            logger.error(f"Error extracting features from {file_path}: {str(e)}")
            return None
    
    def process_dataset(self, metadata_path):
        """
        Process the entire dataset and extract features.
        
        Args:
            metadata_path (str): Path to the metadata CSV file
            
        Returns:
            pd.DataFrame: DataFrame with extracted features
        """
        # Load metadata
        metadata_df = pd.read_csv(metadata_path)
        
        # Extract features for each file
        all_features = []
        
        for _, row in tqdm(metadata_df.iterrows(), total=len(metadata_df), desc="Extracting features"):
            file_path = row['processed_file']
            file_id = row['file_id']
            label = row['label']
            
            features = self.extract_features_from_file(file_path)
            
            if features is not None:
                # Add file ID and label
                features['file_id'] = file_id
                features['label'] = label
                all_features.append(features)
        
        # Create DataFrame with all features
        features_df = pd.DataFrame(all_features)
        
        # Save features to CSV
        features_path = self.output_dir / "extracted_features.csv"
        features_df.to_csv(features_path, index=False)
        
        # Save feature extractor for later use in inference
        joblib.dump(self, self.output_dir / "feature_extractor.joblib")
        
        logger.info(f"Features extracted and saved to {features_path}")
        logger.info(f"Total samples with features: {len(features_df)}")
        
        return features_df


if __name__ == "__main__":
    # Define paths
    input_dir = Path("../data/processed")
    output_dir = Path("../features")
    metadata_path = input_dir / "processed_metadata.csv"
    
    # Create feature extractor
    extractor = FeatureExtractor(
        input_dir=input_dir,
        output_dir=output_dir,
        sr=22050,
        n_mfcc=13,
        n_chroma=12
    )
    
    # Extract features
    features_df = extractor.process_dataset(metadata_path)
    print(f"Extracted features for {len(features_df)} samples")
