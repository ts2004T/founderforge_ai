from pymongo import MongoClient
from services.config import MONGO_URI, MONGO_DB

client = MongoClient(MONGO_URI)
db = client[MONGO_DB]
blueprints_collection = db["blueprints"]
