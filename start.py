#!/usr/bin/env python3
"""
Quick start script for Telegram Message Forwarder
"""

import os
import sys
import subprocess

def check_requirements():
    """Check if required packages are installed"""
    try:
        import telethon
        import dotenv
        return True
    except ImportError:
        return False

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def check_env_file():
    """Check if .env file exists"""
    return os.path.exists(".env")

def create_env_file():
    """Create .env file from template"""
    if os.path.exists("env_template.txt"):
        with open("env_template.txt", "r") as template:
            content = template.read()
        
        with open(".env", "w") as env_file:
            env_file.write(content)
        
        print("Created .env file from template.")
        print("Please edit .env file with your Telegram API credentials and IDs.")
        return True
    else:
        print("Error: env_template.txt not found!")
        return False

def main():
    """Main function"""
    print("🚀 Telegram Message Forwarder Setup")
    print("=" * 40)
    
    # Check if requirements are installed
    if not check_requirements():
        print("❌ Required packages not found.")
        install_choice = input("Install requirements now? (y/n): ").lower()
        if install_choice == 'y':
            install_requirements()
        else:
            print("Please install requirements manually: pip install -r requirements.txt")
            return
    
    # Check if .env file exists
    if not check_env_file():
        print("❌ .env file not found.")
        create_choice = input("Create .env file from template? (y/n): ").lower()
        if create_choice == 'y':
            if create_env_file():
                print("\n📝 Next steps:")
                print("1. Edit .env file with your Telegram API credentials")
                print("2. Run: python find_ids.py (to find required IDs)")
                print("3. Run: python telegram_forwarder.py (to start forwarding)")
            else:
                return
        else:
            print("Please create .env file manually.")
            return
    
    # Ask what to do
    print("\n✅ Setup complete!")
    print("\nWhat would you like to do?")
    print("1. Find required IDs (python find_ids.py)")
    print("2. Start message forwarding (python telegram_forwarder.py)")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        print("\n🔍 Starting ID finder...")
        subprocess.run([sys.executable, "find_ids.py"])
    elif choice == "2":
        print("\n📨 Starting message forwarder...")
        subprocess.run([sys.executable, "telegram_forwarder.py"])
    elif choice == "3":
        print("👋 Goodbye!")
    else:
        print("Invalid choice. Please run the script again.")

if __name__ == "__main__":
    main()
