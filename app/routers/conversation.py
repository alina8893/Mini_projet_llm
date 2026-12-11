from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app import crud
from app.schemas.conversation import ConversationCreate, ConversationUpdate, ConversationOut

router = APIRouter(prefix="/conversations", tags=["conversations"])


@router.post("/", response_model=ConversationOut)
def create_conversation(data: ConversationCreate, db: Session = Depends(get_db)):
    return crud.create_conversation(db, data.user_id, data.title)


@router.get("/", response_model=List[ConversationOut])
def get_conversations(db: Session = Depends(get_db)):
    return crud.get_conversations(db)


@router.get("/{conversation_id}", response_model=ConversationOut)
def get_conversation(conversation_id: int, db: Session = Depends(get_db)):
    conversation = crud.get_conversation(db, conversation_id)
    if not conversation:
        raise HTTPException(404, detail="Conversation not found")
    return conversation


@router.get("/user/{user_id}", response_model=List[ConversationOut])
def get_user_conversations(user_id: int, db: Session = Depends(get_db)):
    return crud.get_user_conversations(db, user_id)


@router.put("/{conversation_id}", response_model=ConversationOut)
def update_conversation(conversation_id: int, data: ConversationUpdate, db: Session = Depends(get_db)):
    conversation = crud.get_conversation(db, conversation_id)
    if not conversation:
        raise HTTPException(404, detail="Conversation not found")
    return crud.update_conversation(db, conversation_id, data.title)


@router.delete("/{conversation_id}")
def delete_conversation(conversation_id: int, db: Session = Depends(get_db)):
    conversation = crud.get_conversation(db, conversation_id)
    if not conversation:
        raise HTTPException(404, detail="Conversation not found")
    crud.delete_conversation(db, conversation_id)
    return {"delete": True}
