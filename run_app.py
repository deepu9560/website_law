#!/usr/bin/env python3
"""
Launcher script for Indian Legal Assistant AI
This script handles setup and launches the Streamlit application
"""

import subprocess
import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required.")
        print(f"   Current version: {sys.version}")
        return False
    return True

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        return False

def check_streamlit():
    """Check if Streamlit is available"""
    try:
        import streamlit
        return True
    except ImportError:
        return False

def run_tests():
    """Run basic tests to ensure everything works"""
    print("🧪 Running basic checks...")
    try:
        # Check if main modules can be imported
        import legal_assistant
        import legal_database
        import config
        print("✅ Core modules loaded successfully!")
        return True
    except ImportError as e:
        print(f"⚠️ Module import issue: {e}")
        return True  # Continue anyway
    except Exception as e:
        print(f"❌ Check failed: {e}")
        return False

def launch_app():
    """Launch the Streamlit application"""
    print("🚀 Launching Indian Legal Assistant AI...")
    print("📱 The app will open in your default browser.")
    print("🔗 If it doesn't open automatically, go to: http://localhost:8501")
    print("\n" + "="*60)
    print("⚖️ INDIAN LEGAL ASSISTANT AI")
    print("="*60)
    print("💡 Tips:")
    print("   • Describe your legal issue in detail")
    print("   • Be specific about dates, amounts, and parties involved")
    print("   • Always consult a real lawyer for final advice")
    print("="*60)
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "main.py"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user.")
    except Exception as e:
        print(f"\n❌ Failed to launch app: {e}")
        print("💡 Try running manually: streamlit run main.py")

def main():
    """Main launcher function"""
    print("🏛️ Indian Legal Assistant AI - Launcher")
    print("="*50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check if we're in the right directory
    if not Path("main.py").exists():
        print("❌ main.py not found. Please run this script from the project directory.")
        sys.exit(1)
    
    # Install requirements if needed
    if not check_streamlit():
        print("📦 Streamlit not found. Installing requirements...")
        if not install_requirements():
            sys.exit(1)
    
    # Run tests
    print("\n🧪 Running system tests...")
    if not run_tests():
        response = input("Tests failed. Continue anyway? (y/N): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    # Launch the app
    print("\n🚀 Starting the application...")
    launch_app()

if __name__ == "__main__":
    main()
