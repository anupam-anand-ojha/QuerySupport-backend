from app.database.connection import conversations_collection
from bson import ObjectId



async def create_conversation_service(
    customer_email: str,
    message: str
):
    conversation_data = {
        "customer_email": customer_email,
        "messages": [
            {
                "role": "user",
                "content": message
            }
        ]
    }

    result = await conversations_collection.insert_one(
        conversation_data
    )

    return {
        "conversation_id": str(result.inserted_id),
        **conversation_data
    }


async def add_message_service(
    conversation_id: str,
    message: str
):
    if not ObjectId.is_valid(conversation_id):
        return None

    result = await conversations_collection.update_one(
        {"_id": ObjectId(conversation_id)},
        {
            "$push": {
                "messages": {
                    "role": "user",
                    "content": message
                }
            }
        }
    )

    if result.matched_count == 0:
        return None

    return await conversations_collection.find_one(
        {"_id": ObjectId(conversation_id)}
    )

async def add_ai_message_service(
    conversation_id: str,
    message: str
):
    if not ObjectId.is_valid(conversation_id):
        return None

    result = await conversations_collection.update_one(
        {"_id": ObjectId(conversation_id)},
        {
            "$push": {
                "messages": {
                    "role": "assistant",
                    "content": message
                }
            }
        }
    )

    if result.matched_count == 0:
        return None

    return True
