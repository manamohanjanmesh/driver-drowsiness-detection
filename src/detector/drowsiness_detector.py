import time
from collections import deque

import numpy as np
from utils.config import (
    EAR_SCORE_MAX,
    EAR_SCORE_MIN,
    EAR_SMOOTHING_FRAMES,
    FRAME_LIMIT,
    ATTENTION_DECAY,
    ATTENTION_RECOVERY,
)


class DrowsinessDetector:
    def __init__(self):
        self.counter = 0
        self.attention_score = 100.0
        self.ear_history = deque([0.0], maxlen=EAR_SMOOTHING_FRAMES)
        self.smoothed_ear = 0.0
        self.last_ear_score = 0
        self.calibrating = True
        self.calibration_ears = []
        self.calibration_start = time.time()
        self.dynamic_threshold = EAR_SCORE_MAX * 0.78

    def update(self, ear, face_detected=True):
        drowsy = False

        if face_detected:
            self.ear_history.append(ear)
        self.smoothed_ear = float(np.mean(self.ear_history))

        if self.calibrating:
            if face_detected and time.time() - self.calibration_start < 5.0 and ear > 0.1:
                self.calibration_ears.append(ear)
            if time.time() - self.calibration_start >= 5.0:
                if self.calibration_ears:
                    avg_ear = float(np.mean(self.calibration_ears))
                    self.dynamic_threshold = float(
                        np.clip(avg_ear * 0.78, EAR_SCORE_MIN, EAR_SCORE_MAX)
                    )
                self.calibrating = False

        ear_score = self.map_ear_to_score(self.smoothed_ear)
        self.last_ear_score = ear_score

        if not face_detected:
            self.attention_score = max(0, self.attention_score - ATTENTION_DECAY * 2)

        # Frame-based drowsiness detection with counter for consistency
        if ear_score < 30:
            self.counter += 1
            self.attention_score = max(0, self.attention_score - ATTENTION_DECAY)
            # Only trigger alert if threshold is sustained for 15+ frames
            drowsy = self.counter >= 15
        else:
            self.counter = 0
            self.attention_score = min(100, self.attention_score + ATTENTION_RECOVERY)

        return drowsy

    def map_ear_to_score(self, ear):
        score = (ear - EAR_SCORE_MIN) / max(EAR_SCORE_MAX - EAR_SCORE_MIN, 1e-6) * 100
        return int(np.clip(score, 0, 100))

    def get_score(self):
        return int(self.attention_score)

    def get_ear_score(self):
        return int(self.last_ear_score)

    def get_ear_threshold(self):
        return float(self.dynamic_threshold)
