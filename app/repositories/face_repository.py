# app/repositories/face_repository.py

import pickle
from datetime import datetime
from typing import Optional
import numpy as np
from sqlalchemy.orm import Session
from sqlalchemy import and_, select, func
from typing import List
from app.models.face import Face


class FaceRepository:
    def __init__(self, db: Session):
        self.db = db

    def save(self, face: Face) -> Face:
        existing = self.find_by_employee_id(face.employee_id)
        if existing:
            existing.name = face.name
            existing.embedding = face.embedding
        else:
            self.db.add(face)

        self.db.commit()
        self.db.refresh(face if not existing else existing)
        return existing if existing else face

    def find_all_paginated(self, page: int = 1, size: int = 10) -> tuple[int, List[Face]]:
        offset = (page - 1) * size

        total = self.db.scalar(
            select(func.count()).select_from(Face).where(Face.deleted_at.is_(None))
        )
        stmt = (
            select(Face)
            .where(Face.deleted_at.is_(None))
            .order_by(Face.created_at.desc())
            .offset(offset)
            .limit(size)
        )

        items = self.db.execute(stmt).scalars().all()
        return total, items

    def find_by_employee_id(self, employee_id: str) -> Optional[Face]:
        return (
            self.db.query(Face)
            .filter(and_(Face.employee_id == employee_id, Face.deleted_at.is_(None)))
            .first()
        )

    def find_all(self) -> list[tuple[Face, np.ndarray]]:
        rows = self.db.query(Face).filter(Face.deleted_at.is_(None)).all()
        return [(r, pickle.loads(r.embedding)) for r in rows]

    def exists_by_employee_id(self, employee_id: str) -> bool:
        return self.find_by_employee_id(employee_id) is not None

    def exists_by_id(self, id: str) -> bool:
        return (
            self.db.query(Face)
            .filter(and_(Face.id == id, Face.deleted_at.is_(None)))
            .first()
            is not None
        )

    def delete_by_id(self, id: str) -> None:
        face = self.db.query(Face).filter(Face.id == id).first()
        if face and face.deleted_at is None:
            face.deleted_at = datetime.utcnow()
            self.db.commit()

    def update(self, id: str, image: np.ndarray) -> Optional[Face]:
        face = self.db.query(Face).filter(Face.id == id, Face.deleted_at.is_(None)).first()
        face.embedding = pickle.dumps(image)
        face.updated_at = datetime.utcnow()
        self.db.commit()
        self.db.refresh(face)
        return face
