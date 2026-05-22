#!/usr/bin/env python3
"""
Database connection test script
Run this to verify MongoDB connection and setup
"""

import asyncio
import sys
from motor.motor_asyncio import AsyncIOMotorClient
from core.config import settings
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def test_database_connection():
    """Test MongoDB connection"""
    try:
        logger.info("Testing MongoDB connection...")
        logger.info(f"MongoDB URI: {settings.mongo_uri}")
        logger.info(f"Database Name: {settings.mongo_db_name}")
        
        # Create client
        client = AsyncIOMotorClient(settings.mongo_uri)
        
        # Test connection
        await client.admin.command('ping')
        logger.info("✅ MongoDB connection successful!")
        
        # Get database
        db = client[settings.mongo_db_name]
        
        # Test database operations
        logger.info("Testing database operations...")
        
        # Test collections
        collections = await db.list_collection_names()
        logger.info(f"Existing collections: {collections}")
        
        # Test insert/read operations
        test_collection = db.test_connection
        test_doc = {"test": "connection", "timestamp": "2024-01-15T14:30:00Z"}
        
        # Insert test document
        result = await test_collection.insert_one(test_doc)
        logger.info(f"✅ Test document inserted with ID: {result.inserted_id}")
        
        # Read test document
        retrieved_doc = await test_collection.find_one({"_id": result.inserted_id})
        logger.info(f"✅ Test document retrieved: {retrieved_doc}")
        
        # Clean up test document
        await test_collection.delete_one({"_id": result.inserted_id})
        logger.info("✅ Test document cleaned up")
        
        # Test required collections
        required_collections = ["audio_files", "users", "logs"]
        for collection_name in required_collections:
            collection = db[collection_name]
            
            # Create index for better performance
            if collection_name == "audio_files":
                await collection.create_index("upload_time")
                await collection.create_index("analysis_result")
                await collection.create_index("user_id")
                logger.info(f"✅ Indexes created for {collection_name}")
            elif collection_name == "logs":
                await collection.create_index("timestamp")
                await collection.create_index("level")
                logger.info(f"✅ Indexes created for {collection_name}")
            elif collection_name == "users":
                await collection.create_index("email", unique=True)
                logger.info(f"✅ Indexes created for {collection_name}")
        
        logger.info("✅ All database operations successful!")
        
        # Close connection
        client.close()
        logger.info("✅ Database connection closed")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Database connection failed: {e}")
        return False

async def test_environment_variables():
    """Test environment variables"""
    logger.info("Testing environment variables...")
    
    required_vars = [
        "MONGO_URI",
        "MONGO_DB_NAME",
        "PORT",
        "HOST"
    ]
    
    missing_vars = []
    for var in required_vars:
        if not hasattr(settings, var.lower()):
            missing_vars.append(var)
    
    if missing_vars:
        logger.warning(f"⚠️  Missing environment variables: {missing_vars}")
        logger.info("Using default values from settings")
    else:
        logger.info("✅ All environment variables present")
    
    # Log current settings
    logger.info(f"Current settings:")
    logger.info(f"  MongoDB URI: {settings.mongo_uri}")
    logger.info(f"  Database Name: {settings.mongo_db_name}")
    logger.info(f"  Port: {settings.port}")
    logger.info(f"  Host: {settings.host}")
    logger.info(f"  Allowed Origins: {settings.allowed_origins}")

async def main():
    """Main test function"""
    logger.info("🚀 Starting COVID Screening API Database Test")
    logger.info("=" * 50)
    
    # Test environment variables
    await test_environment_variables()
    logger.info("")
    
    # Test database connection
    success = await test_database_connection()
    
    logger.info("=" * 50)
    if success:
        logger.info("🎉 All tests passed! Database is ready.")
        logger.info("You can now start the API server with: uvicorn main:app --reload")
        sys.exit(0)
    else:
        logger.error("💥 Tests failed! Please check your MongoDB connection.")
        logger.info("Make sure MongoDB is running and accessible at the configured URI.")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
