# Driver Drowsiness Detection System

A real-time, non-intrusive driver monitoring system utilizing Computer Vision and the MediaPipe Face Mesh model. This application monitors the driver's eye activity via a standard webcam, computing the Eye Aspect Ratio (EAR) dynamically to detect signs of micro-sleeps or drowsiness. 

When dangerous fatigue thresholds are detected, it triggers a simulated software-based steering vibration warning, engages an asynchronous audible alarm, and logs the incident metadata to a local CSV file to simulate edge IoT data tracking.

## Technologies Used
- **Python 3**
- **OpenCV**: Video capture and visual overlay rendering.
- **MediaPipe (Silicon)**: 468-point 3D facial landmark extraction.
- **Pygame**: Non-blocking asynchronous audio playback.
- **NumPy & SciPy**: Euclidean geometric calculation and procedural audio synthesis.

## Quickstart

**1. Create a virtual environment & install requirements:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

*(Note for Mac Apple Silicon users: You may need to swap `mediapipe` for `mediapipe-silicon`)*

**2. Generate the acoustic alarm asset natively:**
```bash
python3 setup_assets.py
```

**3. Run the tracking model:**
```bash
python3 main.py
```
*(Press `q` on your keyboard while the window is focused to exit cleanly).*
