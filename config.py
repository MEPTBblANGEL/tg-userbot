import os
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
SESSION_DIR = os.getenv("SESSION_DIR", ".")
SESSION_FILE = os.path.join(SESSION_DIR, os.getenv("SESSION_NAME", "tg_userbot"))
