# COVID Voice Detection Web Application - Setup Guide

## 🚀 Quick Start

### Option 1: Windows (Double-click)
1. Double-click `start_web_app.bat`
2. Wait for the server to start
3. Open your browser to `http://localhost:5000`

### Option 2: Command Line
```bash
# Install dependencies
pip install -r requirements.txt

# Start the web application
python run_web_app.py
```

### Option 3: Linux/Mac
```bash
# Make script executable
chmod +x start_web_app.sh

# Run the script
./start_web_app.sh
```

## 📋 Prerequisites

Before running the web application, ensure you have:

1. **Trained Model**: Run the complete ML pipeline first:
   ```bash
   python run_pipeline.py
   ```

2. **Python Dependencies**: All required packages are in `requirements.txt`

3. **Model Files**: The `models/` directory should contain trained model files

## 🎯 What You Get

### Modern Web Interface
- **Drag & Drop Upload**: Easy file upload with visual feedback
- **Real-time Recording**: Record voice directly in the browser
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Analysis**: Get instant COVID-19 voice analysis results

### Features
- ✅ Multiple audio formats (WAV, MP3, M4A, FLAC, OGG)
- ✅ Real-time voice recording
- ✅ AI-powered analysis with confidence scores
- ✅ Modern, intuitive interface
- ✅ Mobile responsive design
- ✅ File size validation (10MB max)
- ✅ Error handling and user feedback

## 🔧 Technical Details

### File Structure
```
ml_pipeline/
├── templates/
│   └── index.html          # Web interface
├── app.py                  # Flask backend
├── run_web_app.py          # Startup script
├── inference.py            # ML inference
├── models/                 # Trained models
├── uploads/                # Temporary files
├── start_web_app.bat       # Windows launcher
├── start_web_app.sh        # Linux/Mac launcher
└── requirements.txt        # Dependencies
```

### API Endpoints
- `GET /`: Main web interface
- `POST /analyze`: Audio analysis
- `GET /health`: Health check
- `GET /model_info`: Model information

## 🧪 Testing

Run the test suite to verify everything works:
```bash
python test_web_app.py
```

## 🚨 Troubleshooting

### Common Issues

1. **"Model not loaded" Error**:
   - Run `python run_pipeline.py` first
   - Check `models/` directory has model files

2. **"Cannot connect" Error**:
   - Ensure web app is running on port 5000
   - Check firewall settings

3. **"File upload fails"**:
   - Check file size (max 10MB)
   - Ensure audio format is supported

4. **"Microphone access denied"**:
   - Allow microphone permissions in browser
   - Try refreshing the page

## 📱 Browser Compatibility

- ✅ Chrome (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Mobile browsers

## 🔒 Security & Privacy

- **No Data Storage**: Audio files are deleted after analysis
- **File Validation**: Only audio files accepted
- **Size Limits**: 10MB maximum upload
- **Local Processing**: Analysis happens on your machine

## 📊 Usage Instructions

### Upload Audio File
1. Click the upload area or drag & drop a file
2. Select an audio file (WAV, MP3, M4A, etc.)
3. Click "Analyze Voice"
4. View results

### Record Voice
1. Click "Start Recording"
2. Allow microphone access
3. Speak clearly for 3-10 seconds
4. Click "Stop Recording"
5. Click "Analyze Voice"
6. View results

### Understanding Results
- **🟢 Healthy**: No COVID-19 symptoms detected
- **🔴 COVID Positive**: Potential symptoms detected
- **Confidence Score**: Reliability of the prediction

## ⚠️ Important Disclaimer

This application is for **research and educational purposes only**. It should not be used as a substitute for professional medical diagnosis, treatment, or advice. Always consult with qualified healthcare professionals for medical concerns.

## 🆘 Support

If you encounter issues:
1. Check the console logs in your browser
2. Review `web_app.log` file
3. Ensure all dependencies are installed
4. Verify model files are present
5. Try the test script: `python test_web_app.py`

## 🎉 Success!

Once everything is working, you'll have a fully functional web application for COVID-19 voice analysis with:
- Modern, intuitive interface
- Real-time voice recording
- AI-powered analysis
- Professional results display
- Mobile-responsive design

Enjoy your COVID Voice Detection Web Application! 🎤🔬
