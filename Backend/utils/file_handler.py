import os
import uuid
import aiofiles
from typing import Optional, Tuple
from fastapi import UploadFile, HTTPException
from core.config import settings
import logging

logger = logging.getLogger(__name__)

class FileHandler:
    def __init__(self):
        self.upload_dir = "uploads"
        self.temp_dir = "temp"
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Create necessary directories if they don't exist"""
        os.makedirs(self.upload_dir, exist_ok=True)
        os.makedirs(self.temp_dir, exist_ok=True)
    
    def _get_file_extension(self, filename: str) -> str:
        """Extract file extension from filename"""
        return filename.split('.')[-1].lower()
    
    def _validate_file_extension(self, filename: str) -> bool:
        """Validate if file extension is allowed"""
        extension = self._get_file_extension(filename)
        return extension in settings.allowed_extensions
    
    def _validate_file_size(self, file_size: int) -> bool:
        """Validate if file size is within limits"""
        return file_size <= settings.max_file_size
    
    async def validate_upload_file(self, file: UploadFile) -> Tuple[bool, str]:
        """
        Validate uploaded file
        Returns: (is_valid, error_message)
        """
        try:
            # Check file extension
            if not self._validate_file_extension(file.filename):
                return False, f"File type not allowed. Allowed types: {', '.join(settings.allowed_extensions)}"
            
            # Check file size
            file_size = 0
            content = await file.read()
            file_size = len(content)
            await file.seek(0)  # Reset file pointer
            
            if not self._validate_file_size(file_size):
                return False, f"File size too large. Maximum size: {settings.max_file_size / (1024*1024):.1f}MB"
            
            return True, ""
            
        except Exception as e:
            logger.error(f"Error validating file: {e}")
            return False, "Error validating file"
    
    async def save_upload_file(self, file: UploadFile, user_id: Optional[str] = None) -> Tuple[str, str]:
        """
        Save uploaded file to disk
        Returns: (file_path, filename)
        """
        try:
            # Generate unique filename
            file_id = str(uuid.uuid4())
            extension = self._get_file_extension(file.filename)
            filename = f"{file_id}.{extension}"
            file_path = os.path.join(self.upload_dir, filename)
            
            # Save file
            async with aiofiles.open(file_path, 'wb') as f:
                content = await file.read()
                await f.write(content)
            
            logger.info(f"File saved: {file_path}")
            return file_path, filename
            
        except Exception as e:
            logger.error(f"Error saving file: {e}")
            raise HTTPException(status_code=500, detail="Error saving file")
    
    async def delete_file(self, file_path: str) -> bool:
        """
        Delete file from disk
        Returns: success status
        """
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                logger.info(f"File deleted: {file_path}")
                return True
            return False
            
        except Exception as e:
            logger.error(f"Error deleting file: {e}")
            return False
    
    def get_file_info(self, file_path: str) -> dict:
        """
        Get file information
        Returns: file info dictionary
        """
        try:
            if not os.path.exists(file_path):
                return {}
            
            stat = os.stat(file_path)
            return {
                "file_size": stat.st_size,
                "created_time": stat.st_ctime,
                "modified_time": stat.st_mtime,
                "exists": True
            }
            
        except Exception as e:
            logger.error(f"Error getting file info: {e}")
            return {"exists": False}
    
    async def cleanup_temp_files(self, max_age_hours: int = 24):
        """
        Clean up temporary files older than specified age
        """
        try:
            import time
            current_time = time.time()
            max_age_seconds = max_age_hours * 3600
            
            for filename in os.listdir(self.temp_dir):
                file_path = os.path.join(self.temp_dir, filename)
                if os.path.isfile(file_path):
                    file_age = current_time - os.path.getctime(file_path)
                    if file_age > max_age_seconds:
                        os.remove(file_path)
                        logger.info(f"Cleaned up temp file: {file_path}")
                        
        except Exception as e:
            logger.error(f"Error cleaning up temp files: {e}")

# Create global file handler instance
file_handler = FileHandler()
