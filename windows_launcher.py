#!/usr/bin/env python3
"""
Windows-Compatible Telegram Message Forwarder
This version works on Windows machines with Python installed
"""

import os
import sys
import subprocess
import venv
import shutil
from pathlib import Path

class WindowsTelegramForwarder:
    def __init__(self):
        self.app_dir = Path(__file__).parent
        self.venv_dir = self.app_dir / "venv"
        self.data_dir = self.app_dir / "data"
        
    def setup_environment(self):
        """Set up the Windows environment for the application"""
        print("🚀 Telegram Message Forwarder - Windows Setup")
        print("=" * 50)
        
        # Create data directory
        self.data_dir.mkdir(exist_ok=True)
        
        # Create virtual environment if it doesn't exist
        if not self.venv_dir.exists():
            print("📦 Creating virtual environment...")
            venv.create(self.venv_dir, with_pip=True)
            print("   ✓ Virtual environment created")
        
        # Get the correct Python and pip paths
        if sys.platform == "win32":
            python_path = self.venv_dir / "Scripts" / "python.exe"
            pip_path = self.venv_dir / "Scripts" / "pip.exe"
        else:
            python_path = self.venv_dir / "bin" / "python"
            pip_path = self.venv_dir / "bin" / "pip"
        
        # Install requirements
        requirements_file = self.app_dir / "requirements.txt"
        if requirements_file.exists():
            print("📥 Installing requirements...")
            try:
                subprocess.run([str(pip_path), "install", "-r", str(requirements_file)], 
                            check=True, capture_output=True)
                print("   ✓ Requirements installed")
            except subprocess.CalledProcessError as e:
                print(f"   ❌ Failed to install requirements: {e}")
                return False
        
        return str(python_path)
    
    def check_configuration(self):
        """Check if configuration is complete"""
        env_file = self.app_dir / ".env"
        
        if not env_file.exists():
            print("❌ Configuration file (.env) not found!")
            print("\n📝 Setup Instructions:")
            print("1. Copy 'env.example' to '.env'")
            print("2. Edit '.env' with your Telegram API credentials")
            print("3. Run this script again")
            return False
        
        # Load and validate configuration
        try:
            from dotenv import load_dotenv
            load_dotenv(env_file)
            
            required_vars = ['API_ID', 'API_HASH', 'PHONE_NUMBER', 
                           'TARGET_USER_ID', 'GROUP_CHAT_ID', 'PERSONAL_CHAT_ID']
            
            missing_vars = []
            for var in required_vars:
                if not os.getenv(var):
                    missing_vars.append(var)
            
            if missing_vars:
                print(f"❌ Missing configuration: {', '.join(missing_vars)}")
                print("Please edit your .env file with the required values.")
                return False
            
            print("✅ Configuration looks good!")
            return True
            
        except ImportError:
            print("❌ python-dotenv not installed. Run setup first.")
            return False
    
    def run_id_finder(self, python_path):
        """Run the ID finder tool"""
        print("\n🔍 Running ID Finder...")
        find_ids_script = self.app_dir / "find_ids.py"
        
        if find_ids_script.exists():
            try:
                subprocess.run([python_path, str(find_ids_script)], check=True)
                print("✅ ID Finder completed")
            except subprocess.CalledProcessError as e:
                print(f"❌ ID Finder failed: {e}")
        else:
            print("❌ find_ids.py not found")
    
    def run_forwarder(self, python_path):
        """Run the main forwarder"""
        print("\n📨 Starting Telegram Message Forwarder...")
        forwarder_script = self.app_dir / "telegram_forwarder.py"
        
        if forwarder_script.exists():
            try:
                subprocess.run([python_path, str(forwarder_script)], check=True)
            except KeyboardInterrupt:
                print("\n👋 Forwarder stopped by user")
            except subprocess.CalledProcessError as e:
                print(f"❌ Forwarder failed: {e}")
        else:
            print("❌ telegram_forwarder.py not found")
    
    def create_launcher_scripts(self):
        """Create launcher scripts for Windows"""
        print("📝 Creating Windows launcher scripts...")
        
        # Windows batch file
        launcher_bat = self.app_dir / "run.bat"
        with open(launcher_bat, 'w') as f:
            f.write(f'''@echo off
cd /d "{self.app_dir}"
python windows_launcher.py
pause
''')
        print(f"   ✓ Created {launcher_bat}")
        
        # PowerShell script
        launcher_ps1 = self.app_dir / "run.ps1"
        with open(launcher_ps1, 'w') as f:
            f.write(f'''# PowerShell launcher for Telegram Message Forwarder
Set-Location "{self.app_dir}"
python windows_launcher.py
Read-Host "Press Enter to continue"
''')
        print(f"   ✓ Created {launcher_ps1}")
    
    def main(self):
        """Main function"""
        print("🎯 Windows-Compatible Telegram Message Forwarder")
        print("=" * 50)
        
        # Setup environment
        python_path = self.setup_environment()
        if not python_path:
            return 1
        
        # Check configuration
        if not self.check_configuration():
            return 1
        
        # Create launcher scripts
        self.create_launcher_scripts()
        
        # Menu
        while True:
            print("\n📋 What would you like to do?")
            print("1. 🔍 Find required IDs")
            print("2. 📨 Start message forwarding")
            print("3. ⚙️  Setup configuration")
            print("4. 📝 View logs")
            print("5. 🚪 Exit")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == "1":
                self.run_id_finder(python_path)
            elif choice == "2":
                self.run_forwarder(python_path)
            elif choice == "3":
                print("\n📝 Configuration file location:")
                print(f"   {self.app_dir / '.env'}")
                print("\nRequired variables:")
                print("   API_ID - Your Telegram API ID")
                print("   API_HASH - Your Telegram API Hash")
                print("   PHONE_NUMBER - Your phone number")
                print("   TARGET_USER_ID - ID of user to monitor")
                print("   GROUP_CHAT_ID - ID of group to monitor")
                print("   PERSONAL_CHAT_ID - ID of chat to forward to")
            elif choice == "4":
                log_file = self.app_dir / "telegram_forwarder.log"
                if log_file.exists():
                    print(f"\n📄 Log file: {log_file}")
                    print("Last 20 lines:")
                    try:
                        with open(log_file, 'r') as f:
                            lines = f.readlines()
                            for line in lines[-20:]:
                                print(f"   {line.strip()}")
                    except Exception as e:
                        print(f"   Error reading log: {e}")
                else:
                    print("   No log file found")
            elif choice == "5":
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please try again.")
        
        return 0

if __name__ == "__main__":
    app = WindowsTelegramForwarder()
    sys.exit(app.main())