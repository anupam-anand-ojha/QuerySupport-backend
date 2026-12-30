from fastapi import FastAPI
from app.routes import health
from app.routes import tickets
from contextlib import asynccontextmanager
from app.database.connection import client
from app.routes import health, tickets, ai
from app.routes import health, tickets, ai, conversations

@asynccontextmanager
async def lifespan(app: FastAPI):
    await client.admin.command("ping")
    print("MongoDB connect sucessfully")

    yield

    await client.close()
    print("MongoDB connection close")
    

app = FastAPI(
    title="QuerySupport API",
    description="AI-Powered Customer Support Backend",
    version="1.0.0",
    lifespan=lifespan
    )



app.include_router(health.router)

app.include_router(
    tickets.router,
    prefix="/api/v1/tickets"
)

@app.get("/")
async def home():
    return{
        "message": "welcome to QuerySupport"
    }


app.include_router(ai.router, prefix="/api/v1/ai")

app.include_router(
    conversations.router,
    prefix="/api/v1/conversations"
)
