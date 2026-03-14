from .base import Tool


class MemoryTool(Tool):
    name = "memory"
    description = "Stores and retrieves information in memory"

    def __init__(self):
        self.memory = {}

    def run(self, input: dict) -> str:
        action = input.get("action", "get")
        key = input.get("key")
        value = input.get("value")

        if action == "store" and key and value:
            self.memory[key] = value
            return f"Stored: {key} = {value}"

        elif action == "get" and key:
            if key in self.memory:
                return f"{key}: {self.memory[key]}"
            else:
                return f"Key not found: {key}"

        elif action == "list":
            if self.memory:
                return "\n".join(f"{k}: {v}" for k, v in self.memory.items())
            else:
                return "Memory is empty"

        elif action == "clear":
            self.memory.clear()
            return "Memory cleared"

        else:
            return "Invalid action. Use: store (key, value), get (key), list, clear"
