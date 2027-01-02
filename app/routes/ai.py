from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.ai_service import generate_ai_response
from app.services.conversation_service import (
    add_message_service,
    add_ai_message_service
)

router = APIRouter(tags=["AI"])


class ChatRequest(BaseModel):
    conversation_id: str
    question: str = Field(min_length=2, max_length=2000)


@router.post("/chat")
async def chat_with_ai(data: ChatRequest):
    try:
        # Save user message
        conversation = await add_message_service(
            conversation_id=data.conversation_id,
            message=data.question
        )

        if conversation is None:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found"
            )

        # Generate Gemini response
        answer = await generate_ai_response(data.question)

        if not answer:
            raise HTTPException(
                status_code=502,
                detail="AI returned an empty response"
            )

        # Save AI response
        await add_ai_message_service(
            conversation_id=data.conversation_id,
            message=answer
        )

        return {
            "conversation_id": data.conversation_id,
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
    