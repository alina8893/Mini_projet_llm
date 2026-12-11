from pydantic import BaseModel
from typing import Optional

class MessageCreate(BaseModel):
    conversation_id: int
    content: str

class MessageUpdate(BaseModel):
    content: Optional[str] = None

class MessageOut(BaseModel):
    id: int
    conversation_id: int
    content: str

    class Config:
        from_attributes = True
