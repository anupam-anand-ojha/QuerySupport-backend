from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.ai_service import generate_ai_response

router = APIRouter(tags=["AI"])


class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=2000)


@router.post("/chat")
async def chat_with_ai(data: ChatRequest):

    answer = await generate_ai_response(data.question)

    return {
        "question": data.question,
        "answer": answer
    }