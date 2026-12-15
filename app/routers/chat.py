
from fastapi import APIRouter, HTTPException, Depends
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat import ask_llm, LLMServiceError, build_history
from sqlalchemy.orm import Session
from app import crud
from app.database import get_db

router = APIRouter(prefix="/ai", tags=["chat"])


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    clean = request.message.strip()

    if not clean:
        raise HTTPException(
            status_code=400,
            detail="message cannot be empty"
        )

    conv = crud.get_conversation(db, request.conversation_id)

    if not conv:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    crud.create_message(db, "user", clean, conv.id)

    history = build_history(db, conv.id)

    try:
        result = ask_llm(history=history)
    except LLMServiceError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        ) from error

    crud.create_message(
        db,
        "assistant",
        result["answer"],
        conv.id
    )

    return {
        "conversation_id": conv.id,
        "answer": result["answer"],
        "model": result["model"],
        "tokens_used": result["tokens_used"]
    }
