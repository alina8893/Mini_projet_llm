from fastapi import APIRouter, HTTPException
from app.schemas.quiz import QuizRequest, QuizResponse
from app.services.quiz import generate_quiz
from app.services.chat import LLMServiceError

router = APIRouter(
    prefix="/quiz",
    tags=["quiz"]
)


@router.post("", response_model=QuizResponse)
def quiz(request: QuizRequest):

    if not request.topic.strip():
        raise HTTPException(
            status_code=400,
            detail="topic cannot be empty"
        )

    if request.num_questions <= 0:
        raise HTTPException(
            status_code=400,
            detail="num_questions must be greater than zero"
        )

    try:
        result = generate_quiz(request)

        return {
            "quiz": result["answer"],
            "model": result["model"],
            "tokens_used": result["tokens_used"],
        }

    except LLMServiceError as e:
        raise HTTPException(
            status_code=503,
            detail=str(e)
        )