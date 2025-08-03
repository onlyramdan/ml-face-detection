# app/repositories/face_repository.py

import pickle
import numpy as np
from typing import Optional
from sqlalchemy.orm import Session
from app.models.face import Face


class FaceRepository:
    def __init__(self, db: Session):
        self.db = db

    def save(self, face: Face):
        existing = self.find_by_employee_id(face.employee_id)
        if existing:
            existing.name = face.name
            existing.embedding = face.embedding
        else:
            self.db.add(face)

        self.db.commit()
        self.db.refresh(face if not existing else existing)
        return existing if existing else face

    def find_all(self) -> list[tuple[Face, np.ndarray]]:
        rows = self.db.query(Face).all()
        return [(r, pickle.loads(r.embedding)) for r in rows]

    def find_by_employee_id(self, employee_id: str) -> Optional[Face]:
        return self.db.query(Face).filter(Face.employee_id == employee_id).first()

    def exists_by_employee_id(self, employee_id: str) -> bool:
        return self.find_by_employee_id(employee_id) is not None
