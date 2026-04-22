MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.7
# EAR score mapping: Open eyes ≈ 0.25-0.32, Closed eyes ≈ 0.15-0.20
EAR_SCORE_MIN = 0.20  # Closed eyes threshold
EAR_SCORE_MAX = 0.32  # Open eyes threshold
EAR_SMOOTHING_FRAMES = 5  # Moving average window
FRAME_LIMIT = 5  # Frames needed to trigger drowsiness alert
ATTENTION_DECAY = 2
ATTENTION_RECOVERY = 1

ALARM_ON = True

LEFT_EYE_INDICES = [33, 160, 158, 133, 153, 144]
RIGHT_EYE_INDICES = [362, 385, 387, 263, 373, 380]

EYE_POINT_RADIUS = 3

ALERT_LEVEL_1_THRESHOLD = 70  # Green -> Yellow
ALERT_LEVEL_2_THRESHOLD = 50  # Yellow -> Orange
ALERT_LEVEL_3_THRESHOLD = 30  # Orange -> Red

FACE_NOT_DETECTED_FRAMES = 30
