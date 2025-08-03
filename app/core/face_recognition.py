# app/core/face_recognition.py
from deepface import DeepFace
import cv2
import numpy as np

def get_embedding(image: np.ndarray) -> np.ndarray:
    img_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    try:
        result = DeepFace.represent(
            img_path=img_rgb,
            model_name="Facenet",
            detector_backend="mtcnn",
            enforce_detection=True,
            align=True
        )
        embedding = result[0]["embedding"]
        return np.array(embedding) / np.linalg.norm(embedding)  # L2 normalize
    except Exception as e:
        raise ValueError(f"Face recognition failed: {str(e)}")

def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    a = a.astype(np.float64)
    b = b.astype(np.float64)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def euclidean_distance(a: np.ndarray, b: np.ndarray) -> float:
    a = a.astype(np.float64)
    b = b.astype(np.float64)
    return np.linalg.norm(a - b)

