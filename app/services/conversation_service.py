from app.database.connection import conversations_collection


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

