import os
from dotenv import load_dotenv
from pymongo import AsyncMongoClient

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL")

if not MONGODB_URL:
    raise RuntimeError("MONGODB_URL is missing")

client = AsyncMongoClient(MONGODB_URL)

database = client["querysupport"]

tickets_collection = database["tickets"]

conversations_collection = database["conversations"]