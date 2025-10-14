# AI Detection Platform

A professional web application for detecting AI-generated content across multiple modalities (text, images, videos) using state-of-the-art machine learning models.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- MongoDB Atlas account (free tier works)
- CUDA-compatible GPU (optional, for better performance)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-detection-platform
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env.local
   ```
   Edit `.env.local` with your actual values:
   - Get MongoDB connection string from [MongoDB Atlas](https://cloud.mongodb.com/)
   - Generate a secure JWT secret key
   - Optionally set up ngrok for public access

4. **Start the Flask backend**
   ```bash
   python llmdetection.py
   ```

5. **Start the Streamlit frontend** (in a new terminal)
   ```bash
   cd ai-detection-webapp
   streamlit run streamlit_app.py
   ```

6. **Access the application**
   - Frontend: http://localhost:8501
   - Backend API: http://localhost:5000

## 🏗️ Architecture

### Backend (Flask)
- **File**: `llmdetection.py`
- **Port**: 5000
- **Features**: AI model inference, REST API endpoints
- **Models**: 
  - Text: Desklib AI Text Detector
  - Images: EfficientNet-B0
  - Videos: FaceNet + EfficientNet-GRU

### Frontend (Streamlit)
- **File**: `ai-detection-webapp/streamlit_app.py`
- **Port**: 8501
- **Features**: Professional UI, user authentication, result visualization
- **Database**: MongoDB Atlas for user data and results

## 🔧 Configuration

### Environment Variables
| Variable | Description | Required |
|----------|-------------|----------|
| `MONGODB_URI` | MongoDB Atlas connection string | Yes |
| `DB_NAME` | Database name | Yes |
| `JWT_SECRET_KEY` | Secret key for JWT tokens | Yes |
| `NGROK_API_URL` | Ngrok URL for public access | No |
| `STREAMLIT_SERVER_PORT` | Streamlit server port | No |

### MongoDB Setup
1. Create a free account at [MongoDB Atlas](https://cloud.mongodb.com/)
2. Create a new cluster
3. Create a database user
4. Get the connection string
5. Replace the placeholder in `.env.local`

## 🧪 Testing

### Test Backend API
```bash
python test_text_only.py  # Test text detection only
python testllm.py         # Test all endpoints (requires sample video)
```

### Test GPU Availability
```bash
python test.py
```

## 📁 Project Structure

```
ai-detection-platform/
├── llmdetection.py              # Flask backend with AI models
├── requirements.txt             # Python dependencies
├── .env.example                # Environment variables template
├── README.md                   # This file
├── test_text_only.py           # Backend API tests
├── testllm.py                  # Comprehensive API tests
├── ai-detection-webapp/
│   ├── streamlit_app.py        # Main Streamlit application
│   ├── components/
│   │   ├── auth.py            # Authentication logic
│   │   └── database.py        # Database operations
│   └── .env.local             # Environment variables (create from .env.example)
└── .gitignore                  # Git ignore rules
```

## 🔒 Security Features

- JWT-based authentication
- Password hashing with bcrypt
- Environment variable configuration
- Input validation and sanitization
- Secure file upload handling

## 🎯 Features

### Text Detection
- AI vs Human text classification
- Confidence scoring
- Real-time analysis

### Image Detection
- AI-generated image detection
- Multiple model architectures
- Batch processing support

### Video Detection
- Face-based detection using FaceNet
- Content-based analysis with EfficientNet-GRU
- Frame-by-frame analysis

### User Management
- Secure user registration and login
- Personal analytics dashboard
- Detection history tracking

## 🚀 Deployment

### Local Development
Follow the Quick Start guide above.

### Production Deployment
1. Set up a production MongoDB cluster
2. Configure environment variables for production
3. Use a production WSGI server (e.g., Gunicorn) for Flask
4. Deploy Streamlit with proper security configurations
5. Set up reverse proxy (nginx) if needed

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Troubleshooting

### Common Issues

**MongoDB Connection Error**
- Verify your connection string in `.env.local`
- Check if your IP is whitelisted in MongoDB Atlas
- Ensure database user has proper permissions

**Model Loading Issues**
- Ensure you have sufficient RAM (8GB+ recommended)
- Check CUDA availability for GPU acceleration
- Verify all dependencies are installed correctly

**Port Already in Use**
- Change ports in configuration if 5000 or 8501 are occupied
- Kill existing processes using the ports

### Getting Help
- Check the logs for detailed error messages
- Ensure all environment variables are set correctly
- Verify MongoDB Atlas connection and permissions