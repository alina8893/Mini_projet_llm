
import os
import time
from dotenv import load_dotenv
from groq import Groq, APIStatusError, APIConnectionError
from sqlalchemy.orm import Session
from app import crud

load_dotenv()


class LLMServiceError(Exception):
    pass


client = Groq(api_key=os.getenv("GROQ_API_KEY"))


MODELS = [
    "llama-3.1-8b-instant",
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b",
]

RETRY_CODES = (429, 500, 502, 503, 504)

SYSTEM_PROMPT = (
    "Tu es un assistant pédagogique. "
    "Explique simplement, avec des exemples."
)


def ask_llm(
    history,
    system_prompt=SYSTEM_PROMPT,
    max_tokens=1000
):
    messages = [
        {"role": "system", "content": system_prompt}
    ] + history

    for model in MODELS:
        for attempt in range(3):
            try:
                response = client.chat.completions.create(
                    model=model,
                    messages=messages,
                    temperature=0.3,
                    max_tokens=max_tokens,
                )

                return {
                    "answer": response.choices[0].message.content,
                    "model": response.model,
                    "tokens_used": response.usage.total_tokens,
                }

            except APIStatusError as error:
                if error.status_code in (401, 403):
                    raise LLMServiceError("Invalid API key")

                if error.status_code not in RETRY_CODES:
                    break

                time.sleep(2 * (attempt + 1))

            except APIConnectionError:
                time.sleep(2 * (attempt + 1))

    raise LLMServiceError("AI service is busy")


def build_history(
    db: Session,
    conversation_id: int
):
    rows = crud.get_messages_by_conversation(
        db, conversation_id
    )

    return [
        {
            "role": m.role,
            "content": m.content
        }
        for m in rows
    ]
