from telethon.sync import TelegramClient
import os, json, time

print("🔑 Please enter your Telegram API credentials.")
api_id = int(input("Enter your API ID: ").strip())
api_hash = input("Enter your API Hash: ").strip()


target = input("Enter the username or link of the channel/group (e.g., https://t.me/example): ").strip()


output_folder = input("Enter the name of the output folder (default: tg_backup): ").strip() or "tg_backup"
os.makedirs(output_folder, exist_ok=True)

json_path = os.path.join(output_folder, "messages_only.json")


with TelegramClient("backup_session", api_id, api_hash) as client:
    messages_data = []
    count = 0

    print("\n🔄 Starting backup (messages only)...\n")


    for msg in client.iter_messages(target, reverse=True, limit=None):
        try:
            count += 1
            msg_dict = msg.to_dict()

            if msg.media:
                msg_dict["media_note"] = "Message contains media (not downloaded)"

            messages_data.append(msg_dict)

            if count % 100 == 0:
                with open(json_path, "w", encoding="utf-8") as f:
                    json.dump(messages_data, f, ensure_ascii=False, indent=2, default=str)
                print(f"💾 Saved {count} messages so far...")

            time.sleep(0.05)

        except Exception as e:
            print(f"⚠️ Error processing message {count}: {e}")

    # Final save
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(messages_data, f, ensure_ascii=False, indent=2, default=str)

    print(f"\n✅ Backup complete. {count} messages saved to {json_path}")
