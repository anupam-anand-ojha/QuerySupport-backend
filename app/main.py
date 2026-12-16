from fastapi import FastAPI
from app.routes import health
from app.routes import tickets


app = FastAPI(
    title="QuerySupport API",
    description="AI-Powered Customer Support Backend",
    version="1.0.0."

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

