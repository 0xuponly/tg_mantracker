import asyncio
import logging
from telethon import TelegramClient
from config import Config

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TelegramIDFinder:
    def __init__(self):
        self.client = TelegramClient(
            Config.SESSION_NAME,
            Config.API_ID,
            Config.API_HASH
        )
    
    async def start(self):
        """Start the client and find IDs"""
        await self.client.start(phone=Config.PHONE_NUMBER)
        logger.info("Telegram client started successfully")
        
        await self.list_dialogs()
        await self.find_user_id()
        
    async def list_dialogs(self):
        """List all dialogs (chats) to help find group chat ID"""
        logger.info("\n" + "="*50)
        logger.info("AVAILABLE DIALOGS (CHATS)")
        logger.info("="*50)
        
        dialogs = await self.client.get_dialogs()
        
        for i, dialog in enumerate(dialogs, 1):
            chat = dialog.entity
            chat_id = chat.id
            
            if hasattr(chat, 'title'):
                # Group or channel
                chat_type = "Group" if hasattr(chat, 'megagroup') and chat.megagroup else "Channel"
                logger.info(f"{i:3d}. [{chat_type:7}] ID: {chat_id:15} | Title: {chat.title}")
            else:
                # Private chat
                name = f"{chat.first_name} {chat.last_name or ''}".strip()
                username = f"@{chat.username}" if chat.username else ""
                logger.info(f"{i:3d}. [Private] ID: {chat_id:15} | Name: {name} {username}")
        
        logger.info("\nNote: Use the ID numbers above for GROUP_CHAT_ID in your .env file")
    
    async def find_user_id(self):
        """Find user ID by username or phone number"""
        logger.info("\n" + "="*50)
        logger.info("USER ID FINDER")
        logger.info("="*50)
        
        # Get all contacts
        try:
            contacts = await self.client.get_contacts()
            
            logger.info("Your contacts:")
            for contact in contacts:
                if contact.username:
                    logger.info(f"Username: @{contact.username} | ID: {contact.id} | Name: {contact.first_name} {contact.last_name or ''}")
                else:
                    logger.info(f"ID: {contact.id} | Name: {contact.first_name} {contact.last_name or ''}")
        except Exception as e:
            logger.info("Could not retrieve contacts (this is normal for some accounts)")
            logger.info("You can still search for users by username or phone number below")
        
        logger.info("\nNote: Use the ID numbers above for TARGET_USER_ID in your .env file")
        logger.info("If the user is not in your contacts, you can:")
        logger.info("1. Add them as a contact first")
        logger.info("2. Or use their username/phone number to get their ID")
    
    async def get_user_by_username(self, username):
        """Get user ID by username"""
        try:
            user = await self.client.get_entity(username)
            logger.info(f"Username: @{username} | ID: {user.id} | Name: {user.first_name} {user.last_name or ''}")
            return user.id
        except Exception as e:
            logger.error(f"Could not find user @{username}: {e}")
            return None
    
    async def get_user_by_phone(self, phone_number):
        """Get user ID by phone number"""
        try:
            user = await self.client.get_entity(phone_number)
            logger.info(f"Phone: {phone_number} | ID: {user.id} | Name: {user.first_name} {user.last_name or ''}")
            return user.id
        except Exception as e:
            logger.error(f"Could not find user {phone_number}: {e}")
            return None

async def main():
    """Main function"""
    try:
        # Validate basic configuration
        if not Config.API_ID or not Config.API_HASH or not Config.PHONE_NUMBER:
            logger.error("Please set API_ID, API_HASH, and PHONE_NUMBER in your .env file first")
            return
        
        finder = TelegramIDFinder()
        await finder.start()
        
        # Interactive mode for finding specific users
        logger.info("\n" + "="*50)
        logger.info("INTERACTIVE USER FINDER")
        logger.info("="*50)
        
        while True:
            try:
                query = input("\nEnter username (with @) or phone number to find user ID (or 'quit' to exit): ").strip()
                
                if query.lower() == 'quit':
                    break
                
                if query.startswith('@'):
                    await finder.get_user_by_username(query)
                elif query.isdigit() or query.startswith('+'):
                    await finder.get_user_by_phone(query)
                else:
                    logger.error("Please enter a valid username (starting with @) or phone number")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                logger.error(f"Error: {e}")
        
    except KeyboardInterrupt:
        logger.info("Exiting...")
    except Exception as e:
        logger.error(f"Fatal error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
