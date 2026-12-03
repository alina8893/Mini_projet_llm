from datetime import datetime, timezone
from fastapi import FastAPI
from routers import chat, summarise, quiz

app = FastAPI(title="Mini Projet LLM")

app.include_router(chat.router)
app.include_router(summarise.router)
app.include_router(quiz.router)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "version": "1.0.0",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

