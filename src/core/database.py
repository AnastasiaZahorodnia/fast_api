from pymongo import MongoClient
from src.core.config import settings

_client: MongoClient | None = None

def get_db():
   
    global _client
    if _client is None:
        _client = MongoClient(settings.MONGODB_URL)
    return _client[settings.MONGODB_DB]
