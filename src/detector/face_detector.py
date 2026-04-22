import cv2
import numpy as np


def get_face_box(landmarks, image_shape, margin=0.08):
    if landmarks is None or len(landmarks) == 0:
        return None

    image_height, image_width = image_shape[:2]
    x_coords = landmarks[:, 0]
    y_coords = landmarks[:, 1]

    x_min = int(np.clip(x_coords.min() - image_width * margin, 0, image_width - 1))
    y_min = int(np.clip(y_coords.min() - image_height * margin, 0, image_height - 1))
    x_max = int(np.clip(x_coords.max() + image_width * margin, 0, image_width - 1))
    y_max = int(np.clip(y_coords.max() + image_height * margin, 0, image_height - 1))

    return x_min, y_min, x_max - x_min, y_max - y_min


def draw_face_box(frame, bbox, color=(0, 255, 0), thickness=2):
    if bbox is None:
        return
    x, y, w, h = bbox
    cv2.rectangle(frame, (x, y), (x + w, y + h), color, thickness)
