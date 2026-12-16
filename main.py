from fastapi import FastAPI

app = FastAPI();

@app.get("/")
async def home():
    return{
        "message": "welcome to Quarry Support"
    }

@app.get("/health")
async def health_check():
    return{
        "message": "server is running"
    }

