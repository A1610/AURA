import logging
from ..llm.ollama_client import OllamaClient
from ..mcp.server import MCPServer

logger = logging.getLogger("AURA_EXECUTOR")


class ExecutorAgent:
    def __init__(self, llm_client: OllamaClient, mcp_server: MCPServer):
        self.llm = llm_client
        self.mcp = mcp_server

    def execute_step(self, step: str) -> str:
        """Execute a single step using MCP server"""
        logger.info("Executing step: %s", step)

        # Use MCP to process the step
        result = self.mcp.process(step)

        return result.content

    def execute_plan(self, steps: list[str]) -> list[str]:
        """Execute a list of steps"""
        results = []
        for step in steps:
            result = self.execute_step(step)
            results.append(result)
        return results
