from fastapi import FastAPI
from fastapi import APIRouter



router = APIRouter(
    tags=["Tickets"]
)

@router.get("/")
async def get_tickets():
    return{
        "message": "all tickets are fetched successfully"
    }