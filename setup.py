#!/usr/bin/env python3
"""
AI Detection Platform Setup Script
Helps developers set up the project quickly
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def setup_environment():
    """Set up environment file"""
    env_example = Path(".env.example")
    env_local = Path("ai-detection-webapp/.env.local")
    
    if not env_local.exists() and env_example.exists():
        print("🔄 Setting up environment file...")
        shutil.copy(env_example, env_local)
        print("✅ Created .env.local from template")
        print("⚠️  Please edit ai-detection-webapp/.env.local with your actual values")
        return True
    elif env_local.exists():
        print("✅ Environment file already exists")
        return True
    else:
        print("❌ .env.example not found")
        return False

def install_dependencies():
    """Install Python dependencies"""
    return run_command("pip install -r requirements.txt", "Installing Python dependencies")

def check_gpu():
    """Check GPU availability"""
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✅ CUDA GPU detected: {torch.cuda.get_device_name(0)}")
        else:
            print("⚠️  No CUDA GPU detected, using CPU (slower performance)")
        return True
    except ImportError:
        print("⚠️  PyTorch not installed yet, GPU check will be done after installation")
        return True

def main():
    """Main setup function"""
    print("🚀 AI Detection Platform Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Check GPU after installation
    check_gpu()
    
    # Set up environment
    if not setup_environment():
        print("❌ Failed to set up environment")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit ai-detection-webapp/.env.local with your MongoDB connection string")
    print("2. Start the Flask backend: python llmdetection.py")
    print("3. Start the Streamlit frontend: cd ai-detection-webapp && streamlit run streamlit_app.py")
    print("4. Access the app at http://localhost:8501")
    print("\n📚 For detailed instructions, see README.md")

if __name__ == "__main__":
    main()