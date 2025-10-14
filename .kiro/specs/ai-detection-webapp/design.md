# Design Document

## Overview

The AI Detection Web Application is a comprehensive platform that provides user authentication, access token management, and AI detection services for text, image, and video content. The system leverages the existing `llmdetection.py` API with ngrok tunneling and builds a React frontend with Streamlit deployment, MongoDB for data persistence, and analytics dashboard for user insights.

## Architecture

### System Architecture
```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   React Frontend │    │   Streamlit App  │    │  MongoDB Atlas  │
│   (UI Components)│◄──►│  (Backend API)   │◄──►│   (Database)    │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌──────────────────┐
                       │   Ngrok Tunnel   │
                       │  llmdetection.py │
                       │  (AI Models API) │
                       └──────────────────┘
```

### Technology Stack
- **Frontend**: React.js with modern UI components
- **Backend**: Streamlit (Python) for API and web serving
- **Database**: MongoDB Atlas for cloud storage
- **AI Models**: Existing `llmdetection.py` with FaceNet, EfficientNet, Desklib
- **API Exposure**: Ngrok tunneling for public access
- **Authentication**: JWT tokens + unique access codes
- **Deployment**: Streamlit Cloud

## Components and Interfaces

### 1. Frontend Components (React)

#### Authentication Components
```javascript
// SignupPage.jsx
- Email, Password, Name input fields
- Generate and display unique access token
- Copy-to-clipboard functionality
- Form validation and error handling

// LoginPage.jsx  
- Email/Name and Password fields
- Session management
- Redirect to dashboard on success

// AccessTokenModal.jsx
- Token input field before model access
- Validation against user's stored token
- Toast notifications for invalid tokens
```

#### Main Application Components
```javascript
// Dashboard.jsx
- Analytics pie chart (AI vs Human percentages)
- Recent detection history
- User statistics overview

// ModelRunner.jsx
- Model selection (Text, Image, Video)
- File upload interfaces
- Real-time results display
- Progress indicators

// LinksPage.jsx
- GitHub repository links
- Technology stack information
- Model usage code examples
- Copy-to-clipboard for code snippets
```

### 2. Backend API (Streamlit)

#### Authentication Endpoints
```python
# auth.py
POST /api/signup
- Input: {email, password, name}
- Output: {success, access_token, message}
- Generates unique 16-character access token

POST /api/login
- Input: {email, password}
- Output: {success, user_data, jwt_token}
- Creates session JWT token

POST /api/validate_token
- Input: {email, access_token}
- Output: {valid, message}
- Validates access token against user
```

#### Model Integration Endpoints
```python
# models.py
POST /api/detect_text
- Input: {access_token, text}
- Calls ngrok API: llmdetection.py/detect_text
- Stores result in MongoDB

POST /api/detect_image
- Input: {access_token, image_file}
- Calls ngrok API: llmdetection.py/detect_image
- Stores result in MongoDB

POST /api/detect_video
- Input: {access_token, video_file}
- Calls ngrok API: llmdetection.py/detect_video
- Stores result in MongoDB

GET /api/analytics/{user_email}
- Output: {ai_percentage, human_percentage, total_detections}
- Aggregates user's detection history
```

### 3. AI Models Integration

#### Existing Model API (`llmdetection.py`)
```python
# Current endpoints to be used:
POST /detect_text - Desklib AI text detector
POST /detect_image - FaceNet-based image detection  
POST /detect_video - EfficientNet + GRU video detection
POST /detect_face - FaceNet face-based video detection

# Ngrok Configuration:
- Auto-tunnel creation on startup
- Public URL exposure for web app access
- Error handling for tunnel failures
```

#### Model Response Processing
```python
# Response standardization for all models:
{
    "model_type": "text|image|video|face",
    "result": "AI-generated|Human-made", 
    "confidence": 0.0-1.0,
    "timestamp": "ISO datetime",
    "user_email": "user@example.com"
}
```

## Data Models

### MongoDB Collections

#### Users Collection
```javascript
{
  _id: ObjectId,
  email: String (unique, indexed),
  name: String,
  password_hash: String, // bcrypt hashed
  access_token: String (unique, 16 chars),
  created_at: Date,
  last_login: Date,
  is_active: Boolean
}
```

#### Detection Results Collection
```javascript
{
  _id: ObjectId,
  user_email: String (indexed),
  model_type: String, // "text", "image", "video", "face"
  input_type: String, // "text", "file"
  result: String, // "AI-generated", "Human-made"
  confidence: Number, // 0.0 to 1.0
  raw_response: Object, // Full API response
  timestamp: Date,
  file_size: Number, // For image/video uploads
  processing_time: Number // API response time
}
```

#### Sessions Collection (Optional)
```javascript
{
  _id: ObjectId,
  user_email: String,
  jwt_token: String,
  expires_at: Date,
  created_at: Date,
  last_accessed: Date
}
```

## Error Handling

### Frontend Error Management
```javascript
// Error boundaries for React components
// Toast notifications for user feedback
// Loading states and progress indicators
// Network error retry mechanisms
// File upload validation and size limits
```

### Backend Error Handling
```python
# API error responses standardization
{
    "success": false,
    "error_code": "INVALID_TOKEN|FILE_TOO_LARGE|MODEL_ERROR",
    "message": "User-friendly error message",
    "details": "Technical error details for debugging"
}

# Ngrok connection error handling
# MongoDB connection retry logic
# Model API timeout handling
# File processing error management
```

### Security Considerations
```python
# Password hashing with bcrypt
# JWT token expiration (24 hours)
# Access token uniqueness validation
# File upload security scanning
# Rate limiting for API calls
# CORS configuration for frontend
# Input sanitization and validation
```

## Testing Strategy

### Unit Testing
```python
# Backend API endpoints testing
# Database operations testing
# Authentication logic testing
# Model integration testing
# Error handling validation
```

### Integration Testing
```javascript
// Frontend-backend API integration
// File upload and processing flow
// Authentication flow end-to-end
// Model detection workflow testing
// Analytics data accuracy testing
```

### Performance Testing
```python
# Model API response time monitoring
# Database query optimization
# File upload performance testing
# Concurrent user handling
# Memory usage optimization for large files
```

## Deployment Configuration

### Streamlit Deployment
```python
# streamlit_app.py - Main application entry point
# requirements.txt - All Python dependencies
# .streamlit/config.toml - Streamlit configuration
# secrets.toml - MongoDB and API keys (encrypted)
```

### Environment Variables
```bash
MONGODB_URI=mongodb+srv://...
JWT_SECRET_KEY=your-secret-key
NGROK_API_URL=https://your-ngrok-url.ngrok.io
STREAMLIT_SERVER_PORT=8501
UPLOAD_MAX_SIZE=50MB
```

### File Structure
```
ai-detection-webapp/
├── streamlit_app.py          # Main Streamlit application
├── components/
│   ├── auth.py              # Authentication logic
│   ├── models.py            # Model integration
│   ├── database.py          # MongoDB operations
│   └── utils.py             # Helper functions
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/          # Page components
│   │   ├── utils/          # Frontend utilities
│   │   └── App.js          # Main React app
│   └── public/             # Static assets
├── existing_models/
│   ├── llmdetection.py     # Existing AI models API
│   └── testllm.py          # Testing utilities
└── requirements.txt        # Python dependencies
```

This design leverages your existing AI detection models while building a comprehensive web application around them with proper authentication, analytics, and user management.