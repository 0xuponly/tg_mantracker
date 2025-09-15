# Telegram Message Forwarder

This script monitors a specific Telegram user's messages in a group chat and forwards them to your personal inbox. It works without needing to add a bot to the group chat by using Telegram's client API.

## Features

- Monitors messages from a specific user in a group chat
- Forwards all message types (text, photos, videos, documents, voice messages, stickers)
- Adds context information (sender name, group name, timestamp)
- Works without bot permissions
- Real-time monitoring
- Comprehensive logging

## Prerequisites

1. **Python 3.7+** installed on your system
2. **Telegram API credentials** from [my.telegram.org](https://my.telegram.org/apps)
3. **Access to the group chat** you want to monitor
4. **The target user** must be accessible (either in your contacts or through username)

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Telegram API Credentials

1. Go to [my.telegram.org](https://my.telegram.org/apps)
2. Log in with your phone number
3. Create a new application
4. Note down your `API_ID` and `API_HASH`

### 3. Configure Environment Variables

1. Copy `env_template.txt` to `.env`:
   ```bash
   cp env_template.txt .env
   ```

2. Edit `.env` with your information:
   ```env
   API_ID=your_api_id_here
   API_HASH=your_api_hash_here
   PHONE_NUMBER=+1234567890
   TARGET_USER_ID=target_user_id_here
   GROUP_CHAT_ID=group_chat_id_here
   PERSONAL_CHAT_ID=your_user_id_here
   ```

### 4. Find Required IDs

Run the ID finder script to get the required IDs:

```bash
python find_ids.py
```

This will:
- List all your chats and their IDs
- List all your contacts and their IDs
- Allow you to search for users by username or phone number

**Important IDs to find:**
- `GROUP_CHAT_ID`: The ID of the group chat you want to monitor
- `TARGET_USER_ID`: The ID of the user whose messages you want to forward
- `PERSONAL_CHAT_ID`: Usually your own user ID (for forwarding messages to yourself)

### 5. Run the Forwarder

Once you have all the IDs configured:

```bash
python telegram_forwarder.py
```

The script will:
1. Authenticate with Telegram (you'll need to enter a verification code)
2. Verify access to all required chats and users
3. Start monitoring for new messages
4. Forward messages from the target user to your personal chat

## Usage

### Starting the Forwarder

```bash
python telegram_forwarder.py
```

### Stopping the Forwarder

Press `Ctrl+C` to stop the script gracefully.

### Logs

The script creates a log file `telegram_forwarder.log` with detailed information about:
- Authentication status
- Message forwarding events
- Errors and warnings

## Message Format

Forwarded messages include context information:

```
📨 Forwarded from Group Name
👤 From: @username or User Name
🕐 2024-01-15 14:30:25
──────────────────────────────
Original message content here...
```

## Supported Message Types

- ✅ Text messages
- ✅ Photos
- ✅ Videos
- ✅ Documents
- ✅ Voice messages
- ✅ Stickers
- ✅ Other media types

## Troubleshooting

### Common Issues

1. **"Missing required configuration" error**
   - Make sure all fields in `.env` are filled out correctly
   - Check that IDs are numeric (no quotes around numbers)

2. **"Access verification failed" error**
   - Ensure you have access to the group chat
   - Make sure the target user exists and is accessible
   - Verify all IDs are correct

3. **Authentication issues**
   - Delete the `telegram_session.session` file and try again
   - Make sure your phone number includes country code (+1234567890)

4. **"Could not find user" error**
   - Add the target user as a contact first
   - Or use their username (with @) to find their ID

### Getting Help

1. Check the log file `telegram_forwarder.log` for detailed error messages
2. Run `python find_ids.py` to verify your IDs are correct
3. Make sure you have the latest version of the dependencies

## Security Notes

- Your `.env` file contains sensitive information - don't share it
- The session file contains authentication data - keep it secure
- This script uses your personal Telegram account - use responsibly

## Legal Considerations

- Only monitor chats you have legitimate access to
- Respect privacy and local laws regarding message monitoring
- Consider informing users if you're monitoring their messages
- Use this tool responsibly and ethically

## File Structure

```
tg_mantracker/
├── telegram_forwarder.py    # Main forwarder script
├── find_ids.py              # Utility to find required IDs
├── config.py                # Configuration management
├── windows_launcher.py      # Windows-compatible launcher
├── requirements.txt         # Python dependencies
├── env.example              # Environment variables template
├── dist_windows/            # Windows distribution package
│   ├── START.bat           # Windows launcher
│   ├── START.ps1           # PowerShell launcher
│   └── [all source files]  # Complete application
├── telegram_forwarder.log   # Log file (created when running)
└── telegram_session.session # Session file (created when running)
```

## Features

- Monitors messages from a specific user in a group chat
- Forwards all message types (text, photos, videos, documents, voice messages, stickers)
- Adds context information (sender name, group name, timestamp)
- Works without bot permissions
- Real-time monitoring
- Comprehensive logging

## Prerequisites

1. **Python 3.7+** installed on your system
2. **Telegram API credentials** from [my.telegram.org](https://my.telegram.org/apps)
3. **Access to the group chat** you want to monitor
4. **The target user** must be accessible (either in your contacts or through username)

## Quick Start (Windows)

### Option 1: Use the Windows Package (Recommended)
1. **Download** the `dist_windows` folder
2. **Double-click `START.bat`** to run
3. **Follow the setup prompts** - the app will guide you through configuration

### Option 2: Manual Setup
1. **Install dependencies**: `pip install -r requirements.txt`
2. **Configure**: Copy `env.example` to `.env` and edit with your credentials
3. **Find IDs**: Run `python find_ids.py` to get required IDs
4. **Start**: Run `python telegram_forwarder.py`

## Setup Instructions

### 1. Get Telegram API Credentials

1. Go to [my.telegram.org](https://my.telegram.org/apps)
2. Log in with your phone number
3. Create a new application
4. Note down your `API_ID` and `API_HASH`

### 2. Configure Environment Variables

1. Copy `env.example` to `.env`:
   ```bash
   cp env.example .env
   ```

2. Edit `.env` with your information:
   ```env
   API_ID=your_api_id_here
   API_HASH=your_api_hash_here
   PHONE_NUMBER=+1234567890
   TARGET_USER_ID=target_user_id_here
   GROUP_CHAT_ID=group_chat_id_here
   PERSONAL_CHAT_ID=your_user_id_here
   ```

### 3. Find Required IDs

Run the ID finder script to get the required IDs:

```bash
python find_ids.py
```

This will:
- List all your chats and their IDs
- List all your contacts and their IDs
- Allow you to search for users by username or phone number

**Important IDs to find:**
- `GROUP_CHAT_ID`: The ID of the group chat you want to monitor
- `TARGET_USER_ID`: The ID of the user whose messages you want to forward
- `PERSONAL_CHAT_ID`: Usually your own user ID (for forwarding messages to yourself)

### 4. Run the Forwarder

Once you have all the IDs configured:

```bash
python telegram_forwarder.py
```

The script will:
1. Authenticate with Telegram (you'll need to enter a verification code)
2. Verify access to all required chats and users
3. Start monitoring for new messages
4. Forward messages from the target user to your personal chat

## Usage

### Starting the Forwarder

```bash
python telegram_forwarder.py
```

### Stopping the Forwarder

Press `Ctrl+C` to stop the script gracefully.

### Logs

The script creates a log file `telegram_forwarder.log` with detailed information about:
- Authentication status
- Message forwarding events
- Errors and warnings

## Message Format

Forwarded messages include context information:

```
📨 Forwarded from Group Name
👤 From: @username or User Name
🕐 2024-01-15 14:30:25
──────────────────────────────
Original message content here...
```

## Supported Message Types

- ✅ Text messages
- ✅ Photos
- ✅ Videos
- ✅ Documents
- ✅ Voice messages
- ✅ Stickers
- ✅ Other media types

## Troubleshooting

### Common Issues

1. **"Missing required configuration" error**
   - Make sure all fields in `.env` are filled out correctly
   - Check that IDs are numeric (no quotes around numbers)

2. **"Access verification failed" error**
   - Ensure you have access to the group chat
   - Make sure the target user exists and is accessible
   - Verify all IDs are correct

3. **Authentication issues**
   - Delete the `telegram_session.session` file and try again
   - Make sure your phone number includes country code (+1234567890)

4. **"Could not find user" error**
   - Add the target user as a contact first
   - Or use their username (with @) to find their ID

### Getting Help

1. Check the log file `telegram_forwarder.log` for detailed error messages
2. Run `python find_ids.py` to verify your IDs are correct
3. Make sure you have the latest version of the dependencies

## Security Notes

- Your `.env` file contains sensitive information - don't share it
- The session file contains authentication data - keep it secure
- This script uses your personal Telegram account - use responsibly

## Legal Considerations

- Only monitor chats you have legitimate access to
- Respect privacy and local laws regarding message monitoring
- Consider informing users if you're monitoring their messages
- Use this tool responsibly and ethically

## File Structure

```
tg_mantracker/
├── telegram_forwarder.py    # Main forwarder script
├── find_ids.py              # Utility to find required IDs
├── config.py                # Configuration management
├── windows_launcher.py      # Windows-compatible launcher
├── requirements.txt         # Python dependencies
├── env.example              # Environment variables template
├── dist_windows/            # Windows distribution package
│   ├── START.bat           # Windows launcher
│   ├── START.ps1           # PowerShell launcher
│   └── [all source files]  # Complete application
├── telegram_forwarder.log   # Log file (created when running)
└── telegram_session.session # Session file (created when running)
```

## Dependencies

- `telethon`: Telegram client library
- `python-dotenv`: Environment variable management
- `asyncio`: Asynchronous programming support
