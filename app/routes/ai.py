from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.ai_service import generate_ai_response

router = APIRouter(tags=["AI"])


class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=2000)


@router.post("/chat")
async def chat_with_ai(data: ChatRequest):
    try:
        answer = await generate_ai_response(data.question)

        if not answer:
            raise HTTPException(
                status_code=502,
                detail="AI service returned an empty response"
            )

        return {
            "question": data.question,
            "answer": answer
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI service is temporarily unavailable"
        )
    