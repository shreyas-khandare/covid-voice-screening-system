# COVID Voice Screening API

A FastAPI-based backend service for AI-powered COVID-19 voice screening with MongoDB integration.

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- MongoDB 4.4+
- pip

### Installation

1. **Clone and navigate to the backend directory:**
   ```bash
   cd Backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Test database connection:**
   ```bash
   python test_db.py
   ```

6. **Start the server:**
   ```bash
   uvicorn main:app --reload
   ```

The API will be available at `http://localhost:8000`

## 📚 API Documentation

- **Interactive Docs:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 🏗️ Architecture

### Project Structure

```
Backend/
├── main.py                 # FastAPI application entry point
├── core/
│   ├── config.py          # Configuration management
│   └── database.py        # MongoDB connection
├── models/
│   ├── audio_model.py     # Audio file data models
│   ├── user_model.py      # User data models
│   └── log_model.py       # Logging data models
├── routes/
│   ├── screening.py       # Audio screening endpoints
│   └── admin.py           # Admin management endpoints
├── utils/
│   ├── file_handler.py    # File upload/management
│   └── analysis_stub.py   # Mock ML analysis service
├── test_db.py             # Database connection test
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

### Key Features

- **FastAPI Framework:** Modern, fast web framework for building APIs
- **MongoDB Integration:** Async MongoDB driver with Motor
- **File Management:** Secure file upload and processing
- **Mock ML Analysis:** Simulated AI analysis for testing
- **Comprehensive Logging:** System activity tracking
- **CORS Support:** Cross-origin resource sharing
- **Health Checks:** System monitoring endpoints

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# MongoDB Configuration
MONGO_URI=mongodb://localhost:27017
MONGO_DB_NAME=covid_screening

# Server Configuration
PORT=8000
HOST=0.0.0.0

# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173

# File Upload
MAX_FILE_SIZE=10485760  # 10MB in bytes
ALLOWED_EXTENSIONS=wav,mp3,m4a,flac,ogg

# Logging
LOG_LEVEL=INFO
```

## 📡 API Endpoints

### Screening Endpoints

- `POST /api/screening/upload` - Upload audio file
- `POST /api/screening/analyze/{file_id}` - Analyze uploaded audio
- `GET /api/screening/files` - Get uploaded files
- `DELETE /api/screening/files/{file_id}` - Delete file
- `GET /api/screening/health` - Health check

### Admin Endpoints

- `GET /api/admin/stats` - System statistics
- `GET /api/admin/files` - All files with filtering
- `DELETE /api/admin/files/{file_id}` - Delete file (admin)
- `GET /api/admin/logs` - System logs
- `POST /api/admin/model/upload` - Upload new model
- `GET /api/admin/model/info` - Model information
- `GET /api/admin/health` - Admin health check

### General Endpoints

- `GET /` - Root endpoint
- `GET /health` - System health check
- `GET /api/model/info` - Model information

## 🗄️ Database Schema

### Collections

#### audio_files
```json
{
  "_id": "ObjectId",
  "filename": "string",
  "file_size": "number",
  "duration": "number",
  "file_type": "string",
  "upload_time": "datetime",
  "user_id": "string",
  "analysis_result": "string",
  "confidence": "number",
  "analysis_time": "datetime",
  "processing_duration": "number",
  "is_processed": "boolean"
}
```

#### users
```json
{
  "_id": "ObjectId",
  "email": "string",
  "full_name": "string",
  "hashed_password": "string",
  "is_active": "boolean",
  "created_at": "datetime",
  "last_login": "datetime"
}
```

#### logs
```json
{
  "_id": "ObjectId",
  "level": "string",
  "message": "string",
  "source": "string",
  "timestamp": "datetime",
  "user_id": "string",
  "metadata": "object"
}
```

## 🔒 Security Features

- **File Validation:** Type and size checking
- **CORS Protection:** Configurable origins
- **Input Sanitization:** Pydantic model validation
- **Error Handling:** Comprehensive error responses
- **Logging:** Security event tracking

## 🧪 Testing

### Database Connection Test

```bash
python test_db.py
```

This will:
- Test MongoDB connection
- Verify environment variables
- Create required indexes
- Test basic CRUD operations

### Manual Testing

Use the interactive docs at `/docs` to test endpoints:

1. Start the server
2. Navigate to `http://localhost:8000/docs`
3. Use the "Try it out" buttons to test endpoints

## 🚀 Deployment

### Production Considerations

1. **Environment Variables:** Set secure values in production
2. **MongoDB:** Use MongoDB Atlas or secure local instance
3. **File Storage:** Consider cloud storage for production
4. **SSL/TLS:** Enable HTTPS in production
5. **Monitoring:** Set up logging and monitoring

### Docker Deployment (Optional)

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🔧 Development

### Adding New Endpoints

1. Create route in `routes/` directory
2. Add models in `models/` directory
3. Update main.py to include router
4. Add tests and documentation

### Database Migrations

For schema changes:
1. Update models in `models/` directory
2. Create migration scripts if needed
3. Update indexes in `core/database.py`

## 📝 Logging

The application logs to console with configurable levels:

- **INFO:** General application flow
- **WARNING:** Non-critical issues
- **ERROR:** Application errors
- **DEBUG:** Detailed debugging information

## 🤝 Contributing

1. Follow PEP 8 style guidelines
2. Add type hints to all functions
3. Include docstrings for all functions
4. Test all new features
5. Update documentation

## 📄 License

This project is for research and educational purposes only.

## ⚠️ Disclaimer

This system is for research and educational purposes only. It should not be used as a substitute for professional medical diagnosis, treatment, or advice. Always consult with qualified healthcare professionals for medical concerns.
