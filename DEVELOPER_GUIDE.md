# Developer Quick Start Guide

## 🚀 One-Command Setup

```bash
# Clone and setup everything
git clone <repository-url>
cd ai-detection-platform
python setup.py
```

## 🏃‍♂️ One-Command Start

```bash
# Start both backend and frontend
python start.py
```

## 📁 Clean Project Structure

```
ai-detection-platform/
├── 📄 README.md                    # Comprehensive documentation
├── 📄 requirements.txt             # All Python dependencies
├── 📄 .env.example                 # Environment variables template
├── 📄 setup.py                     # Automated setup script
├── 📄 start.py                     # Start both servers script
├── 🐍 llmdetection.py              # Flask backend (AI models)
├── 🧪 test_text_only.py            # Quick API test
├── 🧪 testllm.py                   # Full API test suite
└── 📁 ai-detection-webapp/
    ├── 🐍 streamlit_app.py         # Main Streamlit app
    ├── 📄 .env.local                # Your environment variables
    └── 📁 components/
        ├── 🐍 auth.py               # Authentication logic
        └── 🐍 database.py           # Database operations
```

## ⚡ Quick Commands

| Command | Description |
|---------|-------------|
| `python setup.py` | Install dependencies & setup environment |
| `python start.py` | Start both backend and frontend |
| `python llmdetection.py` | Start only Flask backend |
| `streamlit run ai-detection-webapp/streamlit_app.py` | Start only frontend |
| `python test_text_only.py` | Test text detection API |
| `python testllm.py` | Test all APIs |

## 🔧 Environment Setup

1. **Copy environment template:**
   ```bash
   cp .env.example ai-detection-webapp/.env.local
   ```

2. **Edit `.env.local` with your values:**
   - MongoDB Atlas connection string
   - JWT secret key
   - Optional: Ngrok URL for public access

## 🗄️ MongoDB Atlas Setup (Free)

1. Go to [MongoDB Atlas](https://cloud.mongodb.com/)
2. Create free account
3. Create new cluster (free tier)
4. Create database user
5. Get connection string
6. Paste in `.env.local`

## 🎯 Access Points

- **Frontend UI:** http://localhost:8501
- **Backend API:** http://localhost:5000
- **API Docs:** http://localhost:5000 (shows available endpoints)

## 🧪 Testing

```bash
# Test text detection (no video file needed)
python test_text_only.py

# Test all endpoints (requires sample video)
python testllm.py

# Check GPU availability
python -c "import torch; print(f'CUDA: {torch.cuda.is_available()}')"
```

## 🔒 Security Features

- ✅ JWT authentication
- ✅ Password hashing (bcrypt)
- ✅ Environment variables
- ✅ Input validation
- ✅ Secure file uploads

## 🚨 Troubleshooting

**Port already in use:**
```bash
# Kill processes on ports 5000 and 8501
netstat -ano | findstr :5000
netstat -ano | findstr :8501
taskkill /PID <PID> /F
```

**MongoDB connection error:**
- Check connection string in `.env.local`
- Verify IP whitelist in MongoDB Atlas
- Ensure database user has read/write permissions

**Module not found:**
```bash
pip install -r requirements.txt
```

## 📦 Dependencies

All dependencies are in `requirements.txt`:
- **Web:** Streamlit, Flask
- **AI/ML:** PyTorch, Transformers, FaceNet
- **Database:** PyMongo
- **Auth:** JWT, bcrypt
- **Utils:** OpenCV, Pillow, Plotly

## 🎨 UI Features

- Professional design with Inter font
- Clean sidebar navigation
- Real-time AI detection
- User authentication
- Analytics dashboard
- Detection history

## 🤝 Contributing

1. Fork repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## 📞 Support

- Check logs for detailed errors
- Ensure all environment variables are set
- Verify MongoDB connection
- Test with sample data first