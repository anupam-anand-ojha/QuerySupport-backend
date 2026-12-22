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


@router.get("/")
async def get_tickets():

    tickets = await tickets_collection.find().to_list(length=100)

    for ticket in tickets:
        ticket["_id"] = str(ticket["_id"])

    return {
        "message": "Tickets fetched successfully",
        "total": len(tickets),
        "tickets": tickets
    }