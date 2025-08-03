from mtcnn.mtcnn import MTCNN
import cv2
import numpy as np

def detect_face(image: np.ndarray) -> np.ndarray:
    detector = MTCNN()
    result = detector.detect_faces(image)

    if result:
        x, y, w, h = result[0]['box']
        x, y = max(0, x), max(0, y)
        face = image[y:y + h, x:x + w]
    else:
        face = image
    return cv2.resize(face, (160, 160))

def normalize_image(image: np.ndarray) -> np.ndarray:
    # Convert to float32 & normalize pixel range
    img = image.astype(np.float32) / 255.0
    mean = np.mean(img, axis=(0, 1), keepdims=True)
    std = np.std(img, axis=(0, 1), keepdims=True)
    return (img - mean) / (std + 1e-10)

def preprocess_image(raw_image: np.ndarray) -> np.ndarray:
    face = detect_face(raw_image)
    if face is None:
        raise ValueError("Face not detected")

    normalized = normalize_image(face)
    return (normalized * 255).astype(np.uint8)
