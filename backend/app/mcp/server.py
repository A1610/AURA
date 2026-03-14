import json
import logging
from .protocol import MCPResponse

logger = logging.getLogger("AURA_MCP")


class MCPServer:
    def __init__(self, llm_client, dev_mode: bool = True):
        self.llm = llm_client
        self.dev_mode = dev_mode
        self.tools = {}

    def register_tool(self, name: str, handler):
        """Register a tool with the MCP server"""
        self.tools[name] = handler
        if self.dev_mode:
            logger.info(f"Registered tool: {name}")

    def process(self, user_input: str) -> MCPResponse:
        """Main processing using local LLM for direct response"""

        if self.dev_mode:
            logger.info("USER INPUT: %s", user_input)

        # Use local LLM to generate direct response
        prompt = f"""You are an AI assistant. Provide a helpful, accurate response to this request:

{user_input}

Keep your response clear, informative, and based on factual knowledge. If this is a research question, provide comprehensive information."""

        try:
            response = self.llm.generate(prompt)
            return MCPResponse(
                type="llm_response",
                content=response.strip(),
                metadata={'llm_model': 'local_mistral', 'direct_response': True}
            )
        except Exception as e:
            logger.error(f"LLM generation failed: {e}")
            return MCPResponse(
                type="error",
                content=f"Unable to generate response: {str(e)}",
                metadata={'error': str(e)}
            )
