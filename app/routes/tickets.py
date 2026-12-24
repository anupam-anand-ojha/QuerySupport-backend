from fastapi import APIRouter
from app.schemas.tickets import TicketCreate, TicketUpdate, TicketResponse
from app.database.connection import tickets_collection
from bson import ObjectId
from fastapi import HTTPException
from app.services.ticket_service import create_ticket_service




router = APIRouter(tags=["Tickets"])


@router.post(
    "/",
    status_code=201,
    response_model=TicketResponse
)
async def create_ticket(ticket: TicketCreate):

    ticket_data = ticket.model_dump()

    ticket_data["status"] = "open"

    result = await tickets_collection.insert_one(ticket_data)

    ticket_data["id"] = str(result.inserted_id)

    return ticket_data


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



@router.get("/{ticket_id}")
async def get_ticket(ticket_id: str):

    if not ObjectId.is_valid(ticket_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid ticket ID"
        )

    ticket = await tickets_collection.find_one(
        {"_id": ObjectId(ticket_id)}
    )

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket["_id"] = str(ticket["_id"])

    return {
        "message": "Ticket fetched successfully",
        "ticket": ticket
    }


@router.patch("/{ticket_id}")
async def update_ticket(ticket_id: str, ticket: TicketUpdate):

    if not ObjectId.is_valid(ticket_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid ticket ID"
        )

    update_data = ticket.model_dump(exclude_none=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No update data provided"
        )

    result = await tickets_collection.update_one(
        {"_id": ObjectId(ticket_id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    updated_ticket = await tickets_collection.find_one(
        {"_id": ObjectId(ticket_id)}
    )

    updated_ticket["_id"] = str(updated_ticket["_id"])

    return {
        "message": "Ticket updated successfully",
        "ticket": updated_ticket
    }



@router.delete("/{ticket_id}")
async def delete_ticket(ticket_id: str):

    if not ObjectId.is_valid(ticket_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid ticket ID"
        )

    result = await tickets_collection.delete_one(
        {"_id": ObjectId(ticket_id)}
    )

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return {
        "message": "Ticket deleted successfully"
    }



@router.get("/", response_model=list[TicketResponse])
async def get_tickets():

    tickets = await tickets_collection.find().to_list(length=100)

    for ticket in tickets:
        ticket["id"] = str(ticket.pop("_id"))

    return tickets



@router.get(
    "/{ticket_id}",
    response_model=TicketResponse
)
async def get_ticket(ticket_id: str):

    if not ObjectId.is_valid(ticket_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid ticket ID"
        )

    ticket = await tickets_collection.find_one(
        {"_id": ObjectId(ticket_id)}
    )

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket["id"] = str(ticket.pop("_id"))

    return ticket


@router.post("/", status_code=201, response_model=TicketResponse)
async def create_ticket(ticket: TicketCreate):

    ticket_data = ticket.model_dump()

    return await create_ticket_service(ticket_data)