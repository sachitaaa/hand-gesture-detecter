"""
Hand Gesture Detector - Main Entry Point
Run this file to start the application.
"""

import cv2
from utils.hand_tracker import HandTracker
from utils.display import Display
from utils.logger import GestureLogger
from gestures.finger_counter import count_fingers
from gestures.gesture_recognizer import recognize_gesture


def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    tracker = HandTracker(max_hands=1, detection_confidence=0.7, tracking_confidence=0.5)
    display = Display()
    logger = GestureLogger()

    print("Hand Gesture Detector started. Press 'q' to quit, 's' to save screenshot.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Lost camera feed.")
            break

        frame = cv2.flip(frame, 1)
        landmarks, handedness, frame = tracker.detect(frame)

        if landmarks:
            finger_count = count_fingers(landmarks, handedness)
            gesture_name = recognize_gesture(landmarks, finger_count)

            logger.log(gesture_name, finger_count)
            frame = display.draw_info(frame, finger_count, gesture_name, handedness)
            frame = display.draw_fps(frame, tracker.get_fps())
        else:
            frame = display.draw_no_hand(frame)
            frame = display.draw_fps(frame, tracker.get_fps())

        cv2.imshow("Hand Gesture Detector", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            print("Quitting...")
            break
        elif key == ord('s'):
            path = display.save_screenshot(frame)
            print(f"Screenshot saved: {path}")

    logger.save_summary()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
