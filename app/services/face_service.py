# app/services/face_service.py
from abc import ABC, abstractmethod
from app.schemas.face_schema import FaceRegister
import numpy as np

class FaceService(ABC):
    @abstractmethod
    def register_face(self, face: FaceRegister, image: np.ndarray) -> dict:
        pass

    @abstractmethod
    def recognize_face(self, image: np.ndarray, threshold: float = 1.0) -> dict:
        pass