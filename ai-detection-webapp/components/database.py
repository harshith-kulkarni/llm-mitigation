"""
MongoDB Database Configuration and Models
Handles user authentication and detection results storage
"""

import os
from datetime import datetime, timezone
from typing import Optional, List, Dict, Any
import pymongo
from pymongo import MongoClient
import bcrypt
import secrets
from dotenv import load_dotenv

# Load environment variables
load_dotenv('.env.local')  # Specify the .env.local file

class DatabaseManager:
    """MongoDB database manager for AI Detection Platform"""
    
    def __init__(self):
        """Initialize database connection"""
        self.client = None
        self.db = None
        self.users_collection = None
        self.data_collection = None
        self.connect()
    
    def connect(self):
        """Connect to MongoDB database"""
        try:
            # Get MongoDB URI from environment or use default
            mongodb_uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
            
            # Debug: Print the URI being used (hide password for security)
            if 'mongodb+srv://' in mongodb_uri:
                print("🔗 Connecting to MongoDB Atlas...")
            else:
                print(f"🔗 Connecting to MongoDB at: {mongodb_uri}")
            
            # Connect to MongoDB
            self.client = MongoClient(mongodb_uri)
            
            # Select database
            db_name = os.getenv('DB_NAME', 'ai_detection_platform')
            self.db = self.client[db_name]
            
            # Get collections
            self.users_collection = self.db['users']
            self.data_collection = self.db['detection_results']
            
            # Create indexes for better performance
            self.create_indexes()
            
            # Test connection
            self.client.admin.command('ping')
            print("✅ Connected to MongoDB successfully!")
            
        except Exception as e:
            print(f"❌ Failed to connect to MongoDB: {e}")
            # For development, we'll continue without database
            self.client = None
            self.db = None
    
    def create_indexes(self):
        """Create database indexes for better performance"""
        try:
            # User collection indexes
            self.users_collection.create_index("email", unique=True)
            self.users_collection.create_index("access_token", unique=True)
            
            # Detection results collection indexes
            self.data_collection.create_index("user_email")
            self.data_collection.create_index("timestamp")
            self.data_collection.create_index([("user_email", 1), ("timestamp", -1)])
            
        except Exception as e:
            print(f"Warning: Could not create indexes: {e}")
    
    def is_connected(self) -> bool:
        """Check if database is connected"""
        return self.client is not None and self.db is not None

class UserManager:
    """Handle user authentication and management"""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager
    
    def generate_access_token(self) -> str:
        """Generate a unique 16-character access token"""
        return secrets.token_hex(8).upper()
    
    def hash_password(self, password: str) -> str:
        """Hash password using bcrypt"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    def verify_password(self, password: str, hashed: str) -> bool:
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    def create_user(self, name: str, email: str, password: str) -> Dict[str, Any]:
        """Create a new user account"""
        try:
            if not self.db.is_connected():
                return {"success": False, "message": "Database not connected"}
            
            # Check if user already exists
            if self.db.users_collection.find_one({"email": email}):
                return {"success": False, "message": "Email already registered"}
            
            # Generate access token
            access_token = self.generate_access_token()
            
            # Ensure access token is unique
            while self.db.users_collection.find_one({"access_token": access_token}):
                access_token = self.generate_access_token()
            
            # Hash password
            password_hash = self.hash_password(password)
            
            # Create user document
            user_doc = {
                "name": name,
                "email": email,
                "password_hash": password_hash,
                "access_token": access_token,
                "created_at": datetime.now(timezone.utc),
                "last_login": None,
                "is_active": True
            }
            
            # Insert user
            result = self.db.users_collection.insert_one(user_doc)
            
            if result.inserted_id:
                return {
                    "success": True,
                    "message": "User created successfully",
                    "access_token": access_token,
                    "user_id": str(result.inserted_id)
                }
            else:
                return {"success": False, "message": "Failed to create user"}
                
        except Exception as e:
            return {"success": False, "message": f"Error creating user: {str(e)}"}
    
    def authenticate_user(self, email: str, password: str) -> Dict[str, Any]:
        """Authenticate user login"""
        try:
            if not self.db.is_connected():
                return {"success": False, "message": "Database not connected"}
            
            # Find user by email
            user = self.db.users_collection.find_one({"email": email})
            
            if not user:
                return {"success": False, "message": "Invalid email or password"}
            
            # Verify password
            if not self.verify_password(password, user["password_hash"]):
                return {"success": False, "message": "Invalid email or password"}
            
            # Update last login
            self.db.users_collection.update_one(
                {"_id": user["_id"]},
                {"$set": {"last_login": datetime.now(timezone.utc)}}
            )
            
            return {
                "success": True,
                "message": "Login successful",
                "user": {
                    "name": user["name"],
                    "email": user["email"],
                    "access_token": user["access_token"]
                }
            }
            
        except Exception as e:
            return {"success": False, "message": f"Authentication error: {str(e)}"}
    
    def validate_access_token(self, email: str, access_token: str) -> Dict[str, Any]:
        """Validate access token for a user"""
        try:
            if not self.db.is_connected():
                return {"success": False, "message": "Database not connected"}
            
            # Find user and validate token
            user = self.db.users_collection.find_one({
                "email": email,
                "access_token": access_token,
                "is_active": True
            })
            
            if user:
                return {"success": True, "message": "Access token valid"}
            else:
                return {"success": False, "message": "Invalid access token"}
                
        except Exception as e:
            return {"success": False, "message": f"Token validation error: {str(e)}"}
    
    def get_user_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Get user information by email"""
        try:
            if not self.db.is_connected():
                return None
            
            user = self.db.users_collection.find_one({"email": email})
            if user:
                # Remove sensitive information
                user.pop("password_hash", None)
                user["_id"] = str(user["_id"])
                return user
            return None
            
        except Exception as e:
            print(f"Error getting user: {e}")
            return None

