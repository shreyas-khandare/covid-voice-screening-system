"""
Audio Preprocessing Module for COVID Voice Detection

This module handles preprocessing of audio files including:
- Loading and normalizing audio files
- Slicing audio into frames
- Handling corrupted files
- Balancing dataset between positive and negative samples
"""

import os
import numpy as np
import pandas as pd
import librosa
import soundfile as sf
from tqdm import tqdm
import logging
from pathlib import Path
import random

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("preprocessing.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class AudioPreprocessor:
    """Class for preprocessing audio files for COVID detection."""
    
    def __init__(self, 
                 data_dir, 
                 output_dir,
                 sr=22050, 
                 frame_length=30,  # Frame length in milliseconds
                 min_duration=1.0,  # Minimum duration in seconds
                 ):
        """
        Initialize the AudioPreprocessor.
        
        Args:
            data_dir (str): Path to the directory containing audio files
            output_dir (str): Path to save processed audio files
            sr (int): Target sample rate
            frame_length (int): Frame length in milliseconds
            min_duration (float): Minimum duration of audio files in seconds
        """
        self.data_dir = Path(data_dir)
        self.output_dir = Path(output_dir)
        self.sr = sr
        self.frame_length_ms = frame_length
        self.frame_length_samples = int(sr * frame_length / 1000)
        self.min_duration = min_duration
        
        # Create output directory if it doesn't exist
        os.makedirs(self.output_dir, exist_ok=True)
        
    def load_audio(self, file_path):
        """
        Load an audio file and handle potential errors.
        
        Args:
            file_path (str): Path to the audio file
            
        Returns:
            tuple: (audio_data, sample_rate) or (None, None) if loading fails
        """
        try:
            audio, sr = librosa.load(file_path, sr=self.sr)
            return audio, sr
        except Exception as e:
            logger.error(f"Error loading file {file_path}: {str(e)}")
            return None, None
    
    def normalize_audio(self, audio):
        """
        Normalize audio to have zero mean and unit variance.
        
        Args:
            audio (numpy.ndarray): Audio signal
            
        Returns:
            numpy.ndarray: Normalized audio signal
        """
        if audio is None:
            return None
        
        # Check if audio is not silent
        if np.std(audio) > 0:
            return (audio - np.mean(audio)) / np.std(audio)
        else:
            logger.warning("Silent audio detected, returning zeros")
            return np.zeros_like(audio)
    
    def slice_audio(self, audio, overlap=0.5):
        """
        Slice audio into frames with optional overlap.
        
        Args:
            audio (numpy.ndarray): Audio signal
            overlap (float): Overlap between consecutive frames (0 to 1)
            
        Returns:
            list: List of audio frames
        """
        if audio is None or len(audio) < self.frame_length_samples:
            return []
        
        hop_length = int(self.frame_length_samples * (1 - overlap))
        frames = []
        
        for i in range(0, len(audio) - self.frame_length_samples + 1, hop_length):
            frame = audio[i:i + self.frame_length_samples]
            frames.append(frame)
            
        return frames
    
    def is_valid_audio(self, audio):
        """
        Check if audio file is valid (not corrupted and meets minimum duration).
        
        Args:
            audio (numpy.ndarray): Audio signal
            
        Returns:
            bool: True if audio is valid, False otherwise
        """
        if audio is None:
            return False
        
        # Check duration
        duration = len(audio) / self.sr
        if duration < self.min_duration:
            return False
        
        # Check if audio is not just silence
        if np.max(np.abs(audio)) < 0.01:
            return False
            
        return True
    
    def process_directory(self, subdir, label):
        """
        Process all audio files in a directory.
        
        Args:
            subdir (str): Subdirectory name
            label (int): Label for the audio files (0 for healthy, 1 for COVID positive)
            
        Returns:
            list: List of processed audio frames with their labels
        """
        directory = self.data_dir / subdir
        if not directory.exists():
            logger.error(f"Directory not found: {directory}")
            return []
        
        processed_data = []
        
        logger.info(f"Processing directory: {directory} with label {label}")
        files = list(directory.glob("**/*.wav"))
        
        for file_path in tqdm(files, desc=f"Processing {subdir}"):
            # Load and normalize audio
            audio, sr = self.load_audio(file_path)
            
            if not self.is_valid_audio(audio):
                logger.warning(f"Skipping invalid audio: {file_path}")
                continue
                
            normalized_audio = self.normalize_audio(audio)
            
            # Slice audio into frames
            frames = self.slice_audio(normalized_audio)
            
            # Save processed frames
            for i, frame in enumerate(frames):
                # Create a unique ID for each frame
                frame_id = f"{file_path.stem}_frame_{i}"
                
                # Save the frame as a separate file
                output_path = self.output_dir / f"{frame_id}.wav"
                sf.write(output_path, frame, self.sr)
                
                processed_data.append({
                    'file_id': frame_id,
                    'original_file': str(file_path),
                    'processed_file': str(output_path),
                    'label': label
                })
        
        return processed_data
    
    def balance_dataset(self, processed_data):
        """
        Balance the dataset to have equal number of positive and negative samples.
        
        Args:
            processed_data (list): List of processed data
            
        Returns:
            list: Balanced dataset
        """
        df = pd.DataFrame(processed_data)
        
        # Count samples per class
        class_counts = df['label'].value_counts()
        min_count = class_counts.min()
        
        # Balance classes
        balanced_data = []
        for label in df['label'].unique():
            class_data = df[df['label'] == label]
            
            if len(class_data) > min_count:
                # Randomly sample to reduce the majority class
                class_data = class_data.sample(min_count, random_state=42)
            
            balanced_data.append(class_data)
        
        balanced_df = pd.concat(balanced_data)
        logger.info(f"Balanced dataset: {balanced_df['label'].value_counts()}")
        
        return balanced_df.to_dict('records')
    
    def process_dataset(self):
        """
        Process the entire dataset.
        
        Returns:
            pd.DataFrame: DataFrame with processed data
        """
        all_processed_data = []
        
        # Process healthy samples (label 0)
        healthy_data = self.process_directory("1 dB silenced healthy vowel a", 0)
        all_processed_data.extend(healthy_data)
        
        # Process mild COVID samples (label 1)
        mild_data = self.process_directory("1 dB silenced mild vowel a", 1)
        all_processed_data.extend(mild_data)
        
        # Process moderate COVID samples (label 1)
        moderate_data = self.process_directory("1 dB silenced moderate vowel a", 1)
        all_processed_data.extend(moderate_data)
        
        # Balance the dataset
        balanced_data = self.balance_dataset(all_processed_data)
        
        # Save metadata to CSV
        metadata_df = pd.DataFrame(balanced_data)
        metadata_path = self.output_dir / "processed_metadata.csv"
        metadata_df.to_csv(metadata_path, index=False)
        
        logger.info(f"Processed dataset saved to {metadata_path}")
        logger.info(f"Total samples: {len(metadata_df)}")
        logger.info(f"Class distribution: {metadata_df['label'].value_counts()}")
        
        return metadata_df


if __name__ == "__main__":
    # Define paths
    data_dir = Path("../../corona_data")
    output_dir = Path("../data/processed")
    
    # Create preprocessor
    preprocessor = AudioPreprocessor(
        data_dir=data_dir,
        output_dir=output_dir,
        sr=22050,
        frame_length=30,  # 30ms frames
        min_duration=1.0
    )
    
    # Process dataset
    processed_data = preprocessor.process_dataset()
    print(f"Processed {len(processed_data)} samples")
