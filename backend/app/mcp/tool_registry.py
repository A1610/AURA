from typing import Dict, Any
import logging

logger = logging.getLogger("AURA_TOOL_REGISTRY")


class ToolRegistry:
    """Registry for managing MCP tools"""

    def __init__(self):
        self.tools: Dict[str, Any] = {}

    def register(self, name: str, tool: Any):
        """Register a tool"""
        self.tools[name] = tool
        logger.info(f"Registered tool: {name}")

    def get(self, name: str) -> Any:
        """Get a tool by name"""
        return self.tools.get(name)

    def list_tools(self) -> list[str]:
        """List all registered tool names"""
        return list(self.tools.keys())

    def unregister(self, name: str):
        """Unregister a tool"""
        if name in self.tools:
            del self.tools[name]
            logger.info(f"Unregistered tool: {name}")