class DetectionResultsManager:
    """Handle detection results storage and analytics"""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager
    
    def store_detection_result(self, user_email: str, model_type: str, 
                             result: str, confidence: float, 
                             raw_response: Dict[str, Any],
                             file_size: Optional[int] = None,
                             processing_time: Optional[float] = None) -> Dict[str, Any]:
        """Store detection result in database"""
        try:
            if not self.db.is_connected():
                return {"success": False, "message": "Database not connected"}
            
            # Create detection result document
            result_doc = {
                "user_email": user_email,
                "model_type": model_type,  # "text", "image", "video", "face"
                "result": result,  # "AI-generated", "Human-made"
                "confidence": confidence,
                "raw_response": raw_response,
                "timestamp": datetime.now(timezone.utc),
                "file_size": file_size,
                "processing_time": processing_time
            }
            
            # Insert result
            insert_result = self.db.data_collection.insert_one(result_doc)
            
            if insert_result.inserted_id:
                return {
                    "success": True,
                    "message": "Detection result stored successfully",
                    "result_id": str(insert_result.inserted_id)
                }
            else:
                return {"success": False, "message": "Failed to store result"}
                
        except Exception as e:
            return {"success": False, "message": f"Error storing result: {str(e)}"}
    
    def get_user_analytics(self, user_email: str) -> Dict[str, Any]:
        """Get analytics data for a user"""
        try:
            if not self.db.is_connected():
                return {
                    "success": False,
                    "message": "Database not connected",
                    "analytics": {"ai_count": 0, "human_count": 0, "total": 0}
                }
            
            # Aggregate results by type
            pipeline = [
                {"$match": {"user_email": user_email}},
                {"$group": {
                    "_id": "$result",
                    "count": {"$sum": 1}
                }}
            ]
            
            results = list(self.db.data_collection.aggregate(pipeline))
            
            # Process results
            ai_count = 0
            human_count = 0
            
            for result in results:
                if result["_id"] == "AI-generated":
                    ai_count = result["count"]
                elif result["_id"] == "Human-made":
                    human_count = result["count"]
            
            total = ai_count + human_count
            
            # Calculate percentages
            ai_percentage = (ai_count / total * 100) if total > 0 else 0
            human_percentage = (human_count / total * 100) if total > 0 else 0
            
            return {
                "success": True,
                "analytics": {
                    "ai_count": ai_count,
                    "human_count": human_count,
                    "total": total,
                    "ai_percentage": round(ai_percentage, 1),
                    "human_percentage": round(human_percentage, 1)
                }
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"Error getting analytics: {str(e)}",
                "analytics": {"ai_count": 0, "human_count": 0, "total": 0}
            }
    
    def get_recent_detections(self, user_email: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent detection results for a user"""
        try:
            if not self.db.is_connected():
                return []
            
            # Get recent results
            results = list(self.db.data_collection.find(
                {"user_email": user_email}
            ).sort("timestamp", -1).limit(limit))
            
            # Format results
            formatted_results = []
            for result in results:
                formatted_results.append({
                    "type": result["model_type"].title(),
                    "result": result["result"],
                    "confidence": f"{result['confidence']:.1%}" if result['confidence'] <= 1 else f"{result['confidence']:.1f}%",
                    "date": result["timestamp"].strftime("%Y-%m-%d %H:%M")
                })
            
            return formatted_results
            
        except Exception as e:
            print(f"Error getting recent detections: {e}")
            return []
    
    def get_model_type_stats(self, user_email: str) -> Dict[str, int]:
        """Get statistics by model type for a user"""
        try:
            if not self.db.is_connected():
                return {}
            
            pipeline = [
                {"$match": {"user_email": user_email}},
                {"$group": {
                    "_id": "$model_type",
                    "count": {"$sum": 1}
                }}
            ]
            
            results = list(self.db.data_collection.aggregate(pipeline))
            
            stats = {}
            for result in results:
                stats[result["_id"]] = result["count"]
            
            return stats
            
        except Exception as e:
            print(f"Error getting model stats: {e}")
            return {}

# Global database instances
db_manager = DatabaseManager()
user_manager = UserManager(db_manager)
results_manager = DetectionResultsManager(db_manager)

def get_db_manager():
    """Get database manager instance"""
    return db_manager

def get_user_manager():
    """Get user manager instance"""
    return user_manager

def get_results_manager():
    """Get results manager instance"""
    return results_manager