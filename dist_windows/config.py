import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Telegram API credentials
    API_ID = int(os.getenv('API_ID', 0))
    API_HASH = os.getenv('API_HASH', '')
    
    # Phone number for authentication
    PHONE_NUMBER = os.getenv('PHONE_NUMBER', '')
    
    # Target user ID to monitor
    TARGET_USER_ID = int(os.getenv('TARGET_USER_ID', 0)) if os.getenv('TARGET_USER_ID', '').isdigit() else 0
    
    # Group chat ID to monitor
    GROUP_CHAT_ID = int(os.getenv('GROUP_CHAT_ID', 0)) if os.getenv('GROUP_CHAT_ID', '').lstrip('-').isdigit() else 0
    
    # Personal chat ID for forwarding
    PERSONAL_CHAT_ID = int(os.getenv('PERSONAL_CHAT_ID', 0)) if os.getenv('PERSONAL_CHAT_ID', '').isdigit() else 0
    
    # Session file for storing authentication
    SESSION_NAME = 'telegram_session'
    
    @classmethod
    def validate(cls):
        """Validate that all required configuration is present"""
        required_fields = [
            ('API_ID', cls.API_ID),
            ('API_HASH', cls.API_HASH),
            ('PHONE_NUMBER', cls.PHONE_NUMBER),
            ('TARGET_USER_ID', cls.TARGET_USER_ID),
            ('GROUP_CHAT_ID', cls.GROUP_CHAT_ID),
            ('PERSONAL_CHAT_ID', cls.PERSONAL_CHAT_ID)
        ]
        
        missing_fields = []
        for field_name, field_value in required_fields:
            if not field_value:
                missing_fields.append(field_name)
        
        if missing_fields:
            raise ValueError(f"Missing required configuration: {', '.join(missing_fields)}")
        
        return True
