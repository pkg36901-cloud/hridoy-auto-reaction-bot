
import os
import time
import random
import requests

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is not configured")

URL = f"https://api.telegram.org/bot{TOKEN}/"

EMOJIS = ["❤️", "🔥", "👍", "😍", "👏", "🎉"]

def api(method, data=None):
    r = requests.post(
        URL + method,
        json=data or {},
        timeout=40
    )
    r.raise_for_status()
    result = r.json()

    if not result.get("ok"):
        raise RuntimeError(result.get("description"))

    return result["result"]

def main():
    print("HRIDOY AUTO REACTION BOT STARTED")

    api("deleteWebhook")
    offset = None

    while True:
        try:
            updates = api("getUpdates", {
                "offset": offset,
                "timeout": 30,
                "allowed_updates": ["message", "channel_post"]
            })

            for update in updates:
                offset = update["update_id"] + 1

                msg = (
                    update.get("channel_post")
                    or update.get("message")
                )

                if not msg:
                    continue

                if msg.get("from", {}).get("is_bot"):
                    continue

                emoji = random.choice(EMOJIS)

                api("setMessageReaction", {
                    "chat_id": msg["chat"]["id"],
                    "message_id": msg["message_id"],
                    "reaction": [
                        {"type": "emoji", "emoji": emoji}
                    ]
                })

                print("Reaction:", emoji)

        except Exception as e:
            print("Error:", e)
            time.sleep(5)

if __name__ == "__main__":
    main()
