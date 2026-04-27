# Drowsiness Detection System #

Real-time drowsiness detection using Python, OpenCV, dlib, and Eye Aspect Ratio (EAR).  
This project detects eye closure through a webcam feed and sends alerts using visual text, beep sound, voice alert, and timestamp logging.

_________________________________________________________________________________________________________________________________

# About the Project

This project is designed to detect whether a person is becoming drowsy by continuously monitoring eye movements through a webcam.

The system works by:
- capturing live video frames
- detecting the face
- identifying eye landmarks
- calculating Eye Aspect Ratio (EAR)
- checking whether the eyes remain closed for longer than a normal blink
- triggering an alert when drowsiness is detected

This project is useful for:
- driver safety
- fatigue monitoring
- long study sessions
- workplace attention monitoring
- academic mini-project demonstrations

_________________________________________________________________________________________________________________________________

# Main Idea

The main idea of this project is to build a simple and practical real-time drowsiness detection system using computer vision.

Instead of using expensive hardware, this system uses:
- a normal webcam
- facial landmark detection
- Eye Aspect Ratio (EAR)
- threshold-based decision making
- alert mechanisms like beep, voice, and logging

If the eyes remain closed for a predefined number of consecutive frames, the system considers the person drowsy and generates an alert.

_________________________________________________________________________________________________________________________________

# Software Used

- Python 3.x
- Visual Studio Code
- Windows Operating System
- Command Prompt / VS Code Terminal

_________________________________________________________________________________________________________________________________

# Libraries Used

- `cv2` (OpenCV) for webcam capture, image processing, frame display, and text drawing
- `dlib` for face detection and facial landmark prediction
- `imutils` for image resizing and landmark utilities
- `scipy` for Euclidean distance calculation used in EAR
- `pyttsx3` for offline voice alert
- `winsound` for beep alert on Windows
- `csv` for saving drowsiness logs
- `datetime` for recording timestamps
- `threading` for continuous alert handling
- `os` for file path handling

_________________________________________________________________________________________________________________________________

# Algorithms, Technologies, and Methods Used

### Face Detection
The first step is to detect the face from each video frame using dlib’s frontal face detector.

### Facial Landmark Detection
After detecting the face, the 68-point facial landmark model is used to find important facial points, especially around the eyes.

### Eye Aspect Ratio (EAR)
EAR is the main method used in this project.  
It helps determine whether the eyes are open or closed by measuring distances between eye landmark points.

### Threshold-Based Detection
A threshold value is used to determine eye closure.  
If the EAR stays below the threshold for a fixed number of consecutive frames, the system identifies the condition as drowsiness instead of a normal blink.

### Real-Time Alert System
The project includes:
- visual alert on screen
- beep sound alert
- voice alert
- continuous alert control
- timestamp logging

_________________________________________________________________________________________________________________________________

# Features

- Real-time webcam-based drowsiness detection
- Eye Aspect Ratio (EAR) based analysis
- Face and eye landmark tracking
- Visual warning on screen
- Beep sound alert
- Voice alert support
- Timestamp logging support
- Simple and low-cost implementation

_________________________________________________________________________________________________________________________________

## Project Structure

```bash
Drowsiness_detection/
│
├── venv/
├── drowsiness_main.py
├── drowsiness_beep.py
├── drowsiness_voice.py
├── drowsiness_logging.py
├── shape_predictor_68_face_landmarks.dat
├── drowsiness_log.csv
├── requirements.txt
├── README.md
└── project_report.docx
```

_________________________________________________________________________________________________________________________________

## Working Flow

1. Capture live video from the webcam.
2. Detect the face in each frame.
3. Predict facial landmarks using the 68-point model.
4. Extract left and right eye coordinates.
5. Compute Eye Aspect Ratio (EAR).
6. Compare EAR with the threshold value.
7. Detect drowsiness if EAR stays below the threshold for consecutive frames.
8. Trigger an alert.
9. Optionally save the event with timestamp logging.

_________________________________________________________________________________________________________________________________

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name
```

### Create virtual environment

```bash
python -m venv venv
```

### Activate virtual environment

#### Windows

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

_________________________________________________________________________________________________________________________________

## How to Run

### Main version

```bash
python drowsiness_main.py
```

### Beep alert version

```bash
python drowsiness_beep.py
```

### Voice alert version

```bash
python drowsiness_voice.py
```

# Logging version

```bash
python drowsiness_logging.py
```

_________________________________________________________________________________________________________________________________

# Requirements

Create a `requirements.txt` file with:

```txt
opencv-python
dlib
imutils
scipy
pyttsx3
```

_________________________________________________________________________________________________________________________________

# Output

The project can produce:
- webcam video with face and eye detection
- EAR value display
- drowsiness warning message
- continuous beep alert
- voice alert
- timestamp log in CSV format

_________________________________________________________________________________________________________________________________

# Applications

- Driver drowsiness detection
- Student fatigue monitoring
- Workplace safety systems
- Human attention monitoring
- Academic AI/ML project demonstration

_________________________________________________________________________________________________________________________________

# Advantages

- Easy to understand and implement
- Real-time output
- Low-cost solution
- Uses standard webcam
- Supports multiple alert types
- Good for academic mini-projects

_________________________________________________________________________________________________________________________________

# Limitations

- Depends on camera quality
- Sensitive to poor lighting conditions
- Glasses or face angle may affect accuracy
- Requires clear visibility of facial landmarks

_________________________________________________________________________________________________________________________________

# Future Scope

- Add yawn detection
- Add head pose estimation
- Improve performance using deep learning
- Build a Streamlit or web dashboard
- Integrate with vehicle safety systems
- Add mobile app support

_________________________________________________________________________________________________________________________________

# Author

Sakshi Dattatray Pawar  
B.Tech AIML

