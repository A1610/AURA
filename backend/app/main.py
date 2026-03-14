from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .llm.ollama_client import OllamaClient
from .mcp.server import MCPServer
from .tools.web import WebTool
from .tools.wiki_research import WikiResearchTool
from .tools.memory import MemoryTool
from .api.auth import router as auth_router
from .api.tasks import router as tasks_router
from .db.session import engine, Base
from .core.logging import setup_logging

# -------------------------
# App initialization
# -------------------------
app = FastAPI(
    title="AURA Backend",
    version="0.2.0",
    description="AI-powered research assistant with citation support"
)

# -------------------------
# CORS Middleware
# -------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",      # React dev server
        "http://127.0.0.1:3000",      # Alternative localhost
        "http://localhost:5173",      # Vite dev server (if using)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Core services
# -------------------------
llm = OllamaClient()
mcp = MCPServer(llm_client=llm, dev_mode=True)

# -------------------------
# Tool registration
# -------------------------
web_tool = WebTool()
wiki_tool = WikiResearchTool()

mcp.register_tool(web_tool.name, web_tool)
mcp.register_tool(wiki_tool.name, wiki_tool)

# -------------------------
# Request/Response Models
# -------------------------
class TaskRequest(BaseModel):
    prompt: str

class TaskResponse(BaseModel):
    type: str
    content: str
    thought: str | None = None

# -------------------------
# Database setup
# -------------------------
Base.metadata.create_all(bind=engine)

# -------------------------
# Include routers
# -------------------------
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(tasks_router, prefix="/api", tags=["tasks"])

# -------------------------
# API endpoints
# -------------------------
@app.get("/")
def root():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "AURA Backend",
        "version": "0.2.0"
    }

@app.get("/health")
def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "llm": "connected" if llm else "disconnected",
        "tools": list(mcp.tools.keys())
    }

@app.post("/task", response_model=TaskResponse)
def run_task(request: TaskRequest):
    """
    Process a user task with MCP server
    
    Args:
        request: TaskRequest with prompt field
        
    Returns:
        TaskResponse with type, content, and optional thought
    """
    result = mcp.process(request.prompt)

    return {
        "type": result.type,
        "content": result.content,
        "thought": result.thought
    }

@app.get("/tools")
def list_tools():
    """List all registered tools"""
    return {
        "tools": [
            {
                "name": name,
                "description": getattr(tool, 'description', 'No description')
            }
            for name, tool in mcp.tools.items()
        ]
    }

# -------------------------
# Startup event
# -------------------------
@app.on_event("startup")
async def startup_event():
    print("=" * 50)
    print("🚀 AURA Backend Server Started")
    print("=" * 50)
    print(f"📊 Registered Tools: {list(mcp.tools.keys())}")
    print(f"🔗 API Docs: http://127.0.0.1:8000/docs")
    print("=" * 50)

@app.on_event("shutdown")
async def shutdown_event():
    print("\n👋 AURA Backend Server Stopped")