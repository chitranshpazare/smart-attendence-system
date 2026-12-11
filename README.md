# Smart Automated Attendance System with Anti-Spoofing

A real-time facial recognition attendance system built using Python, OpenCV, and DeepFace (`Facenet512`) with built-in liveness/anti-spoofing detection to prevent proxy attendance via photos or videos.

## Features
- Real-time face detection and recognition via webcam
- Built-in Anti-Spoofing check (`anti_spoofing=True`)
- Automated CSV attendance logging with timestamp

## Setup & Usage
1. Install dependencies: `pip install -r requirements.txt`
2. Add clear student photos inside the `registered_faces/` folder (e.g., `rahul.jpg`).
3. Run the script: `python main.py`
4. Press `s` to scan face and mark attendance, or `q` to quit.
5.