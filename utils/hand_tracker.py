import cv2
import time
import os
import urllib.request
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

MODEL_PATH = "hand_landmarker.task"
MODEL_URL = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"

HAND_CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),
    (0,5),(5,6),(6,7),(7,8),
    (0,9),(9,10),(10,11),(11,12),
    (0,13),(13,14),(14,15),(15,16),
    (0,17),(17,18),(18,19),(19,20),
    (5,9),(9,13),(13,17)
]

def _ensure_model():
    if not os.path.exists(MODEL_PATH):
        print("Downloading hand landmarker model...")
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
        print("Model downloaded.")

def _draw_landmarks(frame, landmarks):
    h, w = frame.shape[:2]
    for a, b in HAND_CONNECTIONS:
        x1, y1 = int(landmarks[a].x * w), int(landmarks[a].y * h)
        x2, y2 = int(landmarks[b].x * w), int(landmarks[b].y * h)
        cv2.line(frame, (x1, y1), (x2, y2), (255, 255, 255), 2)
    for i, lm in enumerate(landmarks):
        x, y = int(lm.x * w), int(lm.y * h)
        color = (0, 255, 100) if i in [4, 8, 12, 16, 20] else (100, 200, 255)
        cv2.circle(frame, (x, y), 5, color, -1)

class _LandmarkWrapper:
    def __init__(self, landmarks):
        self.landmark = landmarks

class HandTracker:
    def __init__(self, max_hands=1, detection_confidence=0.7, tracking_confidence=0.5):
        _ensure_model()
        base_options = mp_python.BaseOptions(model_asset_path=MODEL_PATH)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=max_hands,
            min_hand_detection_confidence=detection_confidence,
            min_hand_presence_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
            running_mode=vision.RunningMode.IMAGE
        )
        self.detector = vision.HandLandmarker.create_from_options(options)
        self._prev_time = time.time()
        self._fps = 0

    def detect(self, frame):
        curr_time = time.time()
        self._fps = 1 / (curr_time - self._prev_time + 1e-9)
        self._prev_time = curr_time
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = self.detector.detect(mp_image)
        if result.hand_landmarks and result.handedness:
            raw_landmarks = result.hand_landmarks[0]
            handedness = result.handedness[0][0].category_name
            _draw_landmarks(frame, raw_landmarks)
            return _LandmarkWrapper(raw_landmarks), handedness, frame
        return None, None, frame

    def get_fps(self):
        return int(self._fps)