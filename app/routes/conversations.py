from fastapi import APIRouter

from app.schemas.conversation import ConversationCreate
from app.services.conversation_service import create_conversation_service

router = APIRouter(tags=["Conversations"])


@router.post("/")
async def create_conversation(data: ConversationCreate):

    conversation = await create_conversation_service(
        customer_email=data.customer_email,
        message=data.message
    )

    return {
        "message": "Conversation created successfully",
        "conversation": conversation
    }
