# Easy Money Double Return Telegram Bot

A Python Telegram bot that provides website, help, and about information with inline buttons.

## Requirements

- Python 3.9 or newer
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- `welcome.png` and `intro.mp4` in the project directory

## Setup

1. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

2. Set the bot token in PowerShell:

   ```powershell
   $env:BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
   ```

3. Run the bot:

   ```powershell
   python bot.py
   ```

## Security

The original bot token should be revoked and replaced because it was previously committed or shared. Create a new token with BotFather and set it only through the `BOT_TOKEN` environment variable.

## Media Files

The bot uses:

- `welcome.png` for the `/start` welcome image
- `intro.mp4` for the proof video

## Available Commands

- `/start` - Welcome message and buttons
- `/help` - Help information
- `/about` - About information
