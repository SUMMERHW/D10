from pydantic import BaseModel, ConfigDict
from typing import Optional

class BookCreateSchema(BaseModel):
    title: str
    author: str
    price: float
    quantity: Optional[int] = 0

class BookUpdateSchema(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None

class BookResponseSchema(BaseModel):
    id: int
    title: str
    author: str
    price: float
    quantity: int

    # Bắt buộc theo cấu hình Pydantic V2
    model_config = ConfigDict(from_attributes=True)