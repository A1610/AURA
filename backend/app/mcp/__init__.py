from .server import MCPServer
from ..llm.ollama_client import OllamaClient

# Global MCP instance
llm = OllamaClient()
mcp = MCPServer(llm_client=llm, dev_mode=True)
