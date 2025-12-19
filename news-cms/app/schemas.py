# app/schemas.py
from pydantic import BaseModel
from datetime import datetime

class NewsBase(BaseModel):
    title: str
    body: str

class NewsCreate(NewsBase):
    pass

class NewsUpdate(NewsBase):
    pass

class NewsOut(NewsBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
