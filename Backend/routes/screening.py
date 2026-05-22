from fastapi import (
    APIRouter,
    HTTPException,
    UploadFile,
    File,
    BackgroundTasks,
    Form,
    Query
)
from typing import List, Optional
from datetime import datetime
import logging
import os
import sys
import json
import numpy as np
import librosa
from joblib import load

# ✅ Allow imports from ml_pipeline
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from ml_pipeline.features.feature_extraction import FeatureExtractor
from models.audio_model import AudioFileCreate, AudioFileUpdate, AudioFileResponse
from models.log_model import LogEntryCreate, LogEntryResponse
from core.database import get_database
from utils.file_handler import file_handler

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/screening", tags=["screening"])

# ==========================================
# 🧠 Load ML Model Once at Startup
# ==========================================
MODEL_DIR = "../ml_pipeline/models/random_forest_v1.0_20251021_030503"
MODEL_PATH = os.path.join(MODEL_DIR, "random_forest_model.joblib")
FEATURE_NAMES_PATH = os.path.join(MODEL_DIR, "feature_names.json")

model, feature_names, feature_extractor = None, [], None

try:
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")
    if not os.path.exists(FEATURE_NAMES_PATH):
        raise FileNotFoundError(f"Feature names file not found: {FEATURE_NAMES_PATH}")

    model = load(MODEL_PATH)
    with open(FEATURE_NAMES_PATH, "r") as f:
        feature_names = json.load(f)

    feature_extractor = FeatureExtractor(input_dir="uploads", output_dir="uploads")
    print("✅ ML Model and Feature Extractor loaded successfully.")
except Exception as e:
    print(f"⚠️ Warning: ML model failed to load: {e}")
    try:
        feature_extractor = FeatureExtractor(input_dir="uploads", output_dir="uploads")
    except Exception as ex:
        print(f"❌ Failed to initialize FeatureExtractor: {ex}")

# ==========================================
# 1️⃣ Upload Audio File
# ==========================================
@router.post("/upload")
async def upload_audio_file(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    user_id: Optional[str] = Form(None)
):
    """Upload audio file for analysis."""
    try:
        is_valid, error_message = await file_handler.validate_upload_file(file)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_message)

        file_path, filename = await file_handler.save_upload_file(file, user_id)
        file_info = file_handler.get_file_info(file_path)

        audio_file_data = AudioFileCreate(
            filename=filename,
            file_size=file_info.get("file_size", 0),
            file_type=file.filename.split('.')[-1].lower(),
            user_id=user_id or "guest"
        )

        db = get_database()
        result = await db.audio_files.insert_one(audio_file_data.dict())

        log_entry = LogEntryCreate(
            level="info",
            message=f"Audio file uploaded: {filename}",
            source="FileUpload",
            user_id=user_id or "guest",
            metadata={"file_id": str(result.inserted_id), "file_size": file_info.get("file_size", 0)}
        )
        await db.logs.insert_one(log_entry.dict())

        return {
            "message": "File uploaded successfully",
            "file_id": str(result.inserted_id),
            "filename": filename,
            "file_size": file_info.get("file_size", 0)
        }

    except Exception as e:
        logger.error(f"Error uploading file: {e}")
        raise HTTPException(status_code=500, detail="Error uploading file")

