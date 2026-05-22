from pydantic import BaseModel, Field
from typing import Optional, Literal, Dict, Any
from datetime import datetime
from bson import ObjectId

# ===================================
# Custom ObjectId Support for MongoDB
# ===================================
class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)


# ===================================
# Base Log Schema
# ===================================
class LogEntryBase(BaseModel):
    level: Optional[Literal["info", "warning", "error", "debug"]] = "info"
    message: Optional[str] = None
    source: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    user_id: Optional[str] = "guest"
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)


# ===================================
# For Creating New Log Entries
# ===================================
class LogEntryCreate(LogEntryBase):
    pass


# ===================================
# Full Log Document (DB Representation)
# ===================================
class LogEntry(LogEntryBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")

    class Config:
        populate_by_name = True  # Replaces allow_population_by_field_name in Pydantic v2
        arbitrary_types_allowed = True
        json_encoders = {
            ObjectId: str,
            datetime: lambda v: v.isoformat(),
        }


# ===================================
# For Sending Responses (to API/Frontend)
# ===================================
class LogEntryResponse(BaseModel):
    id: str
    level: str
    message: Optional[str] = None
    source: Optional[str] = None
    timestamp: datetime
    user_id: Optional[str] = "guest"
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}
