from datetime import datetime, timezone
from app.routers import chat, summarise, quiz, user, conversation, message
from app.database import Base, engine
from sqlalchemy.orm import Session
from fastapi import FastAPI, Depends
from app.database import get_db
from sqlalchemy import text
from app.models import User, Conversation, Message
from app.schemas.user import UserCreate, UserUpdate, UserOut






Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mini Projet LLM") 

app.include_router(chat.router)
app.include_router(summarise.router)
app.include_router(quiz.router)
app.include_router(user.router)
app.include_router(conversation.router)
app.include_router(message.router)



@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "version": "1.0.0",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"database": "ok"}
