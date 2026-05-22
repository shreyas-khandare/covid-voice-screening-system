# test_model.py
from joblib import load
import numpy as np
import json
import librosa
from ml_pipeline.features.feature_extraction import FeatureExtractor

# --- Step 1: Load trained model ---
model_path = "ml_pipeline/models/random_forest_v1.0_20251021_030503/random_forest_model.joblib"
model = load(model_path)
print("✅ Model loaded successfully!")

# --- Step 2: Load feature names ---
with open("ml_pipeline/models/random_forest_v1.0_20251021_030503/feature_names.json", "r") as f:
    feature_names = json.load(f)
print(f"📊 Model expects {len(feature_names)} features")

# --- Step 3: Extract features from sample audio ---
extractor = FeatureExtractor(input_dir="uploads", output_dir="uploads")

file_path = "uploads/sample.wav"
y, sr = librosa.load(file_path, sr=extractor.sr)
features_dict = extractor.extract_features(y)

# --- Step 4: Align extracted features with model’s expected order ---
feature_vector = []
for name in feature_names:
    value = features_dict.get(name, 0.0)
    if isinstance(value, (list, np.ndarray)):  # flatten arrays/lists
        value = float(np.mean(value))
    feature_vector.append(float(value))  # ensure scalar float

X = np.array([feature_vector], dtype=np.float32)

print(f"✅ Extracted {X.shape[1]} features for prediction")

# --- Step 5: Predict ---
prediction = model.predict(X)
proba = model.predict_proba(X) if hasattr(model, "predict_proba") else None

print("\n🎯 Prediction Result:")
print(f"Class: {prediction[0]}")
if proba is not None:
    print(f"Confidence: {np.max(proba[0]) * 100:.2f}%")
