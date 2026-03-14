import json
import logging
from typing import Dict, List, Any
from ..llm.ollama_client import OllamaClient
from ..mcp.server import MCPServer

logger = logging.getLogger("AURA_PLANNER")


class PlannerAgent:
    def __init__(self, llm_client: OllamaClient, mcp_server: MCPServer):
        self.llm = llm_client
        self.mcp = mcp_server

    def plan(self, user_task: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Generate a comprehensive plan with tools and agents needed"""
        context = context or {}

        # Get available tools from MCP
        available_tools = list(self.mcp.tools.keys())

        prompt = f"""
You are an advanced task planning agent for an AI Agent Platform. Break down complex tasks into executable steps.

Available Tools: {', '.join(available_tools)}
Available Agents: Planner, Executor, Verifier, Researcher, CodeReviewer, StartupValidator

User Task: {user_task}

Context: {json.dumps(context, indent=2)}

Create a detailed execution plan in JSON format:

{{
  "task_type": "research|code_review|startup_validation|market_research|resume_screening|automation",
  "complexity": "simple|medium|complex",
  "estimated_steps": 5,
  "required_tools": ["tool1", "tool2"],
  "required_agents": ["agent1", "agent2"],
  "steps": [
    {{
      "step_id": 1,
      "description": "Detailed step description",
      "agent": "agent_name",
      "tools": ["tool1"],
      "expected_output": "What this step should produce",
      "dependencies": []
    }}
  ],
  "success_criteria": "How to measure success",
  "fallback_plan": "What to do if primary plan fails"
}}

Make the plan actionable and specific.
"""

        raw_output = self.llm.generate(prompt)
        logger.info("PLANNER RAW OUTPUT:\n%s", raw_output)

        try:
            plan = json.loads(raw_output)
            if isinstance(plan, dict) and "steps" in plan:
                return plan
            else:
                # Fallback to simple plan
                return self._create_simple_plan(user_task)
        except Exception as e:
            logger.error("PLANNER PARSE FAILED: %s", e)
            return self._create_simple_plan(user_task)

    def _create_simple_plan(self, user_task: str) -> Dict[str, Any]:
        """Create a simple fallback plan"""
        return {
            "task_type": "general",
            "complexity": "simple",
            "estimated_steps": 1,
            "required_tools": ["web"],
            "required_agents": ["executor"],
            "steps": [{
                "step_id": 1,
                "description": user_task,
                "agent": "executor",
                "tools": ["web"],
                "expected_output": "Task completion result",
                "dependencies": []
            }],
            "success_criteria": "Task executed successfully",
            "fallback_plan": "Retry with different approach"
        }

    def refine_plan(self, original_plan: Dict[str, Any], feedback: str) -> Dict[str, Any]:
        """Refine plan based on feedback"""
        prompt = f"""
Refine this execution plan based on the feedback:

Original Plan: {json.dumps(original_plan, indent=2)}
Feedback: {feedback}

Provide an improved plan in the same JSON format.
"""

        raw_output = self.llm.generate(prompt)
        try:
            return json.loads(raw_output)
        except:
            return original_plan
