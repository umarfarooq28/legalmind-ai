from pymongo import MongoClient
import os

from dotenv import load_dotenv


load_dotenv()

# ─────────────────────────────────────────
# MongoDB connection
# ─────────────────────────────────────────
Mongo_Url = os.getenv("MONGO_URL")
Mongo_db = os.getenv("MONGO_DB")


client = MongoClient(Mongo_Url)
db = client[Mongo_db]

# collections

audit_collection = db["audit_logs"]
feedback_collection = db["feedback"]