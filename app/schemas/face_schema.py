from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional


class FaceRegister(BaseModel):
    name: str
    employee_id: UUID


class FaceRegisterResponse(BaseModel):
    id: UUID
    name: str
    employee_id: UUID
    created_at: datetime
    updated_at: Optional[datetime]
    created_by: Optional[str]
    updated_by: Optional[str]

    class Config:
        orm_mode = True


class FaceRecognitionResponse(BaseModel):
    id: UUID
    name: str
    employee_id: UUID
    recognized: bool
    similarity: float
    created_at: datetime
    updated_at: Optional[datetime]
    created_by: Optional[str]
    updated_by: Optional[str]

    class Config:
        orm_mode = True