# ==========================================
# 2️⃣ Analyze Uploaded File (ML Integration)
# ==========================================
@router.post("/analyze/{file_id}")
async def analyze_audio(
    file_id: str,
    background_tasks: BackgroundTasks,
    user_id: Optional[str] = Form(None)
):
    """Analyze uploaded audio file using trained RandomForest model."""
    try:
        from bson import ObjectId
        db = get_database()
        file_record = await db.audio_files.find_one({"_id": ObjectId(file_id)})

        if not file_record:
            raise HTTPException(status_code=404, detail="File not found")

        file_path = f"uploads/{file_record['filename']}"
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="Uploaded file not found")

        if model is None or feature_extractor is None:
            raise HTTPException(status_code=500, detail="ML model not loaded on server.")

        # Load and extract features
        y, sr = librosa.load(file_path, sr=feature_extractor.sr if feature_extractor else 22050)
        if y is None or len(y) < 1000:
            raise HTTPException(status_code=400, detail="Invalid or too short audio sample.")

        features_dict = feature_extractor.extract_features(y)

        # Align feature order
        feature_vector = [float(features_dict.get(name, 0.0)) for name in feature_names]
        X = np.array([feature_vector], dtype=np.float32)

        # Predict
        start_time = datetime.utcnow()
        prediction = model.predict(X)[0]
        confidence = (
            float(np.max(model.predict_proba(X))) * 100
            if hasattr(model, "predict_proba")
            else 50.0
        )
        end_time = datetime.utcnow()
        processing_time = (end_time - start_time).total_seconds()

        label = "healthy" if prediction == 0 else "covid_positive"
        analysis_result = {
            "prediction": label,
            "confidence": round(confidence, 2),
            "processing_time": round(processing_time, 2)
        }

        # Update DB
        update_data = AudioFileUpdate(
            analysis_result=label,
            confidence=round(confidence, 2),
            analysis_time=end_time,
            processing_duration=processing_time
        )
        await db.audio_files.update_one(
            {"_id": ObjectId(file_id)},
            {"$set": {**update_data.dict(exclude_unset=True), "is_processed": True}}
        )

        # Log success
        log_entry = LogEntryCreate(
            level="info",
            message=f"Audio analysis completed: {label} ({confidence:.2f}%)",
            source="MLInference",
            user_id=user_id or "guest",
            metadata={
                "file_id": file_id,
                "confidence": confidence,
                "processing_time": processing_time
            }
        )
        await db.logs.insert_one(log_entry.dict())

        return {
            "message": "Analysis completed",
            "file_id": file_id,
            "analysis_result": analysis_result
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing file: {e}")
        raise HTTPException(status_code=500, detail=f"Error analyzing file: {e}")

# ==========================================
# 3️⃣ Get Uploaded Files
# ==========================================
@router.get("/files")
async def get_uploaded_files(
    user_id: Optional[str] = Query(None),
    limit: int = Query(50, ge=1, le=100),
    skip: int = Query(0, ge=0)
):
    """Fetch uploaded audio files."""
    try:
        db = get_database()
        query = {"user_id": user_id} if user_id else {}
        cursor = db.audio_files.find(query).skip(skip).limit(limit).sort("upload_time", -1)
        files = await cursor.to_list(length=limit)

        formatted = [
            AudioFileResponse(
                id=str(f["_id"]),
                filename=f["filename"],
                file_size=f["file_size"],
                duration=f.get("duration"),
                file_type=f["file_type"],
                upload_time=f["upload_time"],
                analysis_result=f.get("analysis_result"),
                confidence=f.get("confidence"),
                analysis_time=f.get("analysis_time"),
                processing_duration=f.get("processing_duration"),
                is_processed=f.get("is_processed", False)
            )
            for f in files
        ]
        return {"files": formatted, "total": len(formatted)}
    except Exception as e:
        logger.error(f"Error fetching uploaded files: {e}")
        raise HTTPException(status_code=500, detail="Error fetching uploaded files")

# ==========================================
# 4️⃣ Delete Uploaded File
# ==========================================
@router.delete("/files/{file_id}")
async def delete_file(file_id: str, user_id: Optional[str] = Form(None)):
    """Delete uploaded audio file."""
    try:
        from bson import ObjectId
        db = get_database()
        file_record = await db.audio_files.find_one({"_id": ObjectId(file_id)})

        if not file_record:
            raise HTTPException(status_code=404, detail="File not found")

        await file_handler.delete_file(f"uploads/{file_record['filename']}")
        await db.audio_files.delete_one({"_id": ObjectId(file_id)})

        log_entry = LogEntryCreate(
            level="info",
            message=f"File deleted: {file_record['filename']}",
            source="FileManager",
            user_id=user_id or "guest",
            metadata={"file_id": file_id}
        )
        await db.logs.insert_one(log_entry.dict())

        return {"message": "File deleted successfully"}
    except Exception as e:
        logger.error(f"Error deleting file: {e}")
        raise HTTPException(status_code=500, detail="Error deleting file")

# ==========================================
# 5️⃣ Health Check
# ==========================================
@router.get("/health")
async def health_check():
    """Check model and system health."""
    try:
        return {
            "status": "healthy",
            "ml_model_loaded": model is not None,
            "feature_extractor_ready": feature_extractor is not None,
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {"status": "unhealthy", "error": str(e)}
