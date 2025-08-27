# Red point Tracker (Raspberry Pi + Python)

This project detects and tracks a small red point in real-time using a USB webcam (Logitech C920) connected to a Raspberry Pi 5. It uses OpenCV for image processing and Python for modular development.

## Features
- Real-time video capture
- HSV-based red color filtering
- Contour detection and tracking
- Visual overlay of detected point and status

## Hardware Requirements
- **Raspberry Pi 5** (active cooling recommended)
- **Logitech C920** or similar UVC-compatible USB webcam
- Reliable **5V/5A USB-C power supply**

## Software Requirements
- **Python 3.9+** (preinstalled on Raspberry Pi OS)
- **OpenCV** (`opencv-python`)
- **NumPy**

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/red_point_tracker.git
cd red_point_tracker
```

### 2. Create a virtual environment
```bash
python3 -m venv venv
```

### 3. Activate the virtual environment
```bash
source venv/bin/activate
```

### 4. Install required packages
```bash
pip install -r requirements.txt
```

### 5. Connect your USB webcam to the Raspberry Pi

### 6. Run the project
```bash
python main.py
```

## Usage

- The application window will open and start displaying the camera feed.
- If a red point is detected, its position will be shown.
- If no point is detected, a "point not detected" label will appear in the top-left corner.
- Press **'q'** to exit the application.

## Troubleshooting

- If the camera does not open, check your USB connection and camera index in `config/settings.py`.
- Make sure your power supply is sufficient for the Raspberry Pi and webcam.
- If you see errors about missing packages, ensure you activated the virtual environment and installed requirements.

## File Structure

- `main.py` — Main application loop
- `camera/` — Camera capture module
- `processing/` — Image processing modules
- `display/` — Overlay drawing functions
- `config/` — Configuration settings

## License