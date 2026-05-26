"""
utils/display.py
Handles all on-screen drawing and UI rendering.
"""

import cv2
import time
import os


class Display:
    # UI Colors (BGR)
    COLOR_GREEN  = (0, 255, 100)
    COLOR_YELLOW = (0, 220, 255)
    COLOR_RED    = (60, 60, 255)
    COLOR_WHITE  = (240, 240, 240)
    COLOR_DARK   = (20, 20, 20)
    COLOR_BLUE   = (255, 160, 50)

    FONT = cv2.FONT_HERSHEY_SIMPLEX

    def draw_info(self, frame, finger_count, gesture_name, handedness):
        """Draw finger count, gesture label, and hand info panel."""
        h, w = frame.shape[:2]

        # Semi-transparent panel background
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, 10), (280, 130), self.COLOR_DARK, -1)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)

        # Panel border
        cv2.rectangle(frame, (10, 10), (280, 130), self.COLOR_GREEN, 1)

        # Hand label
        cv2.putText(frame, f"{handedness} Hand", (20, 38),
                    self.FONT, 0.6, self.COLOR_BLUE, 2)

        # Finger count (large)
        cv2.putText(frame, str(finger_count), (20, 95),
                    self.FONT, 2.2, self.COLOR_GREEN, 4)

        cv2.putText(frame, "fingers", (95, 95),
                    self.FONT, 0.7, self.COLOR_WHITE, 2)

        # Gesture name
        cv2.putText(frame, f"Gesture: {gesture_name}", (20, 122),
                    self.FONT, 0.55, self.COLOR_YELLOW, 1)

        return frame

    def draw_fps(self, frame, fps):
        """Draw FPS counter in top-right corner."""
        h, w = frame.shape[:2]
        cv2.putText(frame, f"FPS: {fps}", (w - 120, 30),
                    self.FONT, 0.6, self.COLOR_WHITE, 1)
        return frame

    def draw_no_hand(self, frame):
        """Draw a prompt when no hand is detected."""
        h, w = frame.shape[:2]
        text = "Show your hand"
        size = cv2.getTextSize(text, self.FONT, 0.8, 2)[0]
        x = (w - size[0]) // 2
        y = h - 30
        cv2.putText(frame, text, (x, y), self.FONT, 0.8, self.COLOR_RED, 2)
        return frame

    def save_screenshot(self, frame):
        """Save a screenshot to the assets folder."""
        os.makedirs("assets", exist_ok=True)
        filename = f"assets/screenshot_{int(time.time())}.jpg"
        cv2.imwrite(filename, frame)
        return filename
