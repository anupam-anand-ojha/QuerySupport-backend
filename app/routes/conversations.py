from fastapi import APIRouter,HTTPException

from app.schemas.conversation import ConversationCreate,ConversationMessageCreate
from app.services.conversation_service import create_conversation_service, add_message_service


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

@router.post("/{conversation_id}/messages")
async def add_conversation_message(
    conversation_id: str,
    data: ConversationMessageCreate
):
    conversation = await add_message_service(
        conversation_id=conversation_id,
        message=data.message
    )

    if conversation is None:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found or invalid ID"
        )

    conversation["_id"] = str(conversation["_id"])

    return {
        "message": "Message added successfully",
        "conversation": conversation
    }
