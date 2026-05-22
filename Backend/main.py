from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from contextlib import asynccontextmanager

from core.config import settings
from core.database import connect_to_mongo, close_mongo_connection
from routes import screening, admin
from routes import screening, admin, auth_mock

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level.upper()),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    # Startup
    logger.info("Starting COVID Screening API...")
    try:
        await connect_to_mongo()
        logger.info("Database connection established")
    except Exception as e:
        logger.error(f"Failed to connect to database: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down COVID Screening API...")
    try:
        await close_mongo_connection()
        logger.info("Database connection closed")
    except Exception as e:
        logger.error(f"Error closing database connection: {e}")

# Create FastAPI application
app = FastAPI(
    title="COVID Voice Screening API",
    description="AI-powered voice analysis for COVID-19 screening",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(screening.router)
app.include_router(admin.router)
app.include_router(auth_mock.router)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "COVID Voice Screening API",
        "version": "1.0.0",
        "status": "operational",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        from core.database import get_database
        db = get_database()
        
        # Test database connection
        await db.client.admin.command('ping')
        
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": "2024-01-15T14:30:00Z"
        }
        
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return JSONResponse(
            status_code=503,
            content={
                "status": "unhealthy",
                "error": str(e),
                "timestamp": "2024-01-15T14:30:00Z"
            }
        )

@app.get("/api/model/info")
async def get_model_info():
    """Get model information"""
    try:
        from utils.analysis_stub import analysis_stub
        model_info = await analysis_stub.get_model_info()
        return model_info
        
    except Exception as e:
        logger.error(f"Error getting model info: {e}")
        raise HTTPException(status_code=500, detail="Error getting model information")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=True,
        log_level=settings.log_level.lower()
    )
