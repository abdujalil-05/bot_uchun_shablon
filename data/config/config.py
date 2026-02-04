import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# ADMINS env bo'sh bo'lsa, import paytida xato bermasligi uchun ehtiyotkorlik
_admins_raw = os.getenv("ADMINS", "")
ADMINS = [int(item) for item in _admins_raw.split(",") if item.strip().isdigit()]

CHANNELS = [
    "@your_channel_username",
    "@your_group_username"
]
