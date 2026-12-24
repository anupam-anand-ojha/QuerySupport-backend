from pydantic import BaseModel, Field
from typing import Literal
from app.services.ticket_service import create_ticket_service
 


class TicketCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    customer_email: str
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=10)

    category: Literal[
        "technical", "billing", "account", "general"
    ]

    priority: Literal[
        "low", "medium", "high"
    ] = "medium"


    title: str = Field(min_length=3, max_length=10)

    description: str = Field(min_length=10)

    category: Literal[
        "technical",
        "billing",
        "account",
        "general"
    ]

    priority: Literal["low", "medium", "high"] = "medium"


class TicketUpdate(BaseModel):
    status: Literal[
        "open",
        "in_progress",
        "resolved"
    ] | None = None

    priority: Literal[
        "low",
        "medium",
        "high"
    ] | None = None

class TicketResponse(BaseModel):
    id: str
    customer_name: str
    customer_email: str
    title: str
    description: str

    category: Literal[
        "technical",
        "billing",
        "account",
        "general"
    ]

    priority: Literal[
        "low",
        "medium",
        "high"
    ]

    status: Literal[
        "open",
        "in_progress",
        "resolved"
    ] = "open"

@router.post("/", status_code=201, response_model=TicketResponse)
async def create_ticket(ticket: TicketCreate):

    ticket_data = ticket.model_dump()

    return await create_ticket_service(ticket_data)