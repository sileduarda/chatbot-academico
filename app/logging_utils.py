import json
from datetime import datetime

def log_turn(path: str, payload: dict):
    payload["timestamp"] = datetime.utcnow().isoformat()
    with open (path, "a", encoding = "utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False) + "\n")