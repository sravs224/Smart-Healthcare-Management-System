
import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MongoDB connection
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)

# Check database connection
try:
    client.admin.command("ping")
    print("MongoDB Connected Successfully!")

    # Database
    db = client["smart_healthcare"]

    # Collections
    patients = db["patients"]
    doctors = db["doctors"]
    appointments = db["appointments"]
    reminders = db["reminders"]
    records = db["medical_records"]

    print("Database: smart_healthcare")
    print("Collections ready!")

except Exception as e:
    print("MongoDB Connection Error:", e)
    raise
