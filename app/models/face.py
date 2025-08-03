
from datetime import datetime
from sqlalchemy import Column, String, DateTime, LargeBinary
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
import uuid
import pickle

Base = declarative_base()

class Face(Base):
    __tablename__ = "face"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    employee_id = Column(UUID(as_uuid=True), unique=True, default=uuid.uuid4, nullable=False)
    embedding = Column(LargeBinary(), nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(100), default='admin', nullable=True)
    updated_by = Column(String(100), default='admin', nullable=True)
    deleted_at = Column(DateTime, nullable=True)

    def to_dict(self):
        return {
            "id": str(self.id),
            "name": self.name,
            "employee_id": str(self.employee_id),
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "created_by": self.created_by,
            "updated_by": self.updated_by,
            "deleted_at": self.deleted_at.isoformat() if self.deleted_at else None,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            name=data.get("name"),
            employee_id= data["employee_id"],
            embedding=pickle.dumps(data.get("embedding")),
            created_by=data.get("created_by", "admin"),
            updated_by=data.get("updated_by", "admin")
        )
