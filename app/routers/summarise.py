from fastapi import APIRouter, HTTPException
from schemas.summarise import SummariseRequest, SummariseResponse
from services.summarise import summarise_llm
from services.chat import LLMServiceError

router = APIRouter(prefix="/summarise", tags=["summarise"])


@router.post("", response_model=SummariseResponse)
def summarise(request: SummariseRequest):
    if not request.text.strip():
        raise HTTPException(
            status_code=400,
            detail="text cannot be empty",
        )

    try:
        result = summarise_llm(request)

        return {
            "summary": result["answer"],
            "model": result["model"],
            "tokens_used": result["tokens_used"],
        }

    except LLMServiceError as e:
        raise HTTPException(
            status_code=503,
            detail=str(e),
        )
    