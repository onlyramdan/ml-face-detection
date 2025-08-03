from pydantic import BaseModel, Field
from typing import Generic, TypeVar, List, Optional
from pydantic.generics import GenericModel

T = TypeVar("T")


class PaginationRequest(BaseModel):
    page: int = Field(1, ge=1)
    size: int = Field(10, ge=1, le=100)
    query: Optional[str] = None


class PaginationResponse(GenericModel, Generic[T]):
    total: int
    page: int
    size: int
    items: List[T]
