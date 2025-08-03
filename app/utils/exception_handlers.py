from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi import Request, HTTPException
from app.schemas.base_response import BaseResponse

async def http_exception_handler(request: Request, exc: HTTPException):
    response = BaseResponse[str](
        status="Error",
        message=exc.detail if isinstance(exc.detail, str) else str(exc.detail),
        data=None
    )
    return JSONResponse(
        status_code=exc.status_code,
        content=response.model_dump()
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    response = BaseResponse[str](
        status="Error",
        message="Validation Error",
        data=exc.errors()
    )
    return JSONResponse(
        status_code=422,
        content=response.model_dump()
    )