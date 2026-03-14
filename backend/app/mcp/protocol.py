from typing import Optional, List
from pydantic import BaseModel


class ToolCall(BaseModel):
    name: str
    input: dict


class MCPResponse(BaseModel):
    type: str
    content: Optional[str] = None
    structured: Optional[dict] = None
    tool: Optional[ToolCall] = None
    thought: Optional[str] = None
