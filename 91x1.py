import random
import string
import time
import requests

# --- CONFIGURATION ---
# Your Discord User Token (NOT a bot token)
# How to get it: Log into Discord in a web browser, press F12 -> Network -> look for an API request -> find "Authorization" in headers.
DISCORD_TOKEN = "MTM3MDU1NDgzOTA1NDE1NTc4Nw.GXwnNO.Dc6wEPnS2tztjDh1OTyntmZDROdkfOkSvTf7lY"

# Your Discord Webhook URL
WEBHOOK_URL = "https://discord.com/api/webhooks/1524090202530775142/8kc-cL7BjRsTeUt3t37KBVlANZofCiwQ4JNvKdGR9qoUxlGLa_TcW1Bpe4m1OD4X_GsL"

# Settings
USERNAME_LENGTH = 4  # Length of random usernames to generate
DELAY = 3.0          # Delay in seconds between checks to avoid ban/rate limit
# ---------------------

DECORATION = """
░█████╗░░█████╗░░█████╗░
██╔══██╗██╔══██╗██╔══██╗
╚██████║╚██████║╚██████║
░╚═══██║░╚═══██║░╚═══██║
░█████╔╝░█████╔╝░█████╔╝
░╚════╝░░╚════╝░░╚════╝░
"""

def generate_username(length):
    """Generates a random lowercase username using letters, numbers, or underscores."""
    allowed_chars = string.ascii_lowercase + string.digits + "_"
    return "".join(random.choice(allowed_chars) for _ in range(length))

def check_username(username):
    """Queries Discord's API to see if a username is available."""
    url = "https://discord.com/api/v9/users/@me/pomelo-attempt"
    headers = {
        "Authorization": DISCORD_TOKEN,
        "Content-Type": "application/json"
    }
    payload = {"username": username}

    try:
        response = requests.post(url, json=payload, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            # Discord returns taken: True if someone has it, taken: False if available
            if data.get("taken") is False:
                return "AVAILABLE"
            else:
                return "TAKEN"
        elif response.status_code == 429:
            print("⚠️ [Rate Limited] Sleeping for 15 seconds...")
            time.sleep(15)
            return "RETRY"
        elif response.status_code == 401:
            print("❌ [Error] Invalid Discord Token provided.")
            return "STOP"
        else:
            return "TAKEN"
    except Exception as e:
        print(f"❌ Network Error: {e}")
        return "ERROR"

def send_to_webhook(username):
    """Sends a clean rich embed notification to your webhook if found."""
    payload = {
        "embeds": [
            {
                "title": "🎉 Username Available!",
                "description": f"The username **`{username}`** is free!",
                "color": 3066993,  # Green color code
                "fields": [
                    {"name": "Username", "value": f"`{username}`", "inline": True},
                    {"name": "Length", "value": f"{len(username)} chars", "inline": True}
                ],
                "footer": {
                    "text": "Discord Pomelo Checker"
                }
            }
        ]
    }
    try:
        requests.post(WEBHOOK_URL, json=payload)
    except Exception as e:
        print(f"Failed sending webhook data: {e}")

def main():
    print(DECORATION)
    print("🚀 Discord Username Generator & Checker Initialized.")
    print(f"⚙️ Target length: {USERNAME_LENGTH} chars | Delay: {DELAY}s\n")
    
    if DISCORD_TOKEN == "YOUR_ACCOUNT_TOKEN_HERE" or WEBHOOK_URL == "YOUR_WEBHOOK_URL_HERE":
        print("❌ Setup incomplete! Fill in your token and webhook parameters first.")
        return

    while True:
        username = generate_username(USERNAME_LENGTH)
        print(f"🔎 Checking: {username}...", end="", flush=True)
        
        status = check_username(username)
        
        if status == "AVAILABLE":
            print(" ✅ [AVAILABLE]")
            send_to_webhook(username)
        elif status == "TAKEN":
            print(" ❌ [Taken]")
        elif status == "STOP":
            break
            
        time.sleep(DELAY)

if __name__ == "__main__":
    main()
