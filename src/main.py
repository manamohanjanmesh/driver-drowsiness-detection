import sys
import os
import time

try:
    import cv2
    import numpy as np
except ImportError as e:
    print(f"Error: Failed to import OpenCV or NumPy. {e}")
    print("Please ensure you are using the virtual environment:")
    print("  .venv\\Scripts\\activate  (Windows)")
    print("And install dependencies:")
    print("  pip install -r requirements.txt")
    sys.exit(1)

# Add src to path for imports
sys.path.insert(0, os.path.dirname(__file__))

try:
    from detector.landmark_detector import MediaPipeFaceMesh
    from detector.face_detector import draw_face_box, get_face_box
    from detector.eye_utils import compute_ear
    from detector.drowsiness_detector import DrowsinessDetector
    from alert.alarm import AlarmSystem
    from utils.logger import log_event
    from utils.config import (
        LEFT_EYE_INDICES,
        RIGHT_EYE_INDICES,
        FACE_NOT_DETECTED_FRAMES,
        EYE_POINT_RADIUS,
    )
    from utils.fps import FPSCounter
    from analytics.attention_tracker import AttentionTracker
except ImportError as e:
    print(f"Error: Failed to import required modules. {e}")
    print("Please ensure you have activated the virtual environment and installed dependencies:")
    print("  pip install -r requirements.txt")
    sys.exit(1)


def draw_eye_landmarks(frame, left_eye, right_eye):
    """Draw clean eye landmarks with contours (no messy blobs)"""
    # Draw left eye
    if len(left_eye) == 6:
        # Draw key eye landmarks as small circles
        for i, (x, y) in enumerate(left_eye):
            cv2.circle(frame, (int(x), int(y)), 3, (0, 255, 0), -1)
        
        # Draw eye contour using polylines
        eye_contour = np.array(left_eye, dtype=np.int32)
        cv2.polylines(frame, [eye_contour], True, (0, 255, 0), 2)
    
    # Draw right eye
    if len(right_eye) == 6:
        # Draw key eye landmarks as small circles
        for i, (x, y) in enumerate(right_eye):
            cv2.circle(frame, (int(x), int(y)), 3, (0, 255, 0), -1)
        
        # Draw eye contour using polylines
        eye_contour = np.array(right_eye, dtype=np.int32)
        cv2.polylines(frame, [eye_contour], True, (0, 255, 0), 2)


def main():
    face_mesh = MediaPipeFaceMesh()
    drowsiness_detector = DrowsinessDetector()
    alarm_system = AlarmSystem()
    fps_counter = FPSCounter()
    attention_tracker = AttentionTracker()

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam (index 0).")
        print("Please ensure your webcam is connected and not in use by another application.")
        print("Try changing the camera index in main.py if you have multiple cameras.")
        return

    face_not_detected_counter = 0
    log_event("SESSION_START", "Driver monitoring session started")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        faces = face_mesh.process(rgb_frame)

        ear = 0.0
        face_detected = False
        face_box = None
        left_eye = np.array([])
        right_eye = np.array([])

        if faces:
            face_detected = True
            face_not_detected_counter = 0
            landmarks = faces[0]
            face_box = get_face_box(landmarks, frame.shape)
            if face_box is not None:
                draw_face_box(frame, face_box)

            left_eye = face_mesh.get_eye_landmarks(landmarks, LEFT_EYE_INDICES)
            right_eye = face_mesh.get_eye_landmarks(landmarks, RIGHT_EYE_INDICES)

            # Draw clean eye landmarks without clutter
            draw_eye_landmarks(frame, left_eye, right_eye)

            if len(left_eye) == 6 and len(right_eye) == 6:
                left_ear = compute_ear(left_eye)
                right_ear = compute_ear(right_eye)
                ear = (left_ear + right_ear) / 2.0

        else:
            face_not_detected_counter += 1
            if face_not_detected_counter > FACE_NOT_DETECTED_FRAMES:
                log_event("DISTRACTION", "Face not detected for extended period")

        drowsy = drowsiness_detector.update(ear, face_detected=face_detected)
        attention_score = drowsiness_detector.get_score()
        ear_score = drowsiness_detector.get_ear_score()
        attention_tracker.update(attention_score, drowsy)

        alarm_system.trigger_alarm(attention_score)

        fps = fps_counter.update()
        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"EAR Score: {ear_score}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, f"Attention: {attention_score}%", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        if face_detected:
            cv2.putText(frame, f"EAR: {ear:.2f} / {drowsiness_detector.get_ear_threshold():.2f}", (10, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        else:
            cv2.putText(frame, "NO FACE DETECTED", (10, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        status_text = ""
        status_color = (255, 255, 255)
        if drowsiness_detector.calibrating:
            status_text = "CALIBRATING EAR..."
            status_color = (255, 255, 0)  # Yellow
        elif not face_detected:
            status_text = "NO FACE DETECTED"
            status_color = (0, 0, 255)  # Red
        elif drowsy:
            status_text = "DROWSINESS ALERT"
            status_color = (0, 0, 255)  # Red
        elif attention_score < 50:
            status_text = "WARNING: EYES CLOSING"
            status_color = (0, 165, 255)  # Orange
        else:
            status_text = "DRIVER ATTENTIVE"
            status_color = (0, 255, 0)  # Green

        cv2.putText(frame, status_text, (10, 160), cv2.FONT_HERSHEY_SIMPLEX, 0.8, status_color, 2)

        cv2.imshow("Driver Drowsiness Detection", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    face_mesh.close()
    cv2.destroyAllWindows()

    summary = attention_tracker.get_session_summary()
    print("\n--- Session Summary ---")
    print(f"Total Drowsy Events: {summary['total_drowsy_events']}")
    print(f"Average Attention Score: {summary['average_attention_score']}%")
    print(f"Session Duration: {summary['session_duration_minutes']:.1f} minutes")
    log_event("SESSION_END", f"Summary: {summary}")


if __name__ == "__main__":
    main()