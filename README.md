# Driver Drowsiness Detection System

A comprehensive, production-ready computer vision system for real-time driver drowsiness detection using Python, OpenCV, and Dlib.

## 🚗 Features

### Core Detection
- **Enhanced Face Detection**: Haar cascades with histogram equalization and tuned parameters for low-light conditions
- **Real-time Facial Landmark Detection**: 68-point landmarks with dense visualization (green dots)
- **Eye Aspect Ratio (EAR) Calculation**: Precise blink detection with dynamic threshold calibration
- **Head Pose Estimation**: Approximates head orientation to detect looking away

### Advanced Analytics
- **Dynamic EAR Threshold**: Automatically calibrates during first 5 seconds based on user's eye openness
- **Attention Score System**: Dynamic 0-100 scoring with decay/recovery and smoothing
- **Blink Rate Monitoring**: Tracks blinks per minute with abnormality detection
- **Distraction Detection**: Monitors when driver is not facing camera
- **Session Analytics**: Comprehensive session summary with statistics

### Visual Enhancements
- **Mirror Camera Feed**: Horizontally flipped for natural viewing
- **Dense Landmark Visualization**: All 68 facial points displayed as green dots
- **Eye Contour Highlighting**: Contours drawn around left and right eyes
- **Color-Coded EAR Display**: Green (normal), Yellow (warning), Red (drowsy)
- **Real-time Status Messages**: Clear alerts for calibration, drowsiness, and detection status

### Alert System
- **Multi-Level Alerts**:
  - Level 1: Warning text (Attention < 70%)
  - Level 2: Beep sound (Attention < 50%)
  - Level 3: Continuous alarm (Attention < 30%)
- **Real-time Logging**: Timestamped events to `outputs/logs.txt`

### Performance
- **FPS Counter**: Real-time performance monitoring
- **Optimized Processing**: Efficient frame processing for smooth operation

## 🏗️ Architecture

```
driver-drowsiness-detection/
├── src/
│   ├── main.py                 # Main application entry point
│   ├── detector/
│   │   ├── face_detector.py    # OpenCV face detection
│   │   ├── landmark_detector.py # Dlib landmark detection
│   │   ├── drowsiness_detector.py # Core drowsiness logic
│   │   └── eye_utils.py        # EAR calculation utilities
│   ├── alert/
│   │   └── alarm.py            # Multi-level alert system
│   ├── analytics/
│   │   └── attention_tracker.py # Session analytics
│   └── utils/
│       ├── config.py           # Configuration constants
│       ├── logger.py           # Event logging
│       └── fps.py              # FPS monitoring
├── assets/                     # Model files and resources
├── outputs/                    # Logs and session data
├── requirements.txt            # Python dependencies
└── README.md
```

## 📋 Requirements

- **Python 3.7+**
- **Webcam or video input device**
- **Windows/Linux/macOS**

### Dependencies

- **OpenCV**: Computer vision and image processing
- **NumPy**: Numerical computations
- **imutils**: Image processing utilities
- **Dlib** (Optional): Facial landmark detection - enables advanced features

**Important**: Always use the virtual environment to avoid import conflicts and ensure proper package versions.

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/driver-drowsiness-detection.git
   cd driver-drowsiness-detection
   ```

2. **Create and activate virtual environment**:
   ```bash
   python -m venv .venv
   
   # Windows
   .venv\Scripts\activate
   
   # Linux/Mac
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the system**:
   ```bash
   python -m src.main
   ```

## 🎯 Usage

1. **Start the application** using the command above
2. **Position yourself** in front of the webcam
3. **Monitor the display** for:
   - Real-time attention score
   - FPS counter
   - Alert messages
   - Face detection bounding boxes
4. **Press ESC** to exit and view session summary

### Output Information

The system displays:
- **FPS**: Processing speed
- **Attention Score**: 0-100% (green >70%, yellow 50-70%, red <50%)
- **EAR Value**: Current Eye Aspect Ratio with threshold (color-coded: green/yellow/red)
- **Calibration Status**: "CALIBRATING EAR..." during first 5 seconds
- **Status Messages**: "DROWSINESS ALERT", "ATTENTION LOW", "FACE NOT DETECTED"
- **Head Pose**: Yaw and Pitch angles (if available)
- **Facial Landmarks**: 68 green dots + eye contours
- **Face Bounding Box**: Color-coded by attention level

### Visual Features

- **Mirror Feed**: Camera appears as in a mirror
- **Dense Landmarks**: Professional facial point visualization
- **Eye Highlighting**: Contours around detected eyes
- **Color-Coded Alerts**: Intuitive status indication

### Log Files

All events are logged to `outputs/logs.txt` with timestamps:
- Session start/end
- Drowsiness events
- Abnormal blink rates
- Distraction alerts

## 🔧 Configuration

Modify `src/utils/config.py` to adjust:

- `EAR_THRESHOLD`: Eye closure sensitivity (default: 0.25)
- `FRAME_LIMIT`: Frames for drowsiness detection (default: 20)
- `ATTENTION_DECAY`: Score decrease rate (default: 2)
- `ALERT_LEVEL_*_THRESHOLD`: Alert trigger points
- `NORMAL_BLINK_RATE_MIN/MAX`: Blink rate bounds

## 🎯 Key Improvements

### Production-Ready Enhancements
- **Robust Face Detection**: Histogram equalization + tuned parameters (scaleFactor=1.15, minNeighbors=6, minSize=40x40), filters small detections
- **Mirror Camera Feed**: Natural viewing experience with proper overlay alignment
- **Dense Landmark Visualization**: 68-point facial landmarks with connecting lines and eye highlighting for professional appearance
- **Dynamic EAR Calibration**: Automatic threshold adaptation during startup (78% of average)
- **Stabilized Detection**: 5-frame moving average smoothing prevents flickering alerts, 25-frame consistency requirement
- **Enhanced UI**: Color-coded EAR values with threshold display and comprehensive status messages

### Technical Features
- **Fallback Mode**: Graceful degradation when Dlib unavailable
- **Real-time Performance**: Optimized for smooth 30+ FPS operation
- **Modular Architecture**: Clean separation of detection, analytics, and alerting
- **Comprehensive Logging**: Timestamped events with detailed information

## 🛠️ Technical Details

### Model Files

- `haarcascade_frontalface_default.xml`: OpenCV face detection cascade
- `shape_predictor_68_face_landmarks.dat`: Dlib facial landmark predictor

### Performance Considerations

- Processes ~30 FPS on modern hardware
- Optimized for real-time operation
- Graceful fallback if Dlib model unavailable

## 🔮 Future Improvements

- [ ] Integration with vehicle systems (CAN bus)
- [ ] Mobile app companion
- [ ] Cloud-based analytics
- [ ] Multi-camera support
- [ ] Machine learning model for better accuracy
- [ ] Integration with fatigue detection sensors

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check the logs in `outputs/logs.txt` for debugging information

## 🛠️ Troubleshooting

### Common Issues

**"Failed to import OpenCV or NumPy"**
- Ensure virtual environment is activated
- Run: `pip install -r requirements.txt`

**"Could not open webcam"**
- Check if webcam is connected
- Close other applications using the camera
- Try different camera index in `main.py` (change `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)`)

**"Dlib not available"**
- System runs in fallback mode without facial landmarks
- For full features, install Dlib (requires Visual Studio on Windows)

**"KeyboardInterrupt during import"**
- Wait for imports to complete (may take a few seconds)
- Ensure stable system resources

### Performance Tips
- Close unnecessary applications
- Ensure good lighting for face detection
- Use a dedicated webcam if possible