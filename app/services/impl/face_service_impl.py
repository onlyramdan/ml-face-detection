# app/services/impl/face_service_impl.py

import numpy as np
from typing import Optional, Tuple

from fastapi import HTTPException

from app.schemas.base_response import BaseResponse
from app.services.face_service import FaceService
from app.repositories.face_repository import FaceRepository
from app.core.face_recognition import get_embedding,euclidean_distance, cosine_similarity
from app.schemas.face_schema import FaceRegister
from app.models.face import Face


class FaceServiceImpl(FaceService):
    def __init__(self, db):
        self.repo = FaceRepository(db)

    def map_to_model(self, face: FaceRegister, embedding: np.ndarray) -> Face:
        return Face.from_dict({
            "name": face.name,
            "employee_id": face.employee_id,
            "embedding": embedding,
        })

    def register_face(self, face: FaceRegister, image: np.ndarray) -> dict:
        embedding = get_embedding(image)
        model = self.map_to_model(face, embedding)
        saved = self.repo.save(model)

        return BaseResponse(
            message="Face registered successfully",
            data=saved.to_dict(),
            status="Created"
        )


    def recognize_face(self, image: np.ndarray, threshold: float = 0.65) -> dict:
        try:
            query_emb = get_embedding(image)
        except Exception as e:
            raise HTTPException(status_code=400, detail="Could process embedding")

        candidates = self.repo.find_all()
        if not candidates:
            raise HTTPException(status_code=400, detail="No faces registered")

        matched_face, distance = self._find_nearest_face(query_emb, candidates)
        similarity = round(1.0 - float(distance), 6)

        if matched_face and distance < threshold:
            return BaseResponse.success(
                message="Face recognized",
                data={
                    "id": matched_face.id,
                    "name": matched_face.name,
                    "employee_id": matched_face.employee_id,
                    "recognized": True,
                    "similarity": similarity,
                    "created_at": matched_face.created_at,
                    "updated_at": matched_face.updated_at,
                    "created_by": matched_face.created_by,
                }
            )
        else:
            return BaseResponse.success(
                message="Face not recognized",
                data={
                    "id": None,
                    "name": None,
                    "employee_id": None,
                    "recognized": False,
                    "similarity": similarity,
                    "created_at": None,
                    "updated_at": None,
                    "created_by": None,
                },
                status="Not Found"
            )

    def _find_nearest_face(self, query_embedding: np.ndarray, candidates: list[Tuple[Face, np.ndarray]]) -> Tuple[Optional[Face], float]:
        min_dist = float("inf")
        best_match = None

        for face, emb in candidates:
            dist = euclidean_distance(query_embedding, emb)
            if dist < min_dist:
                min_dist = dist
                best_match = face

        return best_match, min_dist
