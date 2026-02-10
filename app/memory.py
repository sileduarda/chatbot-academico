from collections import defaultdict, deque

class ConversationMemory:
    def __init__ (self, max_turns: int = 10):
        self._store = defaultdict(lambda: deque(maxlen = max_turns))
    
    def add(self, session_id: str, role: str, content: str):
        self._store[session_id].append({"role": role, "content": content})
    
    def get(self, session_id: str):
        return list (self._store[session_id])
    