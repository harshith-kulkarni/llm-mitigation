"""
Authentication Module
Handles user signup, login, and access token validation
"""

import jwt
import os
from datetime import datetime, timedelta, timezone
from typing import Dict, Any, Optional
from .database import get_user_manager, get_db_manager

class AuthManager:
    """Handle authentication operations"""
    
    def __init__(self):
        self.user_manager = get_user_manager()
        self.db_manager = get_db_manager()
        self.jwt_secret = os.getenv('JWT_SECRET_KEY', 'your-secret-key-change-in-production')
        self.jwt_algorithm = 'HS256'
        self.jwt_expiration_hours = 24
    
    def signup_user(self, name: str, email: str, password: str) -> Dict[str, Any]:
        """Handle user signup"""
        try:
            # Validate input
            if not name or not email or not password:
                return {"success": False, "message": "All fields are required"}
            
            if len(password) < 6:
                return {"success": False, "message": "Password must be at least 6 characters"}
            
            # Create user
            result = self.user_manager.create_user(name, email, password)
            
            if result["success"]:
                return {
                    "success": True,
                    "message": "Account created successfully",
                    "access_token": result["access_token"],
                    "user_email": email
                }
            else:
                return result
                
        except Exception as e:
            return {"success": False, "message": f"Signup error: {str(e)}"}
    
    def login_user(self, email: str, password: str) -> Dict[str, Any]:
        """Handle user login"""
        try:
            # Validate input
            if not email or not password:
                return {"success": False, "message": "Email and password are required"}
            
            # Authenticate user
            result = self.user_manager.authenticate_user(email, password)
            
            if result["success"]:
                # Generate JWT token
                jwt_token = self.generate_jwt_token(email)
                
                return {
                    "success": True,
                    "message": "Login successful",
                    "user": result["user"],
                    "jwt_token": jwt_token
                }
            else:
                return result
                
        except Exception as e:
            return {"success": False, "message": f"Login error: {str(e)}"}
    
    def validate_access_token(self, email: str, access_token: str) -> Dict[str, Any]:
        """Validate user access token"""
        try:
            if not email or not access_token:
                return {"success": False, "message": "Email and access token are required"}
            
            if len(access_token) != 16:
                return {"success": False, "message": "Invalid access token format"}
            
            # Validate token
            result = self.user_manager.validate_access_token(email, access_token)
            
            return result
            
        except Exception as e:
            return {"success": False, "message": f"Token validation error: {str(e)}"}
    
    def generate_jwt_token(self, email: str) -> str:
        """Generate JWT token for session management"""
        try:
            payload = {
                'email': email,
                'exp': datetime.now(timezone.utc) + timedelta(hours=self.jwt_expiration_hours),
                'iat': datetime.now(timezone.utc)
            }
            
            token = jwt.encode(payload, self.jwt_secret, algorithm=self.jwt_algorithm)
            return token
            
        except Exception as e:
            print(f"Error generating JWT token: {e}")
            return ""
    
    def verify_jwt_token(self, token: str) -> Dict[str, Any]:
        """Verify JWT token"""
        try:
            payload = jwt.decode(token, self.jwt_secret, algorithms=[self.jwt_algorithm])
            return {"success": True, "email": payload["email"]}
            
        except jwt.ExpiredSignatureError:
            return {"success": False, "message": "Token has expired"}
        except jwt.InvalidTokenError:
            return {"success": False, "message": "Invalid token"}
        except Exception as e:
            return {"success": False, "message": f"Token verification error: {str(e)}"}
    
    def get_user_info(self, email: str) -> Optional[Dict[str, Any]]:
        """Get user information"""
        try:
            return self.user_manager.get_user_by_email(email)
        except Exception as e:
            print(f"Error getting user info: {e}")
            return None

# Global auth manager instance
auth_manager = AuthManager()

def get_auth_manager():
    """Get authentication manager instance"""
    return auth_manager