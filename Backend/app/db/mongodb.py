from pymongo import MongoClient, ASCENDING
from app.core.config import settings

client = MongoClient(settings.MONGO_URI)
db = client[settings.MONGO_DB]


def get_db():
    return db


def create_indexes():
    db.products.create_index([("slug", ASCENDING)], unique=True)
    db.categories.create_index([("slug", ASCENDING)], unique=True)
    db.inquiries.create_index([("createdAt", ASCENDING)])
    db.orders.create_index([("createdAt", ASCENDING)])
