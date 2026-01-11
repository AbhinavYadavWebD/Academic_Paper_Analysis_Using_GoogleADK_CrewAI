import json
import os
from datetime import datetime

class MemoryManager:
    """Persistent memory for the academic research assistant."""

    def __init__(self, file_path="agent_memory.json", max_entries=50):
        self.file_path = file_path
        self.max_entries = max_entries
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump({"history": []}, f)

    def _load(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {"history": []}

    def _save(self, data):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def add_entry(self, role, content):
        """Add new memory entry."""
        data = self._load()
        history = data.get("history", [])
        history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.utcnow().isoformat()
        })
        history = history[-self.max_entries:]
        data["history"] = history
        self._save(data)

    def get_context(self):
        """Retrieve recent conversation memory."""
        data = self._load()
        return data.get("history", [])

    def clear(self):
        """Clear stored memory."""
        self._save({"history": []})
