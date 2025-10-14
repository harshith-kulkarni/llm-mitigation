#!/usr/bin/env python3
"""
AI Detection Platform Start Script
Starts both Flask backend and Streamlit frontend
"""

import os
import sys
import subprocess
import threading
import time
import signal
from pathlib import Path

# Global process references
flask_process = None
streamlit_process = None

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully"""
    print("\n🛑 Shutting down servers...")
    
    if flask_process:
        flask_process.terminate()
        print("✅ Flask backend stopped")
    
    if streamlit_process:
        streamlit_process.terminate()
        print("✅ Streamlit frontend stopped")
    
    sys.exit(0)

def start_flask():
    """Start Flask backend"""
    global flask_process
    print("🔄 Starting Flask backend...")
    try:
        flask_process = subprocess.Popen([sys.executable, "llmdetection.py"])
        print("✅ Flask backend started on http://localhost:5000")
        return True
    except Exception as e:
        print(f"❌ Failed to start Flask backend: {e}")
        return False

def start_streamlit():
    """Start Streamlit frontend"""
    global streamlit_process
    print("🔄 Starting Streamlit frontend...")
    try:
        os.chdir("ai-detection-webapp")
        streamlit_process = subprocess.Popen([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port", "8501",
            "--server.address", "localhost"
        ])
        print("✅ Streamlit frontend started on http://localhost:8501")
        return True
    except Exception as e:
        print(f"❌ Failed to start Streamlit frontend: {e}")
        return False

def check_environment():
    """Check if environment is set up"""
    env_file = Path("ai-detection-webapp/.env.local")
    if not env_file.exists():
        print("❌ Environment file not found!")
        print("Please run: python setup.py")
        return False
    
    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print("❌ Requirements file not found!")
        return False
    
    return True

def main():
    """Main function"""
    print("🚀 AI Detection Platform Launcher")
    print("=" * 50)
    
    # Check environment
    if not check_environment():
        sys.exit(1)
    
    # Set up signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    
    # Start Flask backend
    if not start_flask():
        sys.exit(1)
    
    # Wait a moment for Flask to start
    time.sleep(3)
    
    # Start Streamlit frontend
    if not start_streamlit():
        if flask_process:
            flask_process.terminate()
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("🎉 Both servers are running!")
    print("📱 Frontend: http://localhost:8501")
    print("🔧 Backend API: http://localhost:5000")
    print("Press Ctrl+C to stop both servers")
    print("=" * 50)
    
    # Keep the script running
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        signal_handler(signal.SIGINT, None)

if __name__ == "__main__":
    main()