from fastapi import APIRouter,HTTPException
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat import ask_llm, LLMServiceError

router=APIRouter(prefix="/chat",tags=["chat"])


@router.post("",response_model=ChatResponse)
def chat (request : ChatRequest):
    clean=request.message.strip()
    if not clean:
        raise HTTPException(status_code=400, detail="message cannot be empty")
    try:
        return ask_llm(clean)
    except LLMServiceError as e:
        raise HTTPException(status_code=503, detail=str(e))
