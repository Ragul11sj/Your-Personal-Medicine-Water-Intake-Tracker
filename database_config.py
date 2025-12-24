from pymongo import MongoClient
from datetime import datetime
import os


MONGO_URI = "mongodb://localhost:27017/" 
DATABASE_NAME = "medicine_notification_db"

class MongoDB:
    def __init__(self):
        self.client = None
        self.db = None
        self.use_mock = False
    
    def connect(self):
        try:
            self.client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
            self.db = self.client[DATABASE_NAME]
            # Test connection
            self.client.admin.command('ping')
            print("MongoDB connected successfully")
            return True
        except Exception as e:
            print(f"MongoDB connection failed: {e}")
            print("Falling back to mock database for testing...")
            self.use_mock = True
            from src.mock_database import get_mock_db
            self.db = get_mock_db()
            return True
    
    def get_database(self):
        if self.db is None:
            self.connect()
        return self.db
    
    def close_connection(self):
        if self.client and not self.use_mock:
            self.client.close()


mongodb = MongoDB()

def get_db():
    return mongodb.get_database()

USERS_COLLECTION = "users"
MEDICINES_COLLECTION = "medicines"
WATER_SETTINGS_COLLECTION = "water_settings"
NOTIFICATIONS_COLLECTION = "notifications"

def initialize_database():
    db = get_db()
    
    try:
        if not mongodb.use_mock:
            db[USERS_COLLECTION].create_index("email", unique=True)
            db[USERS_COLLECTION].create_index("user_id", unique=True)
            db[MEDICINES_COLLECTION].create_index("user_id")
            db[WATER_SETTINGS_COLLECTION].create_index("user_id", unique=True)
            db[NOTIFICATIONS_COLLECTION].create_index([("user_id", 1), ("scheduled_time", 1)])
        else:
            db.users.create_index("email", unique=True)
            db.medicines.create_index("user_id")
            db.water_settings.create_index("user_id", unique=True)
        
        print("Database initialized with indexes")
    except Exception as e:
        print(f"Error initializing database: {e}")

