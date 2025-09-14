import asyncio
import logging
from datetime import datetime
from telethon import TelegramClient, events
from telethon.tl.types import User, Chat, Channel
from config import Config

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('telegram_forwarder.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class TelegramForwarder:
    def __init__(self):
        self.client = TelegramClient(
            Config.SESSION_NAME,
            Config.API_ID,
            Config.API_HASH
        )
        self.target_user_id = Config.TARGET_USER_ID
        self.group_chat_id = Config.GROUP_CHAT_ID
        self.personal_chat_id = Config.PERSONAL_CHAT_ID
        
    async def start(self):
        """Start the Telegram client and authenticate"""
        await self.client.start(phone=Config.PHONE_NUMBER)
        logger.info("Telegram client started successfully")
        
        # Verify we can access the group and user
        await self.verify_access()
        
        # Set up event handlers
        self.setup_handlers()
        
        logger.info(f"Monitoring user {self.target_user_id} in group {self.group_chat_id}")
        logger.info("Forwarding messages to personal chat...")
        
        # Keep the client running
        await self.client.run_until_disconnected()
    
    async def verify_access(self):
        """Verify that we can access the required chats and users"""
        try:
            # Check if we can access the group
            group_entity = await self.client.get_entity(self.group_chat_id)
            logger.info(f"Group access verified: {group_entity.title}")
            
            # Check if we can access the target user
            user_entity = await self.client.get_entity(self.target_user_id)
            logger.info(f"Target user verified: {user_entity.first_name} {user_entity.last_name or ''}")
            
            # Check if we can access our personal chat
            personal_entity = await self.client.get_entity(self.personal_chat_id)
            logger.info(f"Personal chat verified: {personal_entity.first_name} {personal_entity.last_name or ''}")
            
        except Exception as e:
            logger.error(f"Access verification failed: {e}")
            raise
    
    def setup_handlers(self):
        """Set up event handlers for new messages"""
        
        @self.client.on(events.NewMessage(chats=self.group_chat_id))
        async def handle_new_message(event):
            """Handle new messages in the monitored group"""
            try:
                # Check if the message is from our target user
                if event.sender_id == self.target_user_id:
                    await self.forward_message(event)
                    
            except Exception as e:
                logger.error(f"Error handling message: {e}")
    
    async def forward_message(self, event):
        """Forward a message from the group to personal chat"""
        try:
            message = event.message
            
            # Create a formatted message with context
            sender_name = await self.get_user_display_name(event.sender_id)
            group_name = await self.get_chat_display_name(self.group_chat_id)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Format the forwarded message
            header = f"📨 Forwarded from {group_name}\n👤 From: {sender_name}\n🕐 {timestamp}\n{'─' * 30}\n"
            
            # Forward the message
            if message.text:
                # Text message
                full_message = header + message.text
                await self.client.send_message(self.personal_chat_id, full_message)
                logger.info(f"Forwarded text message from {sender_name}")
                
            elif message.photo:
                # Photo message
                await self.client.send_message(self.personal_chat_id, header)
                await self.client.send_file(self.personal_chat_id, message.photo)
                logger.info(f"Forwarded photo from {sender_name}")
                
            elif message.document:
                # Document message
                await self.client.send_message(self.personal_chat_id, header)
                await self.client.send_file(self.personal_chat_id, message.document)
                logger.info(f"Forwarded document from {sender_name}")
                
            elif message.video:
                # Video message
                await self.client.send_message(self.personal_chat_id, header)
                await self.client.send_file(self.personal_chat_id, message.video)
                logger.info(f"Forwarded video from {sender_name}")
                
            elif message.voice:
                # Voice message
                await self.client.send_message(self.personal_chat_id, header)
                await self.client.send_file(self.personal_chat_id, message.voice)
                logger.info(f"Forwarded voice message from {sender_name}")
                
            elif message.sticker:
                # Sticker message
                await self.client.send_message(self.personal_chat_id, header)
                await self.client.send_file(self.personal_chat_id, message.sticker)
                logger.info(f"Forwarded sticker from {sender_name}")
                
            else:
                # Other media types
                await self.client.send_message(self.personal_chat_id, header + "📎 [Media message]")
                if hasattr(message, 'media') and message.media:
                    await self.client.send_file(self.personal_chat_id, message.media)
                logger.info(f"Forwarded media from {sender_name}")
                
        except Exception as e:
            logger.error(f"Error forwarding message: {e}")
    
    async def get_user_display_name(self, user_id):
        """Get display name for a user"""
        try:
            user = await self.client.get_entity(user_id)
            if isinstance(user, User):
                if user.username:
                    return f"@{user.username}"
                else:
                    return f"{user.first_name} {user.last_name or ''}".strip()
        except:
            return f"User {user_id}"
    
    async def get_chat_display_name(self, chat_id):
        """Get display name for a chat"""
        try:
            chat = await self.client.get_entity(chat_id)
            if isinstance(chat, (Chat, Channel)):
                return chat.title
        except:
            return f"Chat {chat_id}"

async def main():
    """Main function to run the forwarder"""
    try:
        # Validate configuration
        Config.validate()
        
        # Create and start the forwarder
        forwarder = TelegramForwarder()
        await forwarder.start()
        
    except KeyboardInterrupt:
        logger.info("Shutting down...")
    except Exception as e:
        logger.error(f"Fatal error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
