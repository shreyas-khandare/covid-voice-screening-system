from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)


class AudioFileBase(BaseModel):
    filename: str
    file_size: int
    duration: Optional[float] = None
    file_type: str
    upload_time: datetime = Field(default_factory=datetime.utcnow)
    user_id: Optional[str] = None

class AudioFileCreate(AudioFileBase):
    pass

class AudioFileUpdate(BaseModel):
    analysis_result: Optional[Literal["healthy", "covid_positive"]] = None
    confidence: Optional[float] = None
    analysis_time: Optional[datetime] = None
    processing_duration: Optional[float] = None

class AudioFile(AudioFileBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    analysis_result: Optional[Literal["healthy", "covid_positive"]] = None
    confidence: Optional[float] = None
    analysis_time: Optional[datetime] = None
    processing_duration: Optional[float] = None
    file_path: Optional[str] = None
    is_processed: bool = False

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class AudioFileResponse(BaseModel):
    id: str
    filename: str
    file_size: int
    duration: Optional[float] = None
    file_type: str
    upload_time: datetime
    analysis_result: Optional[Literal["healthy", "covid_positive"]] = None
    confidence: Optional[float] = None
    analysis_time: Optional[datetime] = None
    processing_duration: Optional[float] = None
    is_processed: bool

    class Config:
        json_encoders = {datetime: lambda v: v.isoformat()}
