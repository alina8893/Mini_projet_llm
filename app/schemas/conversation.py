from pydantic import BaseModel
from typing import Optional

class ConversationCreate(BaseModel):
    user_id: int
    title: str

class ConversationUpdate(BaseModel):
    title: Optional[str] = None

class ConversationOut(BaseModel):
    id: int
    user_id: int
    title: str

    class Config:
        from_attributes = True
