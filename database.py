from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["grace_ai"]

users_collection = db["users"]
journals_collection = db["journals"]

# Create indexes
users_collection.create_index("email", unique=True)

def get_db():
    return db