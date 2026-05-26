"""
gestures/gesture_recognizer.py
Maps landmark patterns to named gestures beyond simple finger counting.
"""

import math


def _distance(lm, a, b):
    """Euclidean distance between two landmarks."""
    return math.sqrt((lm[a].x - lm[b].x)**2 + (lm[a].y - lm[b].y)**2)


def recognize_gesture(hand_landmarks, finger_count: int) -> str:
    """
    Recognize a named gesture from hand landmarks and finger count.

    Supported gestures:
        Fist, Open Hand, Peace / V-Sign, Thumbs Up, Thumbs Down,
        OK Sign, Point, Rock On, Call Me, Three

    Args:
        hand_landmarks: MediaPipe hand landmark object
        finger_count: pre-computed finger count from finger_counter.py

    Returns:
        A string gesture name.
    """
    lm = hand_landmarks.landmark

    # Helper flags
    thumb_up   = lm[4].y < lm[3].y   # thumb tip above IP joint
    thumb_down = lm[4].y > lm[2].y   # thumb tip below MCP joint
    index_up   = lm[8].y  < lm[6].y
    middle_up  = lm[12].y < lm[10].y
    ring_up    = lm[16].y < lm[14].y
    pinky_up   = lm[20].y < lm[18].y

    # Thumb–index tip closeness (for OK sign)
    thumb_index_dist = _distance(lm, 4, 8)

    # --- Specific gesture rules (order matters: most specific first) ---

    # OK Sign: thumb and index tips close together, others extended
    if thumb_index_dist < 0.07 and middle_up and ring_up and pinky_up:
        return "OK Sign"

    # Thumbs Up: only thumb extended, wrist below thumb
    if finger_count == 1 and thumb_up and not index_up and not middle_up:
        return "Thumbs Up"

    # Thumbs Down: only thumb extended downward
    if thumb_down and not index_up and not middle_up and not ring_up and not pinky_up:
        return "Thumbs Down"

    # Point: only index finger up
    if index_up and not middle_up and not ring_up and not pinky_up and not thumb_up:
        return "Pointing"

    # Peace / V-Sign: index + middle up, others down
    if index_up and middle_up and not ring_up and not pinky_up:
        return "Peace ✌"

    # Rock On: index + pinky up, middle + ring down
    if index_up and pinky_up and not middle_up and not ring_up:
        return "Rock On 🤘"

    # Call Me: thumb + pinky up, others down
    if thumb_up and pinky_up and not index_up and not middle_up and not ring_up:
        return "Call Me 🤙"

    # Fist
    if finger_count == 0:
        return "Fist ✊"

    # Open Hand
    if finger_count == 5:
        return "Open Hand 🖐"

    # Fallback: just report count
    return f"{finger_count} Finger{'s' if finger_count != 1 else ''}"
