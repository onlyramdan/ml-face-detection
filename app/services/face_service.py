# app/services/face_service.py
from abc import ABC, abstractmethod
from app.schemas.face_schema import FaceRegister
from app.schemas.base_pagging import PaginationRequest
import numpy as np

class FaceService(ABC):
    @abstractmethod
    def register_face(self, face: FaceRegister, image: np.ndarray) -> dict:
        pass

    @abstractmethod
    def recognize_face(self, image: np.ndarray, threshold: float) -> dict:
        pass

    @abstractmethod
    def delete(self, id: str)-> dict:
        pass

    @abstractmethod
    def update(self, id: str, image: np.ndarray) -> dict:
        pass

    @abstractmethod
    def get_all(self, page_request: PaginationRequest) -> dict:
        pass