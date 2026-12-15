
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app import crud
from app.schemas.message import MessageCreate, MessageUpdate, MessageOut
from typing import List, Optional

router = APIRouter(prefix="/messages", tags=["messages"])


@router.post("/", response_model=MessageOut)
def create_message(data: MessageCreate, db: Session = Depends(get_db)):
    return crud.create_message(db, data.conversation_id, data.content)


@router.get("/", response_model=List[MessageOut])
def get_messages(db: Session = Depends(get_db)):
    return crud.get_messages(db)


@router.get("/{message_id}", response_model=MessageOut)
def get_message(message_id: int, db: Session = Depends(get_db)):
    message = crud.get_message(db, message_id)
    if not message:
        raise HTTPException(404, detail="Message not found")
    return message

@router.get("/filter", response_model=List[MessageOut])
def get_filtered_messages(
    message_id: Optional[int] = None,
    user_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    return crud.get_filtered_messages(db, message_id, user_id)

@router.get("/conversation/{conversation_id}", response_model=List[MessageOut])
def get_conversation_messages(conversation_id: int, db: Session = Depends(get_db)):
    return crud.get_conversation_messages(db, conversation_id)


@router.put("/{message_id}", response_model=MessageOut)
def update_message(message_id: int, data: MessageUpdate, db: Session = Depends(get_db)):
    message = crud.get_message(db, message_id)
    if not message:
        raise HTTPException(404, detail="Message not found")
    return crud.update_message(db, message_id, data.content)


@router.delete("/{message_id}")
def delete_message(message_id: int, db: Session = Depends(get_db)):
    message = crud.get_message(db, message_id)
    if not message:
        raise HTTPException(404, detail="Message not found")
    crud.delete_message(db, message_id)
    return {"delete": True}

