# app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from app.routers import face_router
from app.utils.exception_handlers import http_exception_handler, validation_exception_handler

import uvicorn

app = FastAPI(title="Face Attendance API")

# Registrasi custom exception handler
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)

# Routing
app.include_router(face_router.router)

@app.get("/")
def root():
    return {"message": "Welcome to Face Attendance API"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
