# AURA - Multi-Agent AI Platform

AURA is an advanced AI Agent Platform using MCP (Multi-Tool Autonomous Agents) for autonomous task execution. Built with FastAPI backend and Next.js frontend.

## 🔥 Key Features

- **Multi-Agent System**: Specialized agents for different tasks (Planner, Executor, Verifier, Researcher, CodeReviewer, StartupValidator)
- **MCP Integration**: Model Context Protocol for seamless tool orchestration
- **Dynamic Tool Registry**: Agents can register and use tools dynamically
- **Context Management**: Shared memory and context across agents
- **Advanced Planning**: Sophisticated task breakdown and execution planning
- **Real-time Execution**: Live agent coordination and task progress tracking
- **User Authentication**: JWT-based secure authentication system
- **Modern UI**: Responsive Next.js frontend with agent dashboards

## 🎯 Use Cases

- **Resume Screening Agent**: Automated candidate evaluation
- **Market Research Agent**: Comprehensive market analysis
- **Code Review Agent**: Automated code quality assessment
- **Startup Idea Validation**: Business idea feasibility analysis
- **Content Creation**: Multi-step content generation workflows
- **Data Analysis**: Automated data processing and insights

## 🏗️ Architecture

```
AURA Platform/
├── 🧠 MCP Server (Central Brain)
│   ├── Tool Registry
│   ├── Context Manager
│   ├── Memory System
│   └── Agent Coordinator
├── 🤖 Specialized Agents
│   ├── PlannerAgent - Task decomposition
│   ├── ExecutorAgent - Tool execution
│   ├── VerifierAgent - Quality assurance
│   ├── ResearcherAgent - Information gathering
│   ├── CodeReviewerAgent - Code analysis
│   └── StartupValidatorAgent - Business validation
├── 🛠️ Tool Ecosystem
│   ├── Web Research Tools
│   ├── File Processing Tools
│   ├── API Integration Tools
│   ├── Data Analysis Tools
│   └── Custom Business Tools
├── 🎨 Frontend Dashboard
│   ├── Agent Status Monitor
│   ├── Task Progress Tracker
│   ├── Results Visualization
│   └── Agent Configuration
└── 💾 Database Layer
    ├── Task History
    ├── Agent Performance
    ├── User Management
    └── Context Storage
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+
- Ollama (for local LLM) or OpenAI API key

### Backend Setup

1. **Install dependencies:**
```bash
cd backend
pip install -r requirements.txt
```

2. **Run the server:**
```bash
python run_backend.py
# or
uvicorn app.main:app --reload
```

API available at: `http://127.0.0.1:8000`

### Frontend Setup

1. **Install dependencies:**
```bash
cd frontend
npm install
```

2. **Run development server:**
```bash
npm run dev
```

Frontend available at: `http://localhost:3000`

## 🔧 Configuration

Create `.env` file in backend directory:

```env
DATABASE_URL=sqlite:///./aura.db
SECRET_KEY=your-super-secret-key-here
OLLAMA_BASE_URL=http://localhost:11434
OPENAI_API_KEY=your-openai-key  # Optional
```

## 📡 API Endpoints

### Core Endpoints
- `GET /` - Health check
- `POST /task` - Execute agent task
- `GET /tools` - List available tools
- `GET /agents` - List available agents

### Agent Management
- `POST /agents/plan` - Create execution plan
- `POST /agents/execute` - Execute planned tasks
- `POST /agents/verify` - Verify results

### User Management
- `POST /auth/register` - User registration
- `POST /auth/login` - User authentication
- `GET /auth/me` - Current user info

### Task Management
- `POST /api/tasks` - Create new task
- `GET /api/tasks` - List user tasks
- `GET /api/tasks/{id}` - Get task details

## 🤖 Agent Capabilities

### Planner Agent
- Task decomposition and planning
- Resource allocation
- Dependency management
- Risk assessment

### Executor Agent
- Tool orchestration
- Step-by-step execution
- Error handling and recovery
- Progress tracking

### Verifier Agent
- Result validation
- Quality assurance
- Accuracy checking
- Feedback generation

### Specialized Agents
- **Researcher**: Web search, data collection, analysis
- **CodeReviewer**: Code quality, security, best practices
- **StartupValidator**: Market analysis, feasibility, competition

## 🛠️ Tool Ecosystem

### Built-in Tools
- **WebResearchTool**: DuckDuckGo search integration
- **WikiResearchTool**: Wikipedia knowledge base
- **FileTool**: File operations and processing
- **MemoryTool**: Context and memory management

### Extensible Architecture
- Easy tool registration
- Plugin system for custom tools
- API integration capabilities
- Third-party service connectors

## 🎨 Frontend Features

- **Agent Dashboard**: Real-time agent status and performance
- **Task Monitor**: Live execution progress and logs
- **Results Viewer**: Formatted output with citations
- **Agent Configuration**: Custom agent settings and preferences
- **History Management**: Task history and result caching

## 🔒 Security

- JWT-based authentication
- Password hashing with bcrypt
- CORS protection
- Input validation and sanitization
- Rate limiting and abuse prevention

## 📊 Performance

- Asynchronous task execution
- Connection pooling
- Caching layer for frequent queries
- Optimized LLM calls with context management
- Scalable agent orchestration

## 🚀 Deployment

### Docker Deployment
```bash
# Build and run with Docker
docker-compose up --build
```

### Production Setup
```bash
# Install production dependencies
pip install -r requirements.txt --no-dev

# Run with gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-agent`)
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit pull request

## 📈 Roadmap

- [ ] Advanced agent collaboration protocols
- [ ] Custom tool marketplace
- [ ] Multi-modal agent capabilities
- [ ] Enterprise integration APIs
- [ ] Advanced analytics dashboard
- [ ] Mobile app companion

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- Built with FastAPI, Next.js, and modern AI technologies
- Inspired by the Model Context Protocol (MCP)
- Thanks to the open-source AI community

---

**"Built a Multi-Agent AI Platform using MCP for autonomous task execution"** - Your resume highlight! 🚀
