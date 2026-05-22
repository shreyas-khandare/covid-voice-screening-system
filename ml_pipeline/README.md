# COVID-19 Voice Detection ML Pipeline

This directory contains the machine learning pipeline for COVID-19 detection from voice samples.

## Directory Structure

```
ml_pipeline/
├── data/               # Processed audio data
├── features/           # Extracted features
├── models/             # Trained models
├── preprocessing/      # Audio preprocessing scripts
├── requirements.txt    # Python dependencies
├── run_pipeline.py     # Main script to run the pipeline
└── inference.py        # Inference module for making predictions
```

## Setup

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

2. Ensure the `corona_data` directory is in the parent directory with the following structure:

```
corona_data/
├── 1 dB silenced healthy vowel a/    # Healthy samples (negative)
├── 1 dB silenced mild vowel a/       # Mild COVID samples (positive)
└── 1 dB silenced moderate vowel a/   # Moderate COVID samples (positive)
```

## Running the Pipeline

To run the complete pipeline (preprocessing, feature extraction, and model training):

```bash
python run_pipeline.py
```

You can skip certain steps if you've already completed them:

```bash
python run_pipeline.py --skip-preprocessing --skip-feature-extraction
```

## Pipeline Steps

### 1. Audio Preprocessing

- Loads raw audio files from the `corona_data` directory
- Normalizes audio signals
- Slices audio into 30ms frames
- Balances the dataset between positive and negative samples
- Outputs processed audio files to `data/processed/`

### 2. Feature Extraction

- Extracts acoustic features from processed audio files:
  - MFCCs (Mel-frequency cepstral coefficients)
  - Spectral Centroid
  - Chroma Features
  - Zero Crossing Rate
  - RMS Energy
  - Pitch and Tonal features
- Outputs features to `features/extracted_features.csv`

### 3. Model Training

- Splits data into train/validation/test sets
- Trains multiple models (SVC, Random Forest)
- Performs hyperparameter optimization
- Evaluates models on test set
- Selects the best model based on F1 score
- Saves the trained model to `models/`

## Making Predictions

To make predictions on new audio samples:

```python
from inference import CovidVoiceDetector

# Initialize detector with the path to the model directory
detector = CovidVoiceDetector("models/svc_v1.0_20251020_120000")

# Make prediction from a file
result = detector.predict_from_file("path/to/audio.wav")
print(result)
```

## Integration with FastAPI Backend

The ML pipeline is integrated with the FastAPI backend through the `ml_service.py` module, which loads the latest trained model and provides prediction functionality to the API endpoints.
