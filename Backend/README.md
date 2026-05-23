# COVID Voice Screening API

FastAPI backend service for AI-powered COVID-19 voice screening with MongoDB integration and Machine Learning inference.

---

## 🚀 Tech Stack

- FastAPI
- Python
- MongoDB
- Motor
- JWT Authentication
- Scikit-learn
- Librosa
- NumPy

---

## 🧠 Features

- Audio upload & processing
- Voice-based COVID prediction
- JWT authentication
- Role-based access (User/Admin)
- MongoDB integration
- Audio preprocessing
- ML model inference
- Admin dashboard APIs
- Logging & health monitoring

---

## 📂 Project Structure

```plaintext
Backend/
│
├── core/
├── models/
├── routes/
├── utils/
├── uploads/
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <repo-url>
cd Backend
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows
```bash
venv\Scripts\activate
```

#### Linux/Mac
```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔧 Environment Variables

Create a `.env` file:

```env
MONGO_URI=mongodb://localhost:27017
MONGO_DB_NAME=covid_screening

PORT=8000
HOST=0.0.0.0

SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## ▶️ Run Server

```bash
uvicorn main:app --reload
```

Backend runs on:

```plaintext
http://127.0.0.1:8000
```

---

## 📚 API Documentation

- Swagger Docs:
```plaintext
http://127.0.0.1:8000/docs
```

- ReDoc:
```plaintext
http://127.0.0.1:8000/redoc
```

---

## 🔐 Demo Credentials

### Admin
```plaintext
Email: admin@gmail.com
Password: admin123
```

### User
```plaintext
Email: user@gmail.com
Password: user123
```

---

## 🧠 Machine Learning Workflow

1. Audio Preprocessing
2. Feature Extraction
   - MFCC
   - Spectral Features
   - RMS Energy
   - Zero Crossing Rate
3. Model Prediction
4. Confidence Score Generation

---

## 🗄️ Database

MongoDB collections:
- users
- audio_files
- logs

---

## ⚠️ Disclaimer

This project is developed for educational and research purposes only and should not be considered a medical diagnosis system.