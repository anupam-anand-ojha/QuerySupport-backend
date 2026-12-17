from fastapi import APIRouter
from app.schemas.tickets import TicketCreate





router = APIRouter(
    tags=["Tickets"]
)

@router.get("/")
async def get_tickets():
    return{
        "message": "all tickets are fetched successfully"
    }

@router.post("/", status_code=201)
async def create_ticket(ticket: TicketCreate):

    return{
        "message": "Ticket created sucessfully",
        "tickets": ticket.model_dump()
    }