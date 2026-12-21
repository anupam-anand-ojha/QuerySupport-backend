import os
from dotenv import load_dotenv
from pymongo import AsyncMongoClient

load_dotenv()

MONGODB_URL= os.getenv("MONGODB_URL")
client = AsyncMongoClient(MONGODB_URL)
database = client["quarrysupport"]