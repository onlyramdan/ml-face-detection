# app/routers/face_router.py
import numpy as np
import cv2
from fastapi import Form
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.impl.face_service_impl import FaceServiceImpl
from app.schemas.face_schema import FaceRegister
from app.schemas.base_response import BaseResponse
from app.utils.tenants_exptention import get_tenant_header
router = APIRouter(prefix="/api/v1/face", tags=["Face"], dependencies=[Depends(get_tenant_header)])


@router.post("/register", response_model=BaseResponse)
def register(
    name: str = Form(...),
    employee_id: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    service = FaceServiceImpl(db)
    contents = file.file.read()
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    face = FaceRegister(name=name, employee_id=employee_id)
    result = service.register_face(face, image)
    return result

@router.post("/recognize", response_model=BaseResponse)
def recognize(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    service = FaceServiceImpl(db)
    contents = file.file.read()
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    result = service.recognize_face(image)
    return result
