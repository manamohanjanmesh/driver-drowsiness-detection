import numpy as np

try:
    import mediapipe as mp
except ImportError as e:
    raise ImportError(
        f"MediaPipe is required for this system. Install it with `pip install mediapipe`. {e}"
    )


class MediaPipeFaceMesh:
    def __init__(self, min_detection_confidence=0.7, min_tracking_confidence=0.7):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=False,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

    def process(self, rgb_frame):
        results = self.face_mesh.process(rgb_frame)
        if not results.multi_face_landmarks:
            return []

        image_height, image_width = rgb_frame.shape[:2]
        faces = []
        for face_landmarks in results.multi_face_landmarks:
            coordinates = np.array(
                [
                    [lm.x * image_width, lm.y * image_height]
                    for lm in face_landmarks.landmark
                ],
                dtype=np.float32,
            )
            faces.append(coordinates)
        return faces

    def get_eye_landmarks(self, landmarks, eye_indices):
        if landmarks is None or len(landmarks) == 0:
            return np.array([])
        return landmarks[eye_indices]

    def close(self):
        self.face_mesh.close()