# telegram-backup-bot
This is a simple Python bot that uses the Telethon library to back up messages from any Telegram group or channel into a local JSON file.  It saves all messages (text + metadata).  It skips downloading media files (but marks which messages contain media).  It works with any Telegram account.


just provide your API ID, API Hash, and the target group/channel. Output is stored in a folder (default: tg_backup). This tool is useful if you want to archive Telegram chats for research, analysis, or personal backup.
