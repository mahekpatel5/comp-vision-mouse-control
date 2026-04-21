# Hand Gesture Mouse Control App

A computer vision-powered application that enables users to control their computer mouse using natural hand gestures captured through a webcam.

## Features

- Real-time hand detection and gesture recognition using MediaPipe
- Mouse cursor control through hand movements
- Gesture-based clicks, scrolling, and drag operations
- Customizable settings and gesture mappings
- Visual feedback with hand landmark display

## Requirements

- Python 3.8+
- Webcam
- Windows 10/11

## Installation

1. Clone or download the project
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

### Running the App
```
python main.py
```

### Settings
To open the settings panel:
```
python main.py --settings
```

## Gestures

- **Open Palm**: Move cursor
- **Fist**: Left click
- **Pointing Finger**: Right click
- **Thumb Up**: Scroll up
- **Thumb Down**: Scroll down
- **Pinch**: Drag (hold/release)

## Configuration

Settings are saved in `settings.json`. You can modify:
- Camera index
- Gesture sensitivity
- Screen resolution
- Gesture mappings

## Troubleshooting

- Ensure good lighting for hand detection
- Position hand clearly in camera view
- Adjust sensitivity in settings if gestures are not recognized properly