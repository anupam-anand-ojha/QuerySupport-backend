from fastapi import FastAPI
from app.routes import health


app = FastAPI()

app.include_router(health.router)

@app.get("/")
async def home():
    return{
        "message": "welcome to QuerySupport"
    }

