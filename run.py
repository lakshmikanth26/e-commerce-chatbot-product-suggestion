#!/usr/bin/env python3
"""
Quick start script for the Shopping Assistant Chatbot
"""

import subprocess
import sys
import os

def check_requirements():
    """Check if requirements are installed"""
    try:
        import streamlit
        import requests
        import bs4
        import fake_useragent
        return True
    except ImportError:
        return False

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install requirements")
        return False

def main():
    """Main function to start the chatbot"""
    print("🛒 Shopping Assistant Chatbot")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("app.py"):
        print("❌ Error: Please run this script from the project root directory")
        sys.exit(1)
    
    # Check requirements
    if not check_requirements():
        print("📦 Installing missing requirements...")
        if not install_requirements():
            sys.exit(1)
    
    print("🚀 Starting the Shopping Assistant Chatbot...")
    print("📱 The app will open in your default browser")
    print("🔗 URL: http://localhost:8501")
    print("\nPress Ctrl+C to stop the application")
    print("-" * 50)
    
    try:
        # Start Streamlit app
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n👋 Thanks for using Shopping Assistant Chatbot!")
    except Exception as e:
        print(f"❌ Error starting application: {e}")

if __name__ == "__main__":
    main()
