# Hand Gesture Detector

A real-time hand gesture detection system using Python, OpenCV, and MediaPipe.

## Features

| Feature | Description |
|---|---|
| Finger counting | Accurately counts 0–5 extended fingers (left & right hand aware) |
| Gesture recognition | Detects 9 named gestures (Thumbs Up, Peace, OK, Rock On, etc.) |
| FPS display | Live frames-per-second counter |
| Screenshot | Press `s` to save a screenshot to `assets/` |
| Session logger | Logs gestures to a CSV file in `assets/` when you quit |
| Clean UI | Semi-transparent overlay with hand label, count, and gesture name |

## Gestures Supported

- ✊ Fist
- 🖐 Open Hand
- 👍 Thumbs Up
- 👎 Thumbs Down
- ☝ Pointing
- ✌ Peace / V-Sign
- 🤘 Rock On
- 🤙 Call Me
- 👌 OK Sign

## Project Structure

```
hand_gesture_detector/
├── main.py                      # Entry point — run this
├── requirements.txt
├── gestures/
│   ├── finger_counter.py        # Counts extended fingers
│   └── gesture_recognizer.py   # Maps landmarks → gesture names
├── utils/
│   ├── hand_tracker.py          # MediaPipe detection wrapper
│   ├── display.py               # All on-screen drawing
│   └── logger.py                # Gesture event logging
└── assets/                      # Screenshots + session CSVs (auto-created)
```

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run
python main.py
```

## Controls

| Key | Action |
|---|---|
| `q` | Quit |
| `s` | Save screenshot |
