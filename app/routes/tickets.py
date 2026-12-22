from fastapi import APIRouter
from app.schemas.tickets import TicketCreate
from app.database.connection import tickets_collection




router = APIRouter(tags=["Tickets"])

@router.post("/", status_code=201)
async def create_ticket(ticket: TicketCreate):

    ticket_data = ticket.model_dump()

    result = await tickets_collection.insert_one(ticket_data)

    return {
        "message": "Ticket created successfully",
        "ticket_id": str(result.inserted_id),
        "ticket": ticket_data
    }