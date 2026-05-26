"""
gestures/finger_counter.py
Counts the number of extended fingers using MediaPipe landmarks.
Accounts for left/right hand orientation correctly.
"""


def count_fingers(hand_landmarks, handedness: str) -> int:
    """
    Count extended fingers.

    Args:
        hand_landmarks: MediaPipe hand landmark object
        handedness: 'Left' or 'Right' (as reported by MediaPipe after mirroring)

    Returns:
        Integer count of extended fingers (0–5)
    """
    lm = hand_landmarks.landmark

    count = 0

    # --- Thumb ---
    # After flipping the frame, MediaPipe's handedness is inverted.
    # Right hand on screen → MediaPipe reports 'Left', so we flip the logic.
    if handedness == "Left":
        # Thumb tip (4) to the RIGHT of thumb IP joint (3) = extended
        if lm[4].x > lm[3].x:
            count += 1
    else:
        # Thumb tip (4) to the LEFT of thumb IP joint (3) = extended
        if lm[4].x < lm[3].x:
            count += 1

    # --- Index, Middle, Ring, Pinky ---
    # Fingertip landmark is ABOVE (smaller y) the PIP joint two steps below = extended
    for tip_id in [8, 12, 16, 20]:
        if lm[tip_id].y < lm[tip_id - 2].y:
            count += 1

    return count
