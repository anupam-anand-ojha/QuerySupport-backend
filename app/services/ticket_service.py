from app.database.connection import tickets_collection


async def create_ticket_service(ticket_data: dict):
    ticket_data["status"] = "open"

    result = await tickets_collection.insert_one(ticket_data)

    ticket_data["id"] = str(result.inserted_id)

    return ticket_data