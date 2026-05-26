"""
utils/logger.py
Logs gesture events and saves a summary CSV at the end of the session.
"""

import csv
import time
import os
from collections import Counter


class GestureLogger:
    def __init__(self, log_dir="assets"):
        os.makedirs(log_dir, exist_ok=True)
        self.log_dir = log_dir
        self.events = []          # (timestamp, gesture, finger_count)
        self._last_gesture = None
        self._last_log_time = 0
        self.DEBOUNCE_SEC = 1.5   # Only log if gesture held for 1.5s

    def log(self, gesture, finger_count):
        """Log a gesture event, debounced to avoid spam."""
        now = time.time()
        if gesture == self._last_gesture:
            return
        if now - self._last_log_time < self.DEBOUNCE_SEC:
            return

        self.events.append({
            "timestamp": time.strftime("%H:%M:%S"),
            "gesture": gesture,
            "fingers": finger_count
        })
        self._last_gesture = gesture
        self._last_log_time = now

    def save_summary(self):
        """Save all logged gestures to a CSV file."""
        if not self.events:
            return

        path = os.path.join(self.log_dir, f"session_{int(time.time())}.csv")
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["timestamp", "gesture", "fingers"])
            writer.writeheader()
            writer.writerows(self.events)

        # Print summary
        counts = Counter(e["gesture"] for e in self.events)
        print("\n--- Session Summary ---")
        for gesture, count in counts.most_common():
            print(f"  {gesture}: {count}x")
        print(f"Log saved to: {path}")
