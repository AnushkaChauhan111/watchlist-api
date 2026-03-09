from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ItemRequest(BaseModel):
    title: str
    url: str

class ItemResponse(BaseModel):
    id: int
    title: str
    url: str
    created_at: datetime

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    title: Optional[str] = None
    url: Optional[str] = None