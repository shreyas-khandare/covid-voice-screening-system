# COVID Voice Detection Web Application

A modern web interface for COVID-19 voice analysis using machine learning. Users can upload audio files or record their voice directly through the browser to get AI-powered analysis results.

## Features

- **Modern Web Interface**: Clean, responsive design with drag-and-drop file upload
- **Real-time Recording**: Record voice samples directly in the browser
- **Multiple Audio Formats**: Support for WAV, MP3, M4A, FLAC, and OGG files
- **AI Analysis**: Uses trained Random Forest model for COVID-19 voice detection
- **Real-time Results**: Instant analysis with confidence scores
- **Mobile Responsive**: Works on desktop, tablet, and mobile devices

## Prerequisites

Before running the web application, ensure you have:

1. **Trained Model**: Run the complete ML pipeline to train the model:
   ```bash
   python run_pipeline.py
   ```

2. **Python Dependencies**: Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. **Model Files**: Ensure the `models/` directory contains trained model files

## Quick Start

1. **Start the Web Application**:
   ```bash
   python run_web_app.py
   ```

2. **Access the Interface**:
   Open your browser and go to: `http://localhost:5000`

3. **Upload or Record Audio**:
   - Click the upload area to select an audio file
   - Or click "Start Recording" to record your voice
   - Click "Analyze Voice" to get results

## Usage Guide

### Uploading Audio Files

1. **Click Upload Area**: Click the dashed upload area
2. **Select File**: Choose an audio file from your device
3. **Drag & Drop**: Alternatively, drag and drop files directly onto the upload area
4. **Supported Formats**: WAV, MP3, M4A, FLAC, OGG (max 10MB)

### Recording Voice

1. **Click Record Button**: Click "Start Recording"
2. **Allow Microphone Access**: Grant permission when prompted
3. **Speak Clearly**: Record your voice for 3-10 seconds
4. **Stop Recording**: Click "Stop Recording" when finished

### Getting Analysis

1. **Review Audio**: Listen to your uploaded/recorded audio
2. **Click Analyze**: Click "Analyze Voice" button
3. **Wait for Results**: Analysis typically takes 5-15 seconds
4. **View Results**: See the prediction and confidence score

## Results Interpretation

### COVID Positive Indication
- **Icon**: ⚠️ Warning Triangle
- **Color**: Red gradient
- **Meaning**: Potential COVID-19 symptoms detected
- **Action**: Consult healthcare professional

### Healthy Voice Pattern
- **Icon**: ✅ Check Circle
- **Color**: Green gradient
- **Meaning**: No significant COVID-19 symptoms
- **Action**: Continue monitoring if symptomatic

### Confidence Score
- **High Confidence (>80%)**: Strong prediction reliability
- **Medium Confidence (60-80%)**: Moderate reliability
- **Low Confidence (<60%)**: Consider retesting

## Technical Details

### Architecture
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Backend**: Flask (Python)
- **ML Model**: Scikit-learn Random Forest
- **Audio Processing**: Librosa
- **File Handling**: Werkzeug

### API Endpoints

- `GET /`: Main web interface
- `POST /analyze`: Audio analysis endpoint
- `GET /health`: Health check
- `GET /model_info`: Model information

### File Structure
```
ml_pipeline/
├── templates/
│   └── index.html          # Web interface
├── app.py                  # Flask application
├── run_web_app.py          # Startup script
├── inference.py            # ML inference module
├── models/                 # Trained models
├── uploads/                # Temporary uploads
└── requirements.txt        # Dependencies
```

## Troubleshooting

### Common Issues

1. **"Model not loaded" Error**:
   - Ensure you've run `python run_pipeline.py` first
   - Check that model files exist in `models/` directory

2. **"No audio file provided" Error**:
   - Make sure to select a file before analyzing
   - Check file format is supported

3. **Microphone Access Denied**:
   - Allow microphone permissions in browser
   - Try refreshing the page

4. **File Upload Fails**:
   - Check file size (max 10MB)
   - Ensure file format is supported
   - Try a different audio file

### Browser Compatibility

- **Chrome**: Full support (recommended)
- **Firefox**: Full support
- **Safari**: Full support
- **Edge**: Full support
- **Mobile Browsers**: Responsive design supported

## Security Considerations

- **File Size Limit**: 10MB maximum upload size
- **File Type Validation**: Only audio files accepted
- **Temporary Storage**: Uploaded files are deleted after analysis
- **No Data Persistence**: Audio files are not stored permanently

## Performance Notes

- **Analysis Time**: 5-15 seconds depending on audio length
- **File Size**: Larger files take longer to process
- **Browser Memory**: Long recordings may impact browser performance
- **Server Resources**: Multiple concurrent users may slow analysis

## Development

### Running in Development Mode
```bash
# Enable debug mode
export FLASK_ENV=development
python app.py
```

### Adding New Features
1. Modify `templates/index.html` for frontend changes
2. Update `app.py` for backend functionality
3. Test with different audio formats and lengths

## Disclaimer

**Important**: This application is for research and educational purposes only. It should not be used as a substitute for professional medical diagnosis, treatment, or advice. Always consult with qualified healthcare professionals for medical concerns.

## Support

For technical issues:
1. Check the console logs in your browser
2. Review the `web_app.log` file
3. Ensure all dependencies are installed
4. Verify model files are present

For medical concerns, please consult with healthcare professionals.
