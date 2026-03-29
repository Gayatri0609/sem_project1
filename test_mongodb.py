from pymongo import MongoClient
from datetime import datetime

def test_mongodb_connection():
    try:
        # Connect to MongoDB
        client = MongoClient('mongodb://localhost:27017/')
        
        # Test connection
        client.admin.command('ping')
        print("✅ MongoDB connected successfully!")
        
        # Use your event_planning database
        db = client['event_planning']
        
        # Show existing collections
        collections = db.list_collection_names()
        print("📁 Collections found:", collections)
        
        # Test insert
        test_data = {
            "test_message": "Hello from PyMongo!",
            "timestamp": datetime.now()
        }
        
        # Create a test collection and insert data
     result = db.test_collection.insert_one(test_data)
        print("✅ Test data inserted with ID:", result.inserted_id)
        
        # Read data back
        retrieved_data = db.test_collection.find_one({"test_message": "Hello from PyMongo!"})
        print("✅ Data retrieved:", retrieved_data)
        
        # Clean up
        db.test_collection.drop()
        print("✅ Test collection cleaned up")
        
        return True
        
    except Exception as e:
        print("❌ MongoDB connection failed:", e)
        return False

if __name__ == '__main__':
    test_mongodb_connection()