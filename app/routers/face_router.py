# app/routers/face_router.py
import numpy as np
import cv2
from fastapi import Form , Query, APIRouter, UploadFile, File, Depends, Path
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.services.face_service import FaceService
from app.schemas.face_schema import FaceRegister
from app.schemas.base_response import BaseResponse
from app.schemas.base_pagging import PaginationRequest
from app.services.impl.face_service_impl import FaceServiceImpl
from app.utils.tenants_exptention import get_tenant_header
router = APIRouter(prefix="/api/v1/face", tags=["Face"], dependencies=[Depends(get_tenant_header)])

def face_service (db: Session = Depends(get_db)) -> FaceService:
    return FaceServiceImpl(db)

@router.post("/register", response_model=BaseResponse)
def register(
    name: str = Form(...),
    employee_id: str = Form(...),
    file: UploadFile = File(...),
    service: FaceService = Depends(face_service)
):
    contents = file.file.read()
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    face = FaceRegister(name=name, employee_id=employee_id)
    result = service.register_face(face, image)
    return result

@router.post("/recognize", response_model=BaseResponse)
def recognize(
    file: UploadFile = File(...),
    service: FaceService = Depends(face_service)
):
    contents = file.file.read()
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    result = service.recognize_face(image)
    return result

@router.delete("/{id}", response_model=BaseResponse)
def delete(
    id: str = Path(...),
    service: FaceService = Depends(face_service)
):
    return service.delete(id)

@router.put("/{id}", response_model=BaseResponse)
def update(
    id: str = Path(...),
    file: UploadFile = File(...),
    service: FaceService = Depends(face_service)
):
    contents = file.file.read()
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    result = service.update(id, image)
    return result

@router.get("", response_model=BaseResponse)
def get_all(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    service: FaceService = Depends(face_service)
):
    page_request = PaginationRequest(page=page, size=size)
    return service.get_all(page_request)