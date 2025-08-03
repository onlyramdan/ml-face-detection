from typing import Generic, TypeVar, Optional
from pydantic import BaseModel
from pydantic.generics import GenericModel

T = TypeVar('T')

class BaseResponse(GenericModel, Generic[T]):
    status: str
    message: Optional[str] = None
    data: Optional[T] = None

    @classmethod
    def success(cls, message: str  = None, data: T = None, status: str = "Success"):
        return cls(status=status, message=message, data=data)