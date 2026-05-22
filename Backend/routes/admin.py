from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from datetime import datetime, timedelta
import logging

from models.log_model import LogEntryResponse
from core.database import get_database
from utils.analysis_stub import analysis_stub

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/admin", tags=["admin"])

@router.get("/stats")
async def get_system_stats():
    """
    Get system statistics
    """
    try:
        db = get_database()
        
        # Get total files
        total_files = await db.audio_files.count_documents({})
        
        # Get processed files
        processed_files = await db.audio_files.count_documents({"is_processed": True})
        
        # Get analysis results
        healthy_count = await db.audio_files.count_documents({"analysis_result": "healthy"})
        covid_positive_count = await db.audio_files.count_documents({"analysis_result": "covid_positive"})
        
        # Get average confidence
        pipeline = [
            {"$match": {"confidence": {"$exists": True}}},
            {"$group": {"_id": None, "avg_confidence": {"$avg": "$confidence"}}}
        ]
        confidence_result = await db.audio_files.aggregate(pipeline).to_list(1)
        avg_confidence = confidence_result[0]["avg_confidence"] if confidence_result else 0
        
        # Get recent activity (last 24 hours)
        yesterday = datetime.utcnow() - timedelta(days=1)
        recent_uploads = await db.audio_files.count_documents({"upload_time": {"$gte": yesterday}})
        recent_analyses = await db.audio_files.count_documents({
            "analysis_time": {"$gte": yesterday},
            "is_processed": True
        })
        
        # Get model info
        model_info = await analysis_stub.get_model_info()
        
        return {
            "total_files": total_files,
            "processed_files": processed_files,
            "pending_files": total_files - processed_files,
            "healthy_count": healthy_count,
            "covid_positive_count": covid_positive_count,
            "average_confidence": round(avg_confidence, 2) if avg_confidence else 0,
            "recent_uploads_24h": recent_uploads,
            "recent_analyses_24h": recent_analyses,
            "model_info": model_info,
            "system_uptime": "99.8%",  # Mock data
            "last_model_update": "2024-01-15 14:30:00",  # Mock data
            "timestamp": datetime.utcnow().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error getting system stats: {e}")
        raise HTTPException(status_code=500, detail="Error getting system statistics")

@router.get("/files")
async def get_all_files(
    limit: int = Query(50, ge=1, le=100),
    skip: int = Query(0, ge=0),
    analysis_result: Optional[str] = Query(None),
    user_id: Optional[str] = Query(None)
):
    """
    Get all uploaded files with filtering
    """
    try:
        db = get_database()
        
        # Build query
        query = {}
        if analysis_result:
            query["analysis_result"] = analysis_result
        if user_id:
            query["user_id"] = user_id
        
        # Get files
        cursor = db.audio_files.find(query).skip(skip).limit(limit).sort("upload_time", -1)
        files = await cursor.to_list(length=limit)
        
        # Get total count
        total_count = await db.audio_files.count_documents(query)
        
        # Convert to response format
        file_responses = []
        for file in files:
            file_responses.append({
                "id": str(file["_id"]),
                "filename": file["filename"],
                "file_size": file["file_size"],
                "file_type": file["file_type"],
                "upload_time": file["upload_time"].isoformat(),
                "analysis_result": file.get("analysis_result"),
                "confidence": file.get("confidence"),
                "analysis_time": file.get("analysis_time").isoformat() if file.get("analysis_time") else None,
                "processing_duration": file.get("processing_duration"),
                "is_processed": file.get("is_processed", False),
                "user_id": file.get("user_id")
            })
        
        return {
            "files": file_responses,
            "total": total_count,
            "limit": limit,
            "skip": skip,
            "has_more": skip + limit < total_count
        }
        
    except Exception as e:
        logger.error(f"Error getting files: {e}")
        raise HTTPException(status_code=500, detail="Error getting files")

@router.delete("/files/{file_id}")
async def delete_file_admin(file_id: str):
    """
    Delete file (admin only)
    """
    try:
        from bson import ObjectId
        
        db = get_database()
        
        # Get file from database
        file_record = await db.audio_files.find_one({"_id": ObjectId(file_id)})
        
        if not file_record:
            raise HTTPException(status_code=404, detail="File not found")
        
        # Delete from database
        result = await db.audio_files.delete_one({"_id": ObjectId(file_id)})
        
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="File not found")
        
        # Log the deletion
        from models.log_model import LogEntryCreate
        log_entry = LogEntryCreate(
            level="info",
            message=f"File deleted by admin: {file_record['filename']}",
            source="AdminPanel",
            metadata={"file_id": file_id, "admin_action": True}
        )
        await db.logs.insert_one(log_entry.dict())
        
        return {"message": "File deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting file: {e}")
        raise HTTPException(status_code=500, detail="Error deleting file")

@router.get("/logs")
async def get_system_logs(
    level: Optional[str] = Query(None),
    source: Optional[str] = Query(None),
    limit: int = Query(100, ge=1, le=1000),
    skip: int = Query(0, ge=0)
):
    """
    Get system logs
    """
    try:
        db = get_database()
        
        # Build query
        query = {}
        if level:
            query["level"] = level
        if source:
            query["source"] = source
        
        # Get logs
        cursor = db.logs.find(query).skip(skip).limit(limit).sort("timestamp", -1)
        logs = await cursor.to_list(length=limit)
        
        # Get total count
        total_count = await db.logs.count_documents(query)
        
        # Convert to response format
        log_responses = []
        for log in logs:
            log_responses.append(LogEntryResponse(
                id=str(log["_id"]),
                level=log["level"],
                message=log["message"],
                source=log["source"],
                timestamp=log["timestamp"],
                user_id=log.get("user_id"),
                metadata=log.get("metadata", {})
            ))
        
        return {
            "logs": log_responses,
            "total": total_count,
            "limit": limit,
            "skip": skip,
            "has_more": skip + limit < total_count
        }
        
    except Exception as e:
        logger.error(f"Error getting logs: {e}")
        raise HTTPException(status_code=500, detail="Error getting logs")

@router.post("/model/upload")
async def upload_model():
    """
    Upload new ML model (placeholder)
    """
    try:
        # This is a placeholder for future model upload functionality
        return {
            "message": "Model upload endpoint ready",
            "status": "placeholder",
            "note": "This endpoint will be implemented for model management"
        }
        
    except Exception as e:
        logger.error(f"Error in model upload: {e}")
        raise HTTPException(status_code=500, detail="Error in model upload")

@router.get("/model/info")
async def get_model_info():
    """
    Get current model information
    """
    try:
        model_info = await analysis_stub.get_model_info()
        return model_info
        
    except Exception as e:
        logger.error(f"Error getting model info: {e}")
        raise HTTPException(status_code=500, detail="Error getting model information")

@router.get("/health")
async def admin_health_check():
    """
    Admin health check
    """
    try:
        db = get_database()
        
        # Check database connection
        await db.admin.command('ping')
        
        # Get basic stats
        total_files = await db.audio_files.count_documents({})
        total_logs = await db.logs.count_documents({})
        
        return {
            "status": "healthy",
            "database": "connected",
            "total_files": total_files,
            "total_logs": total_logs,
            "timestamp": datetime.utcnow().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Admin health check failed: {e}")
        return {
            "status": "unhealthy",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }
