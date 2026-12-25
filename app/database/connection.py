import certifi
from pymongo import MongoClient
from app.config import MONGODB_URI, MONGODB_DATABASE

client = MongoClient(MONGODB_URI, tlsCAFile=certifi.where())

db = client[MONGODB_DATABASE]

policies_collection = db["policies"]


def get_database():
    return db