import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv ("OPENAI_API_KEY", "")
MODEL = os.getenv("MODEL", "gpt-4o-mini")
LOG_PATH = os.getenv ("LOG_PATH", "data/conversations.jsonl")

print("DEBUG: key loaded?", bool(OPENAI_API_KEY), "len=", len(OPENAI_API_KEY))

